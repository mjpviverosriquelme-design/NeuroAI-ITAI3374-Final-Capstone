"""Local reproducibility checks. Does not train models or change experiment files."""
import argparse
import csv
import hashlib
import importlib
import importlib.metadata as md
import io
import json
import os
import platform
import re
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPRO = ROOT / '12_Reproducibility'
parser = argparse.ArgumentParser()
parser.add_argument('--archive', type=Path, required=True)
parser.add_argument('--live-rag', action='store_true')
args = parser.parse_args()
archive = args.archive.resolve()
os.environ['EEG_ARCHIVE'] = str(archive)
run_id = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
out = REPRO / '06_Reproduction_Test_Results' / run_id
out.mkdir(parents=True, exist_ok=False)
rows = []

def record(test, status, detail):
    detail = str(detail).replace(str(ROOT), '<REPO>').replace(str(archive), '<EEG_ARCHIVE>').replace(str(Path.home()), '<USER_HOME>')
    rows.append(dict(test=test, status=status, detail=detail))
    print(f'{status}: {test}: {detail}', flush=True)

def check(name, f):
    try:
        status, detail = f()
        record(name, status, detail)
    except Exception as e:
        record(name, 'FAIL', f'{type(e).__name__}: {e}')

def outcome(ok, detail):
    return ('PASS' if ok else 'FAIL', detail)

def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def zip_digest(z, name):
    with z.open(name) as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

packages = {'torch':'torch', 'torchvision':'torchvision', 'streamlit':'streamlit', 'Pillow':'PIL', 'pandas':'pandas', 'scikit-learn':'sklearn', 'numpy':'numpy', 'scipy':'scipy', 'psutil':'psutil'}
versions = {}
for package, module in packages.items():
    def test_import(package=package, module=module):
        versions[package] = md.version(package)
        importlib.import_module(module)
        return 'PASS', versions[package]
    check('Import '+package, test_import)

def pip_check():
    p = subprocess.run([sys.executable, '-m', 'pip', 'check'], capture_output=True, text=True)
    return outcome(p.returncode == 0, p.stdout.strip() or p.stderr.strip())
check('Dependency consistency', pip_check)

weights = {'01_Baseline/best_resnet18.pth':'best_resnet18.pth', '02_Fine_Tuning/best_finetuned_resnet18.pth':'best_finetuned_resnet18.pth'}
prefix = '03_Independent_Evaluation/'
archive_meta = {}
def archive_check():
    archive_meta.update(name=archive.name, size_bytes=archive.stat().st_size, sha256=digest(archive))
    with zipfile.ZipFile(archive) as z:
        bad = z.testzip()
        required = list(weights) + [prefix+'finetuning_external_predictions.csv']
        missing = [p for p in required if p not in z.namelist()]
        return outcome(not bad and not missing, f'CRC failure={bad}; missing={missing}; entries={len(z.namelist())}')
check('EEG archive CRC and required entries', archive_check)
for member, filename in weights.items():
    def model_check(member=member, filename=filename):
        with zipfile.ZipFile(archive) as z:
            a = zip_digest(z, member)
        b = digest(ROOT/'02_EEG_Classification'/'models'/filename)
        return outcome(a == b, f'archive_sha256={a}; repository_sha256={b}')
    check('Checkpoint identity '+filename, model_check)

for name, expected in [('baseline_external_predictions.csv',226),('finetuning_external_predictions.csv',259)]:
    def accuracy(name=name, expected=expected):
        with (ROOT/'09_Experimental_Results'/'original_eeg_csv'/name).open(encoding='utf-8-sig', newline='') as f:
            records = list(csv.DictReader(f))
        n = len(records)
        correct = sum(int(r['Actual Label']) == int(r['Predicted Label']) for r in records)
        return outcome(n == 300 and correct == expected, f'{correct}/{n}; accuracy={100*correct/n:.4f}%; recomputed from saved predictions, not new inference')
    check('Historical accuracy '+name, accuracy)

try:
    metrics = json.loads((REPRO/'neuroai_metrics_inventory.json').read_text(encoding='utf-8-sig'))
    record('Metrics inventory', 'PASS' if len(metrics)==10 else 'REVIEW', f'{len(metrics)} entries')
    for item in metrics:
        def read_metric(item=item):
            path = (ROOT/item['path']).resolve()
            if not path.is_relative_to(ROOT):
                raise ValueError('Path outside repository')
            with path.open(encoding='utf-8-sig', newline='') as f:
                reader=csv.reader(f); header=next(reader); data=list(reader)
            return outcome(bool(header and data) and all(len(r)==len(header) for r in data), f'{len(data)} rows; {len(header)} columns')
        check('CSV '+item['name'], read_metric)
except Exception as e:
    record('Metrics inventory', 'FAIL', str(e))

sys.path.insert(0, str(ROOT/'03_RAG_Research_Assistant'))
question = 'How many EEG channels were used, and what was the sampling frequency?'
def retrieval():
    import neuroai_rag_component as rag
    r=rag.retrieve(question); chunk=r['chunk']; score=r['similarity']
    ok=chunk['chunk_id']=='D01_C04' and abs(score-0.5291708766334386)<1e-6 and '64' in chunk['content'] and '160 Hz' in chunk['content']
    return outcome(ok, f"source={chunk['chunk_id']}; similarity={score:.9f}; retrieval_ms={r['retrieval_ms']:.4f}")
check('RAG retrieval', retrieval)
if args.live_rag:
    def generation():
        import neuroai_rag_component as rag
        r=rag.answer_question(question)
        text=r['response']; (out/'rag_response.json').write_text(json.dumps({k:r.get(k) for k in ['question','response','model_called','source','similarity','elapsed_s']},indent=2),encoding='utf-8')
        ok=bool(r['model_called'] and re.search(r'\b64\b',text) and re.search(r'\b160\s*Hz\b',text,re.I) and 'D01_C04' in text)
        return ('REVIEW' if ok else 'FAIL', 'Expected numeric facts and source '+('present; human semantic review required' if ok else 'not all present'))
    check('RAG live generation factual screening', generation)
else:
    record('RAG live generation factual screening','NOT_RUN','Use --live-rag with local Ollama')

def live_eeg():
    import importlib.util
    from PIL import Image
    spec=importlib.util.spec_from_file_location('neuroai_eeg',ROOT/'02_EEG_Classification'/'app.py')
    app=importlib.util.module_from_spec(spec); spec.loader.exec_module(app)
    row=app.samples()[0]
    image_name=prefix+'images/'+row['Condition']+'/'+Path(row['File']).name
    with zipfile.ZipFile(archive) as z:
        image=Image.open(io.BytesIO(z.read(image_name))).convert('RGB')
    results=[]
    for name, historical in [('Baseline','baseline_external_predictions.csv'),('Fine-Tuning','finetuning_external_predictions.csv')]:
        prediction, confidence, ms=app.predict(image,name,'cpu')
        with (ROOT/'09_Experimental_Results'/'original_eeg_csv'/historical).open(encoding='utf-8-sig',newline='') as f:
            match=next(r for r in csv.DictReader(f) if Path(r['File']).name==Path(row['File']).name and r['Condition']==row['Condition'])
        expected=app.LABELS[int(match['Predicted Label'])]
        results.append(dict(model=name,prediction=prediction,recorded_prediction=expected,actual=app.LABELS[int(row['Actual Label'])],softmax=confidence,warm_latency_ms=ms,matches_recorded=prediction==expected))
    (out/'live_eeg_sample.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    return outcome(all(r['matches_recorded'] for r in results), 'One CPU holdout sample; compares predictions with historical labels, not clinical correctness or full holdout accuracy')
check('Live EEG checkpoint inference', live_eeg)
record('Integrated browser interaction','NOT_RUN','Manual UI verification required; this script is not a browser test')

try:
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    dirty=bool(subprocess.check_output(['git','status','--porcelain','--untracked-files=no'],cwd=ROOT,text=True).strip())
except Exception:
    commit='UNKNOWN'; dirty=None
metadata=dict(run_id=run_id,commit=commit,tracked_worktree_dirty=dirty,python=platform.python_version(),os=platform.system(),os_release=platform.release(),architecture=platform.machine(),packages=versions,archive=archive_meta)
(out/'run_metadata.json').write_text(json.dumps(metadata,indent=2),encoding='utf-8')
with (out/'reproducibility_test_results.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['test','status','detail']); w.writeheader(); w.writerows(rows)
# Hash essential source, models and historical predictions, not the manifest itself.
files=[ROOT/'02_EEG_Classification'/'app.py',ROOT/'02_EEG_Classification'/'EEG_ResNet18_Capstone_ITAI3374.ipynb',REPRO/'neuroai_integrated_app.py',REPRO/'requirements.txt',REPRO/'neuroai_metrics_inventory.json',Path(__file__)]
files += sorted((ROOT/'02_EEG_Classification'/'models').glob('*.pth'))
files += sorted((ROOT/'03_RAG_Research_Assistant').glob('*.py'))
files += [ROOT/'03_RAG_Research_Assistant'/'rag_index'/'chunks.json']
files += sorted((ROOT/'09_Experimental_Results'/'original_eeg_csv').glob('*external_predictions.csv'))
manifest=REPRO/'05_Integrity_and_Provenance'/f'SHA256SUMS_{run_id}.txt'
manifest.parent.mkdir(exist_ok=True)
manifest.write_text(''.join(f'{digest(p)}  {p.relative_to(ROOT).as_posix()}\n' for p in files if p.is_file()),encoding='utf-8')
print('Results:',out.relative_to(ROOT)); print('Manifest:',manifest.relative_to(ROOT))
print('PASS / FAIL / REVIEW / NOT_RUN:',*[sum(r['status']==s for r in rows) for s in ['PASS','FAIL','REVIEW','NOT_RUN']])
sys.exit(1 if any(r['status']=='FAIL' for r in rows) else 0)

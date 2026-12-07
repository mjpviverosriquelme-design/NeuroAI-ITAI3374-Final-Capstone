import csv, time, zipfile, io, os
from pathlib import Path
from functools import lru_cache
import torch
from torchvision import models, transforms
from PIL import Image
import streamlit as st

ROOT=Path(__file__).resolve().parent
ARCHIVE=Path(os.environ.get('EEG_ARCHIVE', ROOT/'ITAI3374_EEG_Final_Capstone.zip'))
PREFIX='03_Independent_Evaluation/'
LABELS=['Eyes Open','Eyes Closed']
WEIGHTS={'Baseline':'01_Baseline/best_resnet18.pth','Fine-Tuning':'02_Fine_Tuning/best_finetuned_resnet18.pth'}
TRANSFORM=transforms.Compose([transforms.Resize((224,224)),transforms.ToTensor(),transforms.Normalize([.485,.456,.406],[.229,.224,.225])])
@lru_cache(maxsize=2)
def load_model(name,device):
    m=models.resnet18(weights=None); m.fc=torch.nn.Linear(m.fc.in_features,2)
    with zipfile.ZipFile(ARCHIVE) as z:
        m.load_state_dict(torch.load(io.BytesIO(z.read(WEIGHTS[name])),map_location='cpu',weights_only=True))
    return m.to(device).eval()

def predict(image,name,device):
    m=load_model(name,device); x=TRANSFORM(image).unsqueeze(0).to(device)
    with torch.inference_mode():
        m(x)
        if device=='cuda': torch.cuda.synchronize()
        t=time.perf_counter(); out=m(x)
        if device=='cuda': torch.cuda.synchronize()
        ms=(time.perf_counter()-t)*1000
        probs=out.softmax(1).cpu()[0]; idx=int(probs.argmax())
    return LABELS[idx],float(probs[idx]),ms

def samples():
    with zipfile.ZipFile(ARCHIVE) as z:
        return list(csv.DictReader(io.StringIO(z.read(PREFIX+'finetuning_external_predictions.csv').decode())))

def run():
    st.set_page_config(page_title='NeuroAI | EEG Eye-State Classifier',layout='wide')
    st.title('NeuroAI — EEG Eye-State Classifier')
    st.caption('ITAI 3374 | Maria Jose Viveros Riquelme | Academic research prototype — not for clinical use')
    if not ARCHIVE.is_file(): st.error('Place the original capstone ZIP next to app.py.'); st.stop()
    rows=samples(); mode=st.radio('Input scenario',['Correct example (saved holdout)','Failure example (saved holdout)','Choose holdout sample','Invalid input test','Unauthorized access test'],horizontal=False)
    device=st.radio('Compute device',['cpu']+(['cuda'] if torch.cuda.is_available() else []),horizontal=True)
    st.caption('Source: PhysioNet EEG Motor Movement/Imagery Dataset. Holdout: 10 participants, 300 spectrograms; 15 per eye state per participant.')
    if mode=='Invalid input test':
        if st.button('Run validation test'):
            try: Image.open(io.BytesIO(b'not an image')).verify()
            except Exception: st.error('Input rejected: invalid image. No model called.'); st.info('Response owner: project operator; obtain a valid preprocessed spectrogram.')
        return
    if mode=='Unauthorized access test':
        if st.button('Run simulated authorization test'):
            st.error('Access denied by demonstration policy. No sample retrieved and no inference performed.')
            st.warning('Simulated authorization only; no production identity system is implemented.')
        return
    if mode.startswith('Correct'): row=next(r for r in rows if r['Correct']=='True')
    elif mode.startswith('Failure'): row=next(r for r in rows if r['Correct']=='False')
    else:
        i=st.selectbox('Select a recorded observation',range(len(rows)),format_func=lambda i: f"S{rows[i]['Participant']} | {rows[i]['Condition']} | window {rows[i]['Window']}"); row=rows[i]
    path=PREFIX+'images/'+row['Condition']+'/'+Path(row['File']).name
    with zipfile.ZipFile(ARCHIVE) as z: image=Image.open(io.BytesIO(z.read(path))).convert('RGB')
    left,right=st.columns([1,2]); left.image(image,caption=Path(path).name,width=280); right.write('Recorded condition: **'+LABELS[int(row['Actual Label'])]+'**'); right.write('Participant: '+row['Participant']); right.caption('Input is a stored, preprocessed 224 × 224 RGB spectrogram; this interface does not acquire live EEG.')
    if st.button('Run both models',type='primary'):
        for col,name in zip(st.columns(2),WEIGHTS):
            label,conf,ms=predict(image,name,device); col.subheader(name); col.metric('Prediction',label); col.metric('Softmax score (uncalibrated)',f'{conf:.2%}'); col.metric('Warm single-image inference',f'{ms:.2f} ms'); (col.success if label==LABELS[int(row['Actual Label'])] else col.error)('Correct' if label==LABELS[int(row['Actual Label'])] else 'Incorrect — review source label; do not use for decisions.')
        st.caption('Latency excludes model loading, preprocessing, transfers and interface overhead. One timed forward pass, not a production benchmark.')
if __name__=='__main__': run()

# NeuroAI — Reproduction protocol

ITAI 3374 | Maria Jose Viveros Riquelme | December 2026

## Scope

The December 7 demonstration and historical integration records are distinct from tests run against the current Git checkout. This protocol checks saved results, checkpoint identity, a single new CPU inference sample, RAG retrieval and optional generation. It is not a retraining protocol, clinical validation, a load test or an independent reproduction of the entire holdout.

## Prerequisites and execution

1. Clone the public repository, record the commit, and create a dedicated Python environment. Install the root-level reproducibility requirements using `python -m pip install -r 12_Reproducibility/requirements.txt`; consult the recorded historical software versions and the current environment snapshot separately. Version pins from an existing installation are not proof of a successful clean installation.
2. Install and start Ollama locally. Pull `qwen2.5:0.5b` and record its model ID. The local API must be accessible on port 11434 for live generation.
3. Obtain the original EEG project archive (see DATA_ACCESS.md). Review its SHA-256 against the recorded metadata. Do not download untrusted checkpoints or publish private records.
4. From the repository root, run:

```powershell
$archive = "$env:USERPROFILE\Downloads\ITAI3374_EEG_Final_Capstone.zip"
python 12_Reproducibility/04_Reproduction_Protocol/verify_environment.py --archive "$archive" --live-rag
```

Omit `--live-rag` for a check that does not call the model server. The verifier records failures, reviews, and skipped tests rather than marking them as passes. An exit code of 1 indicates at least one failed automated check. Outputs are written in a new UTC-stamped folder in section 06 and a separate SHA-256 manifest in section 05. The archive is not copied into the repository. Inspect outputs for personal paths or other sensitive data before publication.

5. Launch the integrated app:

```powershell
& .\12_Reproducibility\04_Reproduction_Protocol\run_neuroai.ps1 -Archive "$archive"
```

If script execution is restricted, set `$env:EEG_ARCHIVE = $archive` and run `python -m streamlit run 12_Reproducibility/neuroai_integrated_app.py --server.address 127.0.0.1` directly.

6. Manually verify the three pages and preserve actual screenshots: EEG sample predictions, invalid image rejection, simulated access denial, RAG response with documentary evidence, and experimental metrics. Record whether each worked. Simulated authorization is not a production access control.

## Reference criteria

- Baseline saved predictions: 226/300 correct; fine-tuned: 259/300. The verifier recomputes accuracy directly from labels, and separately compares one new CPU prediction per model to its historical prediction. An incorrect classification can be reproducible.
- RAG source D01_C04; cosine similarity 0.5291708766 (absolute tolerance 1e-6). Expected answer: 64 channels, 160 Hz. Automated numeric/source checks are only screening; human semantic review is still required.
- Latency is hardware dependent; recorded values are not treated as mandatory equality targets.
- The ten current dashboard CSV paths must be readable and contain consistent row widths. This is not a validation of all experimental conclusions.
- Record commit, environment, archive hash, raw outputs, discrepancies and manual review status. A dirty checkout is not equivalent to a clean checkout. No new tests may be called PASS before execution.

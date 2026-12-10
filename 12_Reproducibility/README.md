# NeuroAI — Reproducibility and local installation

ITAI 3374 | Final Capstone | Maria Jose Viveros Riquelme

## Install

Use a supported Python environment (the historical version is not pinned in this requirements file). From the repository root in Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r 12_Reproducibility/requirements.txt
```

Install Ollama separately and ensure its local service is running. Obtain the recorded model:

```powershell
ollama pull qwen2.5:0.5b
ollama list
```

The EEG application requires the original ITAI3374_EEG_Final_Capstone.zip (not included in this repository). It contains the preprocessed holdout images, predictions and model weights in the layout expected by app.py. Set the environment variable to your local archive path:

```powershell
$env:EEG_ARCHIVE = "$env:USERPROFILE\Downloads\ITAI3374_EEG_Final_Capstone.zip"
Test-Path -LiteralPath $env:EEG_ARCHIVE
```

If the archive is stored elsewhere, adjust the path. The notebook and separately published checkpoint files are available in [section 02](../02_EEG_Classification/). They do not replace the demonstration archive.

## Run

```powershell
python -m streamlit run 12_Reproducibility/neuroai_integrated_app.py --server.address 127.0.0.1
```

The three modules are EEG Classification, RAG Research Assistant, and Experimental Metrics. The dashboard loads the 10 repository-relative CSV entries in [neuroai_metrics_inventory.json](neuroai_metrics_inventory.json); these are saved historical results, not live measurements. The RAG module requires Ollama at localhost:11434. Do not publish local execution logs if they contain sensitive information.

## Audit status — December 10, 2026

Static review corrected the integrated entry point's repository-relative EEG path, RAG import path and metrics manifest path. Missing pandas and scikit-learn dependencies were added; all 10 metrics paths were verified to exist in the repository. The original EEG preprocessing, weights and RAG generation logic were not changed.

The integrated interface has not been executed as part of this audit. A clean-checkout installation, actual dependency version capture, archive access and end-to-end tests remain necessary. A local service is not a verified cloud deployment. Historical demonstration observations are in [section 11](../11_Demo_Screenshots/) and [video reproducibility review](VIDEO_REPRODUCIBILITY_REVIEW.md).

[Published demonstration release](https://github.com/mjpviverosriquelme-design/NeuroAI-ITAI3374-Final-Capstone/releases/tag/demo-2026-12-07) | [Download MP4](https://github.com/mjpviverosriquelme-design/NeuroAI-ITAI3374-Final-Capstone/releases/download/demo-2026-12-07/Grabacion.2026-12-06.235000.mp4). GitHub reports the asset Grabacion.2026-12-06.235000.mp4 (173,393,814 bytes) as uploaded in the published release. Its filename and size differ from the recording used for the December 7 timestamp review; the published asset has not been visually reviewed or hash-matched to that source.

Academic supervised use only; not a clinical tool or unrestricted multiuser service.

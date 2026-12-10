# NeuroAI — ITAI 3374 Final Capstone

**Maria Jose Viveros Riquelme | Fall 2026**

EEG Eye-State Classification and Retrieval-Augmented Research Assistant.

NeuroAI is a supervised academic prototype combining EEG classification with ResNet-18 and a local document assistant using TF-IDF retrieval and Qwen 2.5 0.5B through Ollama. It is not a diagnostic system.

## Experimental highlights

- Independent EEG holdout: 300 spectrograms from 10 participants; baseline accuracy 75.33%, fine-tuned accuracy 86.33%.
- Fine-tuned batch inference: median CPU 1792.865 ms versus NVIDIA T4 27.210 ms under the recorded Colab conditions.
- Local RAG concurrency: P95 full-response latency 2.483 s at one concurrent request and 23.5896 s at ten.
- Three-year reuse TCO: USD 611.48, a planning estimate rather than a supplier quotation or measured energy cost.

## Repository organization

| Directory | Purpose |
| --- | --- |
| 01_Final_Report | Final PDF |
| 02_EEG_Classification | Notebook, model checkpoints and evaluation |
| 03_RAG_Research_Assistant | Corpus, index and local inference |
| 04_Hardware_Benchmarking | Model and concurrency measurements |
| 05_Data_Storage_Network | Data-path evidence |
| 06_Distributed_Scalability | Proposed scaling and calculations |
| 07_Security_Governance | Risk assessment and proposed controls |
| 08_BOM_TCO | Economic analysis |
| 09_Experimental_Results | Consolidated workbook, original EEG tables and figures |
| 10_Presentation | Final PDF and editable PowerPoint |
| 11_Demo_Screenshots | Actual demonstration captures |
| 12_Reproducibility | Integrated entry point, dependencies, metrics inventory and installation |

The numbered evidence folders contain the published report, code, models, experimental results and technical defense. The integrated application setup is documented in [12_Reproducibility](12_Reproducibility/); the historical local demonstration is documented in [11_Demo_Screenshots](11_Demo_Screenshots/). Execution from a clean checkout of the current revision remains pending. Public Streamlit deployment is not yet verified. Local Ollama inference requires a running local Ollama server; a hosted dashboard cannot automatically access the student's localhost.

## Demonstration video

[Published demonstration release](https://github.com/mjpviverosriquelme-design/NeuroAI-ITAI3374-Final-Capstone/releases/tag/demo-2026-12-07) | [Download MP4](https://github.com/mjpviverosriquelme-design/NeuroAI-ITAI3374-Final-Capstone/releases/download/demo-2026-12-07/Grabacion.2026-12-06.235000.mp4). GitHub reports the asset Grabacion.2026-12-06.235000.mp4 (173,393,814 bytes) as uploaded in the published release. Its filename and size differ from the recording used for the December 7 timestamp review; the published asset has not been visually reviewed or hash-matched to that source.

## Scope and limitations

No clinical deployment or unrestricted multiuser access is approved. Proposed distributed infrastructure and security controls are not claimed to be implemented. Automated factual checks are preliminary and semantic review remains necessary.

## Data and references

- PhysioNet EEG Motor Movement/Imagery Dataset: https://physionet.org/content/eegmmidb/1.0.0/
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
- Qwen model: https://ollama.com/library/qwen2.5

Only approved public or synthetic data should be published. Never upload credentials, private records, or secrets.

## AI-use disclosure

Generative AI assisted software development, debugging, analysis, visualization and documentation. The student executed experiments in Colab and Windows and preserved the results. AI-assisted interpretations and cost assumptions are distinguished from measurements.

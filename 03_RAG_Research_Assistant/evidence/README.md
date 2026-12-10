# RAG execution evidence — December 10, 2026

Local Windows PowerShell verification of the corrected NeuroAI RAG repository.

| Step | Observed evidence | Screenshot |
|---|---|---|
| 1 | Ollama 0.40.19; qwen2.5:0.5b listed (397 MB). | Text transcript in project conversation. |
| 2 | Local `/api/tags` endpoint returned installed models. | Text transcript in project conversation. |
| 3 | Standalone Qwen generation responded to `What does EEG stand for?`; it incorrectly described EEG as a brain imaging test. | `03_ollama_model_generation.webp` (pending upload) |
| 4 | Corrected repository cloned; `rag_documents`, `rag_index`, and five Python scripts listed. | `04_rag_repository_structure.webp` (pending upload) |

Steps 5–7 (indexing, retrieval, and comparative generation) are pending verification. Screenshots are actual user-provided terminal captures, not simulated experimental evidence.

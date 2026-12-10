# RAG execution evidence — December 10, 2026

Local Windows PowerShell verification of the corrected NeuroAI RAG repository. Steps 1–6 were observed in user-provided terminal output or screenshots. Step 7 remains pending.

| Step | Observed evidence | Screenshot |
|---|---|---|
| 1 | Ollama 0.40.19; qwen2.5:0.5b listed (397 MB). | Text transcript |
| 2 | Local `/api/tags` endpoint returned installed models. | Text transcript |
| 3 | Standalone Qwen generation responded to `What does EEG stand for?`; incorrectly described EEG as a brain imaging test. | `03_ollama_model_generation.webp` (pending upload) |
| 4 | Corrected repository cloned; `rag_documents`, `rag_index`, and five Python scripts listed. | `04_rag_repository_structure.webp` (pending upload) |
| 5 | Indexing generated five chunks and 89 indexed terms. | `05_rag_indexing.webp` (pending upload) |
| 6 | TF-IDF retrieval: 72 vocabulary terms; D01_C04 ranked first, cosine similarity 0.529171; retrieved 64 EEG channels and 160 Hz sampling frequency. | `06_tfidf_retrieval.webp` (pending upload) |
| 7 | Comparative generation with and without RAG. | Not yet executed in this verification session. |

See [terminal_verification_2026-12-10.md](terminal_verification_2026-12-10.md) for a transcription of the observed results. The four screenshots are original user-provided terminal captures; their binary upload is still pending. No new model comparison results or latency measurements are claimed. Original experimental JSON is preserved.

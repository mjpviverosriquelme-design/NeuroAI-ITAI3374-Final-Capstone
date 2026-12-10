# NeuroAI — Demonstration evidence report

ITAI 3374 | Maria Jose Viveros Riquelme | Review: December 10, 2026

The supplied 2 min 37 s screen recording dated December 7 shows the local integrated interface at `localhost:8512`: EEG Classification, RAG Research Assistant, and Experimental Metrics. It documents actual observed behavior, including failures. No new inference or benchmark was performed for this report. The archival EEG image is a separate historical capture.

| Timestamp | Observation | Assessment |
|---|---|---|
| 00:08–00:10 | CPU EEG sample; baseline incorrect, 61.83%, 187.55 ms | Observed failure |
| 00:22 | Both models incorrectly predict Eyes Closed for recorded Eyes Open; 68.75% / 99.08%; 100.61 / 95.47 ms | Observed failure; high softmax is not certainty |
| 00:48 | Invalid image rejected; no model called | Demo control observed |
| 00:56 | Simulated unauthorized access denied | Simulation only |
| 01:44 | D01_C04 retrieved, 0.5292 similarity, 14.835 s, model called True; document contains 64 channels and 160 Hz | Retrieval works; answer omits both facts |
| 02:08 | Acceptance criteria and concurrency | Saved results, 5 PASS / 4 FAIL |
| 02:16 | Resource monitoring and request measurements | Saved results |
| 02:24 | Addendum worksheet and expected cases | Saved results, not independent semantic review |
| Separate archive | Prior EEG screenshot: baseline incorrect, fine-tuned correct | Historical capture, not this recording |

See `NeuroAI_Demonstration_Evidence_Report.pdf`, `video_evidence_manifest.csv`, `video_source_provenance.json`, `acceptance_criteria_from_video.csv`, and [reproducibility verification matrix](reproducibility_verification_matrix.csv). Video frames omit the browser chrome; no application content was altered. Full recording retained separately. The current repository revision still requires a clean-checkout execution. Academic use only.

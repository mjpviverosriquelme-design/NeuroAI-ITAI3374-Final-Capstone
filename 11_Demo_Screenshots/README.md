# NeuroAI — Demonstration evidence

ITAI 3374 | Final Capstone | Maria Jose Viveros Riquelme

## December 7, 2026 recorded local demonstration

A 157-second screen recording shows the three integrated modules running locally at localhost:8512. Visual review on December 10 identified the following observations.

| Timestamp | Evidence | Assessment |
|---|---|---|
| 00:08–00:10 | EEG input, CPU and baseline prediction | Baseline incorrect; 61.83% softmax, 187.55 ms |
| 00:22 | Both models predict Eyes Closed for Eyes Open | Both incorrect; baseline 68.75%, 100.61 ms; fine-tuned 99.08%, 95.47 ms |
| 00:48 | Invalid image rejection | Demo control observed; no model called |
| 00:56 | Unauthorized access rejection | Simulated control, not production identity or authorization |
| 01:44 | RAG source D01_C04, 0.5292 cosine similarity, 14.835 s, model called | Relevant retrieval observed; generated answer omits 64 channels and 160 Hz |
| 02:08 | Acceptance criteria and concurrency | Historical dashboard: five PASS, four FAIL |
| 02:16 | Request and resource monitoring | Previously saved results displayed |
| 02:24 | Addendum worksheet and expected cases | Historical data displayed; human semantic review remains separate |

A separate archived EEG screenshot shows an incorrect baseline prediction and a correct fine-tuned prediction. This screenshot is not from the December 7 recording.

## Full demonstration video

[Published demonstration release](https://github.com/mjpviverosriquelme-design/NeuroAI-ITAI3374-Final-Capstone/releases/tag/demo-2026-12-07) | [Download MP4](https://github.com/mjpviverosriquelme-design/NeuroAI-ITAI3374-Final-Capstone/releases/download/demo-2026-12-07/Grabacion.2026-12-06.235000.mp4). GitHub reports the asset Grabacion.2026-12-06.235000.mp4 (173,393,814 bytes) as uploaded in the published release. Its filename and size differ from the recording used for the December 7 timestamp review; the published asset has not been visually reviewed or hash-matched to that source.

## Evidence package

The six-page report, nine video frames, prior EEG capture, timestamp/hash manifest, source provenance and transcribed acceptance criteria have been prepared for binary upload in the folder 11/12 evidence package. They are not asserted to be published until verified. Browser chrome was cropped to omit personal tab details; no application content was altered. The source recording remains separately retained (157 seconds, SHA-256 dc293f6cded1fe562978a4ec4ff40dad5fb3854fae1e50fa68db8fe2fcf881e4).

Earlier terminal evidence remains in [section 03](../03_RAG_Research_Assistant/evidence/).

## Limits

Historical local execution is supported by the recording; execution from a clean checkout of the current Git revision is still pending. No new inference, performance benchmark, production security test or independent semantic review was performed during this documentation audit. See [reproducibility](../12_Reproducibility/).

# Reproducibility evidence — review of December 7 recording

The supplied recording demonstrates a historical local integrated NeuroAI session. It does not establish that the current Git revision installs or runs without error. The version of the source code running in the recording was not identified by commit SHA.

## Reproduction sequence

1. Follow [installation instructions](README.md) in a clean checkout; capture Python, dependency, Ollama and model versions.
2. Set EEG_ARCHIVE to the original archive and check existence; run the integrated Streamlit application locally.
3. Compare CPU predictions against recorded holdout labels. Preserve incorrect predictions and uncalibrated softmax scores.
4. Run invalid-input and simulated access tests. Do not treat the simulation as production authorization.
5. Ask: How many EEG channels were used, and what was the sampling frequency? Verify the retrieved passage, source ID and actual answer. The historical recording retrieves 64 channels and 160 Hz but fails to answer both facts.
6. Open Experimental Metrics and compare saved values against the published CSVs. The current metrics inventory differs from the original recorded dashboard; verify the current version separately.
7. Record the current commit, command, dependency versions, outputs, and test disposition.

See [demonstration evidence](../11_Demo_Screenshots/README.md). No new run or production deployment was performed for this video review.

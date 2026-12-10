# NeuroAI Reproducibility Assessment

Author: Maria Jose Viveros Riquelme
Course: ITAI 3374
Verification date: December 10, 2026

## Verification Results

- Total checks: 30
- PASS: 28
- FAIL: 1
- REVIEW: 0
- NOT RUN: 1
- Executed checks pass rate: 96.55%

## Experimental Findings

- Nine software dependencies imported successfully.
- No broken dependency requirements were detected.
- EEG archive integrity verified: 1,054 entries.
- Both ResNet-18 checkpoint SHA-256 hashes matched.
- Baseline accuracy: 226/300 (75.33%).
- Fine-tuned accuracy: 259/300 (86.33%).
- Accuracy improvement: 11 percentage points.
- Ten experimental metric tables verified.
- RAG retrieval reproduced source D01_C04.
- Cosine similarity: 0.529170877.
- Live CPU inference verified for both EEG models.
- Fourteen JSON files passed structural validation.

## Limitations

RAG factual generation failed to include all required
facts and the source identifier.

Historical accuracy was recalculated from saved
predictions. Live EEG inference covered one sample.

Independent installation, full holdout inference,
external archive availability and manual browser
verification remain pending.

## Evidence and Provenance

Historical evidence and new verification results
are stored separately. Publication copies were
subject to local username anonymization.

## Conclusion

The project demonstrates partial computational
reproducibility, experimental traceability and
documented technical limitations.

NeuroAI is an academic research prototype,
not approved for clinical deployment.

# Integrity and provenance

The local verifier writes SHA-256 hashes of essential source, models and historical prediction tables for each run. The EEG archive hash is recorded in the corresponding run metadata; the archive is kept outside the Git repository. The manifest describes the exact local bytes (Git line-ending conversion can change hashes). The generated manifest is not a historical December 7 manifest and does not independently prove scientific validity.

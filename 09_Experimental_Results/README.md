# NeuroAI — Experimental Results

ITAI 3374 | Final Capstone | Maria Jose Viveros Riquelme

[Consolidated experimental evidence](NeuroAI_Consolidated_Experimental_Evidence%20%284%29.xlsx) contains 28 worksheets, including the dashboard, EEG design/statistics, hardware, RAG, concurrency, scaling, governance, economics, acceptance, sources and raw result tables. The workbook is byte-identical to the archived project copy. Its stored cells contain no spreadsheet error values; no new model inference or training was performed.

## Independent EEG result verification

The 27 original data files (26 CSV and one JSON) were located in results_GitHub.zip and cross-checked byte-for-byte against the updated project evidence package. The two 300-row prediction files were independently counted:

| Metric | Baseline | Fine-tuned |
|---|---:|---:|
| Correct / 300 | 226 | 259 |
| Accuracy | 75.33% | 86.33% |
| Macro F1 (reported) | 0.7528 | 0.8624 |

Accuracy improvement: 11 percentage points. Ten independent subjects contributed 30 spectrograms each. The original partition CSVs contain 420 training, 90 validation, 90 test and 300 external spectrograms, with non-overlapping participant identifiers (14, 3, 3 and 10 participants). The paired participant analysis reports t(9) = 4.7143, p = 0.001098, 95% CI 5.72–16.28 percentage points, and Cohen dz = 1.4908. The results are academic, not clinical validation.

## Evidence inventory and boundaries

The workbook, 27 individual results files and two project figures are now published. All 29 recovered files match the archived files by Git blob SHA. Their paths are [original_eeg_csv/](original_eeg_csv/) (26 CSV + one JSON), [participant_model_comparison.png](participant_model_comparison.png) and [comparative_confusion_matrices.png](comparative_confusion_matrices.png). These are original project files, not reconstructed measurements.

The workbook consolidates other recorded evidence and modeled scenarios. It is not a substitute for individual execution records. A preliminary addendum match count (9/15) must not be confused with independent human semantic review; the [governance worksheet](../07_Security_Governance/Evidence_49/semantic_review_worksheet.json) still records pending human verdicts. Hardware measurements are in [section 04](../04_Hardware_Benchmarking/); data/storage/network in [section 05](../05_Data_Storage_Network/); scalability in [section 06](../06_Distributed_Scalability/); governance in [section 07](../07_Security_Governance/); costs in [section 08](../08_BOM_TCO/).

See the [final report](../01_Final_Report/NeuroAI_Final_Capstone_Report_2026.pdf) for methods, interpretation and limitations.

# E59–E60 — Concurrency and observability (historical summary)

Sources: consolidated experimental evidence workbook, **Concurrency** sheet; final report, page 13 (E43/E59–60).

The historical experiment issued 20 repeated requests at each of 1, 5 and 10 active clients, with the same EEG channel/frequency question. A warm-up request was excluded; client timing began in the worker and ended at parsed response. P95 used linear interpolation. The recorded 60 requests completed without technical errors and matched the repeated expected fact automatically; this does not establish general accuracy.

| Active clients | Mean host CPU | Peak host RAM | P95 response |
|---:|---:|---:|---:|
| 1 | 71.97% | 88.0% | 2.4830 s |
| 5 | 85.47% | 93.5% | 17.3091 s |
| 10 | 78.43% | 89.6% | 23.5896 s |

The report records 559 host resource samples. P95 increased approximately 9.50× between one and ten clients, whereas throughput increased approximately 2.94%. The observed pattern is compatible with waiting or serialized service, not proof of internal queuing or parallel model execution. Host RAM includes other processes. Median stage durations must not be subtracted as if paired. TTFT, internal queue timing, production queue depth and per-user authorization are not established. Six observability cross-check fields remained unmapped in the report.

Proposed monitoring: repeated P95 above 3 s, RAM above 85%, missing or changed model digest, and unsupported answers. Proposed instrumentation: submission, admission, first token and completion timestamps. These are proposed controls, not implemented production guarantees.

[reported_concurrency_summary.csv](reported_concurrency_summary.csv) exports the workbook's reported aggregates; it is **not** the original concurrency_summary.csv. Original Windows records (including concurrency_summary.csv, request_measurements.csv and resource_samples.csv) and the E59–60 archive remain pending access. No per-request rows have been fabricated.

# NeuroAI — Distributed Computing and Scalability

Maria Jose Viveros Riquelme | ITAI 3374 | Fall 2026

This directory documents the historical single-host concurrency benchmark, proposed distributed RAG architecture, theoretical parallel overhead, and conditional infrastructure growth scenarios. The project remains a supervised academic prototype; multi-node deployment has not been implemented or benchmarked.

## Evidence inventory

| Evidence | Contents | Publication status (December 10, 2026) |
|---|---|---|
| [E61 — Distributed Architecture](Evidence_61_Distributed_Architecture/) | Four CSV/JSON pairs: architecture, load balancing, strategies, observed concurrency | 8 original evidence files published |
| [E62 — Parallel Overhead](Evidence_62_Parallel_Overhead/) | Amdahl analysis, concurrency scaling, parallel formulas, parallel overhead example and synchronization example | 10 recovered CSV/JSON exports published from the HTML report; 10 original files on the author's computer remain pending |
| [E63 — Data, Storage and Network](../05_Data_Storage_Network/Evidence_63_Data_Storage_Network/) | Data inventory, storage and theoretical transfer calculations | Published separately in section 05 |
| [E64 — Scaling and Expansion](Evidence_64_Scaling_and_Expansion/) | Seven CSV/JSON pairs: expansion criteria, infrastructure decision, findings, RAM scenarios, references, replica capacity and scaling options | 14 evidence files published |
| [Distributed Scalability Report](NeuroAI_Distributed_Scalability_Report.html) | Full historical report, including E61–E64 tables and methodological limitations | Published |

The E62 tables are documented in the HTML report and exported as five CSV/JSON pairs under E62/Recovered_From_Report. These exports are not the original Windows files or a newly executed experiment. The original files should be retained and uploaded separately.

## 1. Historical concurrency benchmark

The single-host RAG benchmark used 20 repeated requests per active-client setting (60 requests in total). The fixed EEG question, historical measurements and scope limitations are documented in [section 04](../04_Hardware_Benchmarking/Evidence_59_60/).

| Active clients | Requests | P50 (s) | P95 (s) | Throughput (req/s) | Peak host RAM |
|---:|---:|---:|---:|---:|---:|
| 1 | 20 | 2.3365 | 2.4830 | 0.4255 | 88.0% |
| 5 | 20 | 12.3458 | 17.3091 | 0.3694 | 93.5% |
| 10 | 20 | 21.7717 | 23.5896 | 0.4380 | 89.6% |

Relative to one active client, ten clients increased P95 by about 9.50× while throughput increased only 2.94%. This pattern motivates bottleneck diagnosis and restricted concurrency. It does not establish server-side parallelism, internal queue duration or production service capacity. The RAM metric is host-wide, not model-only.

## 2. Proposed distributed architecture (E61)

Proposed request flow: gateway → identity and authorization checks → health-aware load balancer → independent TF-IDF/Qwen workers → response and review. Versioned approved corpora and indexes would be synchronized across workers. Observability would record latency, errors and worker resources.

Round Robin is proposed for equivalent workers; Least Connections is an alternative for variable inference lengths. Readiness checks would exclude unavailable workers. For 20 requests, idealized allocation over 1, 2, 3 and 4 workers is respectively 20; 10/10; 7/7/6; and 5/5/5/5. These are allocation examples, not observed distributed execution.

Authentication is not implemented, per-user authorization is not integrated, and multi-node health checks, routing and synchronization are proposed rather than deployed.

## 3. Parallel overhead and fixed-workload scaling (E62)

Source: the published HTML report, sections Parallel and Distributed Computing Formulas, Amdahl Law, Illustrative Parallel EEG Processing Example and Hypothetical Index Update Synchronization.

| Concept | Formula |
|---|---|
| Speedup | S(p) = T1 / Tp |
| Parallel efficiency (%) | E(p) = 100 × S(p) / p |
| Total parallel overhead (processor-seconds) | To = p × Tp − T1 |
| Communication time (s) | Tc = α + D / B |
| Barrier waiting (s) | Wi = Tmax − Ti |
| Amdahl's law | S(p) = 1 / ((1 − f) + f / p) |
| Ideal independent replica capacity | Qn = n × Q1 |

T1 and Tp are serial and parallel elapsed times for the same workload; p is the number of equivalent processing units; f is the hypothetical parallelizable fraction; α is fixed communication latency; D is data size in bytes; B is bandwidth in bytes/s; Ti is a worker's completion time; Tmax is the last completion time at the barrier.

### Amdahl's law — theoretical speedup

| Parallel fraction | 1 unit | 2 units | 4 units | 8 units |
|---:|---:|---:|---:|---:|
| 50% | 1.0000 | 1.3333 | 1.6000 | 1.7778 |
| 80% | 1.0000 | 1.6667 | 2.5000 | 3.3333 |
| 95% | 1.0000 | 1.9048 | 3.4783 | 5.9259 |

Example: at f = 0.80 and p = 4, ideal speedup is 2.5× and efficiency is 62.5%. This is a hypothetical fixed-workload calculation, not an estimate of the measured RAG application's parallel fraction.

The report's hypothetical EEG preprocessing example uses T1 = 100 s, p = 4 and Tp = 45 s: speedup 2.2222×, efficiency 55.5556%, and total overhead 80 processor-seconds. The hypothetical synchronization example uses worker completion times 8, 10 and 12 seconds; barrier waiting is 4, 2 and 0 seconds. Neither example was measured. Active RAG clients are not interchangeable with equivalent processing units.

## 4. Infrastructure expansion (E64)

Independent replica capacity is modeled as Qn = n × Q1 × η, with Q1 = 0.4255 requests/s and assumed efficiency η. This represents aggregate capacity, not Amdahl speedup for a single job.

| Workers | 70% efficiency | 85% efficiency | 100% efficiency |
|---:|---:|---:|---:|
| 1 | 0.2978 | 0.3617 | 0.4255 |
| 2 | 0.5957 | 0.7233 | 0.8510 |
| 3 | 0.8935 | 1.0850 | 1.2765 |
| 4 | 1.1914 | 1.4467 | 1.7020 |

All rates are hypothetical requests/s. No worker replicas were deployed or benchmarked.

The fixed-demand memory scenario assumes 7.3033 GiB of host demand:

| RAM capacity (GiB) | Estimated utilization | Estimated headroom (GiB) |
|---:|---:|---:|
| 7.811 | 93.5% | 0.5077 |
| 16 | 45.6455% | 8.6967 |
| 32 | 22.8228% | 24.6967 |

Actual memory demand and compatibility must be measured before or after any hardware change as appropriate. Small rounding differences reflect the precision of the historical source values.

## 5. Conditional growth path and acceptance criteria

Retain existing hardware for supervised academic use. Evaluate RAM expansion and workload isolation first, GPU acceleration for justified EEG batch workloads second, and independent RAG replicas third. A distributed single-job EEG deployment is not currently justified.

Proposed expansion triggers include repeated representative P95 above 3 s, repeated host RAM above 85%, sustained demand exceeding approved capacity, and failure to meet an agreed EEG batch deadline. Diagnose bottlenecks before purchasing hardware. Broader or private multiuser release requires integrated and verified authorization.

## 6. Verification and evidence boundaries

The December 10 documentation review inspected the 8 E61 and 14 E64 CSV/JSON records, and the HTML report. Their paired tables and the key concurrency, Amdahl and replica-capacity results agree at the reported precision. The original E62 files were not available in the remote repository at the time of review; their five reported tables were extracted from the HTML report into 10 clearly identified CSV/JSON exports. The six unmapped observability cross-check fields noted in that report remain unresolved. No new hardware, network, distributed or inference tests were performed. No screenshots or raw logs have been reconstructed or fabricated.

## References

- [NeuroAI Distributed Scalability Report](NeuroAI_Distributed_Scalability_Report.html), Evidence 61–64, 20261207_095002_862772.
- [Final capstone report](../01_Final_Report/NeuroAI_Final_Capstone_Report_2026.pdf), sections 6–8.
- [Consolidated experimental evidence](../09_Experimental_Results/NeuroAI_Consolidated_Experimental_Evidence%20%284%29.xlsx).
- [Hardware benchmarking](../04_Hardware_Benchmarking/) and [Data, Storage and Network](../05_Data_Storage_Network/).
- Amdahl, G. M. (1967). [Validity of the single processor approach to achieving large scale computing capabilities](https://doi.org/10.1145/1465482.1465560).
- ITAI 3374 Final Review Class Lecture, slide 28; Lab 3 Storage and Network Throughput (as identified in the project's original references table).

Source: author's recorded academic evidence. Documentation reorganized for repository navigation and reproducibility.

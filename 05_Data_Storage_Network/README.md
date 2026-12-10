# NeuroAI — Data, Storage and Network

Maria Jose Viveros Riquelme | ITAI 3374 | Fall 2026

This directory documents data inventory, historical storage measurements, theoretical network transfer calculations and proposed data placement for the NeuroAI academic prototype. Evidence 63 is preserved in its existing CSV and JSON formats.

## Evidence inventory

Each dataset has both CSV and JSON representations in [Evidence_63_Data_Storage_Network](Evidence_63_Data_Storage_Network/).

| Dataset | Purpose | Evidence type |
|---|---|---|
| archive_inventory | EEG archive size, file count and recorded SHA-256 | Recorded inventory |
| archive_breakdown | File counts and uncompressed size by extension | Recorded inventory |
| dataset_inventory | Participant-separated EEG partitions | Recorded dataset inventory |
| rag_storage | Corpus and index size | Historical measured storage |
| historical_storage | Lab 3 read/write rates | Historical measurement |
| network_transfer | Transfer time across four link speeds | Theoretical calculation |
| storage_network_comparison | Simplified storage/network throughput limit | Illustrative upper bound |
| data_placement | Proposed location of data, model weights and logs | Proposed design/policy |

## Data inventory

The recorded archive ITAI3374_EEG_Final_Capstone.zip contains 1,005 files, 149.424 MiB compressed and 189.1917 MiB uncompressed. Its SHA-256 is preserved in archive_inventory.csv/json. The archive itself was not rehashed during this documentation update.

| Partition | Participants | EEG recordings | Spectrograms |
|---|---:|---:|---:|
| Training | 14 | 28 | 420 |
| Validation | 3 | 6 | 90 |
| Initial test | 3 | 6 | 90 |
| Independent holdout | 10 | 20 | 300 |
| Total | 30 | 60 | 900 |

The archive inventory counts 910 PNG files, whereas the scientific dataset inventory counts 900 spectrograms. These are different inventories; the remaining PNG files are not classified in these tables. Do not infer additional samples from the archive count.

Historical RAG storage: one document (988 bytes) and four index files (13,904 bytes). These sizes refer to the recorded experiment, not a fresh measurement of the current repository.

## Storage and network methodology

The historical Lab 3 measurement for a 64 MiB file recorded 435.47 MB/s write and 557.84 MB/s read. These are historical results, not current sustained-storage measurements.

Assumptions: decimal network units (1 Gbps = 1,000 Mbps; 1 TB = 1,000,000 MB), 80% effective link efficiency, no additional application or storage overhead. Archive size in MiB is converted to decimal MB before computing transfer time.

- Effective rate (MB/s) = nominal Gbps × 1000 × 0.80 / 8.
- Transfer time (s) = data size (MB) / effective rate (MB/s).
- Simplified serial-path throughput upper bound = min(effective network rate, historical storage read rate). This is an illustrative bottleneck comparison, not a measurement or prediction of full end-to-end transfer.

| Nominal link | Effective MB/s | 1 TB (min) | EEG ZIP (s) | Possible limiting stage |
|---|---:|---:|---:|---|
| 1 Gbps | 100 | 166.6667 | 1.566824 | Network |
| 10 Gbps | 1000 | 16.6667 | 0.156682 | Storage |
| 25 Gbps | 2500 | 6.6667 | 0.062673 | Storage |
| 100 Gbps | 10000 | 1.6667 | 0.015668 | Storage |

At 1 Gbps, modeled network throughput is below the historical storage read rate. At 10 Gbps and above, storage may become the limiting stage under the simplified model. This comparison alone does not justify a network upgrade or establish actual transfer speed.

## Data placement and reproducibility

- Preserve original EEG recordings in versioned local or approved research storage.
- Keep prepared spectrograms and model weights on local storage near compute resources.
- Verify model and archive integrity using recorded hashes where available.
- In a future multi-node design, keep Qwen model copies local to each worker and synchronize verified copies of the RAG corpus and index.
- Store experiment logs and backups in approved locations. Preserve participant-separated partitions.

These placement choices are proposals rather than evidence of a deployed multi-node infrastructure.

## Sources and limitations

- [Evidence 63](Evidence_63_Data_Storage_Network/): existing CSV/JSON records; the historical values are preserved.
- [Final capstone report](../01_Final_Report/NeuroAI_Final_Capstone_Report_2026.pdf), data, storage and network section (page 14).
- [Consolidated experimental evidence workbook](../09_Experimental_Results/NeuroAI_Consolidated_Experimental_Evidence%20%284%29.xlsx), Storage network sheet.
- [PhysioNet EEG Motor Movement/Imagery Dataset](https://physionet.org/content/eegmmidb/1.0.0/).

No storage or network tests were rerun during the December 10, 2026 documentation update. The archive, original Lab 3 logs and any separate E61–E62 records were not independently retrieved during this update. The theoretical transfer times are not observed network benchmarks. No screenshots are added.

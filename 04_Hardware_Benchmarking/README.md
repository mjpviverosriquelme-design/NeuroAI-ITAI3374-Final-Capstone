# NeuroAI — Hardware Benchmarking

Maria Jose Viveros Riquelme | ITAI 3374 | Fall 2026

This directory documents measured EEG model inference, hardware and memory characteristics, and historical local RAG benchmarking (E57–E60, with E43 concurrency observations). It is an academic prototype, not a production capacity certification.

## Contents

| File | Purpose |
|---|---|
| final_inference_benchmark.csv | 20 recorded batch inference repetitions: two models × two devices × five runs |
| final_inference_summary.csv | First inference, median, range and throughput for each model/device |
| hardware_inventory.csv | Colab environment and hardware configuration |
| memory_utilization.csv | Recorded RAM and incremental GPU peak; unavailable values remain blank |
| inference_benchmark.csv | Initial CPU/CUDA benchmark: ten runs |
| benchmark_summary.csv | Initial CPU/CUDA summary |
| NeuroAI_Hardware_Benchmarking (2).xlsx | Workbook consolidating the six original CSVs |
| Evidence_57_58/ | Recovered historical hardware sizing and repeated local RAG timing summaries |
| Evidence_59_60/ | Recovered historical concurrency and observability summaries |

## EEG benchmark methodology

ResNet-18 baseline and fine-tuned models were measured in the recorded Colab environment using the same input batch of 32 images, three warm-up runs and five measured repetitions per model/device condition. The recorded runtime has one physical CPU core, two logical cores, one PyTorch thread, 12.67 GiB RAM, PyTorch 2.14.1+cu130 and a Tesla T4 with 14.56 GiB VRAM. Compare forward-pass batch latency, not complete application latency. Throughput in images/s is batch size divided by batch latency in seconds. Speedup is the ratio of CPU to GPU median batch latency.

| Model | CPU median (ms) | CUDA median (ms) | Speedup | CPU images/s | CUDA images/s |
|---|---:|---:|---:|---:|---:|
| Baseline | 1688.324 | 36.432 | 46.34× | 18.954 | 878.360 |
| Fine-tuned | 1792.865 | 27.210 | 65.89× | 17.849 | 1176.041 |

Incremental GPU peak in the recorded memory table is 259.246 MiB for both CUDA conditions. This is not total device memory consumption.

## Local RAG benchmark and observability

Local Qwen2.5:0.5b via Ollama was evaluated separately from the EEG Colab test. E57–58 documents first-unloaded and five warm runs, and theoretical weight sizing. E59–60 documents historical concurrency and host resource observations; the fixed EEG question was repeated 20 times at each of 1, 5 and 10 active-client settings. The reported P95 full-response latencies were 2.4830, 17.3091 and 23.5896 seconds respectively. These are not TTFT, production SLA or direct measurements of internal queue duration.

## Provenance and limitations

- Six original EEG hardware CSVs are present in this repository. They were not overwritten during this documentation update.
- E57–60 subdirectory CSVs are **summary exports** of recorded historical results from the consolidated workbook, not the original Windows raw logs or newly executed experiments. Their filenames distinguish them from original measurement logs.
- Original E57–60 ZIP packages and individual request/resource logs were not accessible during the December 10 documentation update. Keep the originals for future traceability; do not treat the summaries as replacements for raw evidence.
- No screenshots are added in this update. No unmeasured values are imputed.
- Sources: [Final capstone report](../01_Final_Report/NeuroAI_Final_Capstone_Report_2026.pdf), sections 5–6 (report pages 11–13); [Consolidated experimental evidence workbook](../09_Experimental_Results/NeuroAI_Consolidated_Experimental_Evidence%20%284%29.xlsx), sheets Benchmark, Hardware sizing, RAG repeat timing, and Concurrency; original CSVs in this directory.

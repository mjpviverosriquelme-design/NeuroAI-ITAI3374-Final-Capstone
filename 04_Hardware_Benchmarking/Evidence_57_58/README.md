# E57–E58 — Hardware benchmarking (historical summary)

These tables are extracted from the consolidated experimental evidence workbook, sheets **Hardware sizing** and **RAG repeat timing**. They preserve reported values; they are not original machine logs. No experiment was rerun.

The recorded local host had four physical and eight logical CPU cores and 7.811 GiB RAM. The Qwen2.5:0.5b mixed-quantization GGUF was recorded as 397821319 bytes; theoretical parameter-only weight estimates exclude runtime overhead. The recorded Colab GPU was a T4 with 14.56 GiB VRAM and a 259.25 MiB incremental inference peak (rounded).

The first unloaded response took 4.8368 s; this is not proof of a cold OS cache. Five warm runs used the same prompt, seed and digest, with a reported median response time of 2.0572 s and 47 generated tokens per run. TTFT and production percentiles were not measured by this test.

Files: [reported_rag_repeat_timing.csv](reported_rag_repeat_timing.csv), [reported_hardware_sizing.csv](reported_hardware_sizing.csv).

Original archive: Evidence_57_58_Hardware_Benchmark_20261207_092021_432867.zip, identified on the student's computer but not accessible for this publication. Original raw records remain pending.

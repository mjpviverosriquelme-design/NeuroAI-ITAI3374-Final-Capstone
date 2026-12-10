# NeuroAI — Bill of Materials and Total Cost of Ownership

ITAI 3374 | Final Capstone | Maria Jose Viveros Riquelme

## Workbook and methodology

[NeuroAI BOM & TCO workbook](NeuroAI_BOM_TCO%20%286%29.xlsx) contains four worksheets: TCO, Assumptions, BOM, and Sensitivity. The published workbook is byte-identical to the archived project copy. Its 53 formulas were inventoried and no stored spreadsheet error cells were found; the base-case and sensitivity results below were independently checked from the stated assumptions.

The scenarios use three years, 250 operating days per year, four hours per day, and a planning electricity rate of $0.1591/kWh. Electricity cost = power (W) / 1000 × operating hours × electricity rate. TCO = CAPEX + OPEX (electricity, maintenance, cloud allowance and software).

| Scenario | CAPEX | Electricity | Maintenance + cloud | 3-year TCO |
|---|---:|---:|---:|---:|
| A — Reuse | $80 | $21.48 | $510 | $611.48 |
| B — Dedicated | $1,750 | $143.19 | $300 | $2,193.19 |
| C — Research | $6,500 | $310.25 | $750 | $7,560.25 |

| Hours/day (250 days/year) | A | B | C |
|---:|---:|---:|---:|
| 4 | $611.48 | $2,193.19 | $7,560.25 |
| 8 | $632.96 | $2,336.38 | $7,870.49 |
| 24 | $718.87 | $2,909.14 | $9,111.47 |

The reuse scenario is recommended for the current academic workload. Acquisition prices, average power, maintenance and cloud allowances are planning assumptions, not measured costs or verified quotations. The proposed dedicated and research GPUs were not benchmarked. Tax, labor, inflation, residual value and additional network fees are excluded. A 24-hour scenario here still assumes 250 days/year.

## Evidence status (December 10, 2026)

The complete [E65–E68 execution package](E65_68_20261207_101551/) is now published: 37 files, including 27 evidence files in E65–E68, five source CSVs and five run-level files. The three recorded reconciliation rows report zero differences from the original TCO values. The base-case and hours sensitivity tables agree with the published workbook at the displayed precision. The historical manifest lists 36 files (excluding itself); sampled file hashes were checked with Windows newline normalization, but the full remote hash audit remains incomplete and the Python script hash requires further reconciliation. The five workbook CSV exports are retained separately for provenance. See [economic evidence locator](EVIDENCE_LOCATOR.md). No new price research or power measurement was performed.

See [consolidated evidence](../09_Experimental_Results/NeuroAI_Consolidated_Experimental_Evidence%20%284%29.xlsx), sheets TCO, TCO sensitivity and BOM; [final report](../01_Final_Report/NeuroAI_Final_Capstone_Report_2026.pdf), section 10; and [technical defense](../10_Presentation/NeuroAI_Final_Technical_Defense_Updated%20%282%29.pdf).

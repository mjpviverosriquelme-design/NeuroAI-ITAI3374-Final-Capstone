# NeuroAI — Security and Governance (E49–E56)

ITAI 3374 | Final Capstone | Maria Jose Viveros Riquelme

Original evidence run: 20261207_090818_821207.

Start with the [HTML report](01_NeuroAI_Security_and_Governance_Report.html) and [evidence locator](EVIDENCE_LOCATOR.md).

## Evidence inventory

| Evidence | Topic | Files | Main table rows |
|---|---|---:|---:|
| [E49](Evidence_49/) | Verification and failure analysis | 6 | 6 |
| [E50](Evidence_50/) | Accountability and RACI | 2 | 6 |
| [E51](Evidence_51/) | Security control matrix | 2 | 14 |
| [E52](Evidence_52/) | Human review and override | 3 | 7 |
| [E53](Evidence_53/) | Monitoring and auditability | 3 | 10 |
| [E54](Evidence_54/) | Retest and escalation | 3 | 8 |
| [E55](Evidence_55/) | Data governance | 2 | 11 |
| [E56](Evidence_56/) | NIST AI RMF and release decision | 5 | 8 |
| Total | | 26 | 70 |

Seven supporting report, summary, inventory and reference files, this README and the locator bring the total to 35 documents, excluding .gitkeep.

## Supporting documents

- [HTML report](01_NeuroAI_Security_and_Governance_Report.html)
- [Evidence summary](02_Governance_Evidence_Summary_E49_E56.csv)
- [Control implementation status](03_Security_Control_Implementation_Status.csv)
- [Evidence verification](04_Experimental_Evidence_Verification.csv)
- [Historical source inventory](05_Original_Source_Provenance_Inventory.csv)
- [Historical SHA-256 manifest](06_Historical_Evidence_SHA256_Manifest.csv)
- [References](07_Security_and_Governance_References.json)

## Findings

E49 records 8 PASS and 3 FAIL outcomes in 11 failure tests. The instructor addendum records 15 UNKNOWN outcomes; comparative retrieval records 8 FAIL, 4 MATCH and 6 ABSTAIN across 18 cases. All 44 human verdicts in the semantic review worksheet remain PENDING.

E51 documents 14 controls: one configured, one implemented, one isolated test, two recorded, two tested, one not implemented, one not integrated, four proposed and one partial. E52–E54 include review, audit and incident log templates; blank templates do not establish operational use. E55 documents proposed data governance policies, and E56 maps the project to GOVERN, MAP, MEASURE and MANAGE.

The release recommendation is APPROVE WITH CONDITIONS for supervised academic demonstration; its status is PROPOSED_NOT_ACTIVATED. Clinical diagnosis, autonomous decisions, confidential information processing and unrestricted multiuser operation are excluded.

## Repository audit — December 10, 2026

All 26 numbered evidence files are present. Historical SHA-256 values were reproduced from the published text by restoring Windows CRLF endings (record boundaries only for the semantic review CSV, preserving embedded newlines). Raw LF-normalized Git bytes need not have the same hashes as the Windows source. All 11 JSON documents parsed successfully. The eight primary table row counts agree with the evidence summary.

The inventories are historical and refer also to copied source material outside these 26 files. The empty evidence_gaps.json was deliberately omitted; its absence does not establish that all governance requirements are satisfied. Historical PASS labels are not independent semantic validation. No new security tests, secret scan, or independent human review were performed during this audit.

## References

- [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1)
- [Final capstone report](../01_Final_Report/NeuroAI_Final_Capstone_Report_2026.pdf)
- [Consolidated workbook](../09_Experimental_Results/NeuroAI_Consolidated_Experimental_Evidence%20%284%29.xlsx)

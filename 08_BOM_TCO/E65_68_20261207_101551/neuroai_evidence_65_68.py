import csv
import json
import html
import shutil
import hashlib
import webbrowser

from pathlib import Path
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP

ROOT = Path.cwd()
STAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
RUN = ROOT / "rag_evidence" / ("E65_68_" + STAMP)
RUN.mkdir(parents=True)

tables = []
issues = []
sources = []

def money(x):
    return float(Decimal(str(x)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    ))

def save(section, name, title, rows):
    folder = RUN / section
    folder.mkdir(exist_ok=True)

    with (folder / (name + ".csv")).open(
        "w", newline="", encoding="utf-8-sig"
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=list(rows[0])
        )
        writer.writeheader()
        writer.writerows(rows)

    (folder / (name + ".json")).write_text(
        json.dumps(rows, indent=2),
        encoding="utf-8"
    )

    tables.append((title, rows))

def records(fields, values):
    return [dict(zip(fields, v)) for v in values]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# =====================================================
# E65 - BILL OF MATERIALS
# =====================================================

bom = records(
    ["Component", "A_Reuse", "B_Dedicated", "C_Research"],
    [
        ("CPU", "Intel i5-8365U", "Ryzen 7 7700X", "Ryzen 9 9950X"),
        ("GPU", "CPU / Colab T4", "RTX 5060 Ti 16GB", "RTX 5090 32GB"),
        ("RAM", "8 GB existing", "32 GB", "64 GB"),
        ("Storage", "Existing SSD", "1 TB NVMe", "2 TB NVMe"),
        ("Network", "Existing link", "1 Gbps target", "2.5 Gbps target"),
        ("OS", "Windows 11", "Windows/Linux", "Linux"),
        ("EEG stack", "PyTorch/Colab", "PyTorch/CUDA", "PyTorch/CUDA"),
        ("RAG stack", "Ollama/Qwen/TF-IDF", "Ollama/Qwen/TF-IDF", "Ollama/Qwen/TF-IDF"),
        ("Interface", "Streamlit", "Streamlit", "Streamlit"),
        ("Cooling", "Existing laptop", "Active cooling", "High-performance cooling"),
        ("Support", "Self-managed", "Warranty allowance", "Technical support"),
        ("Validation", "Academic prototype tested", "Untested proposal", "Untested proposal")
    ]
)

save("E65", "bom", "Bill of Materials", bom)

configs = records(
    ["Configuration", "Computer", "Backup", "UPS",
     "Power_W", "Maintenance", "Cloud", "Software"],
    [
        ("Reuse", 0, 80, 0, 45, 150, 360, 0),
        ("Dedicated", 1500, 100, 150, 300, 300, 0, 0),
        ("Research", 6000, 200, 300, 650, 750, 0, 0)
    ]
)

for c in configs:
    c["CostBasis"] = "Historical planning estimate"
    c["PowerBasis"] = "Assumed, not measured"

save("E65", "budget_inputs", "Budget Assumptions", configs)

# =====================================================
# E66 - THREE-YEAR TCO
# =====================================================

def calculate(c, hours=4, days=250, rate="0.1591"):
    total_hours = hours * days * 3

    energy = (
        Decimal(str(c["Power_W"]))
        / Decimal("1000")
        * total_hours
    )

    electricity = energy * Decimal(str(rate))

    capex = (
        c["Computer"] + c["Backup"] + c["UPS"]
    )

    opex = (
        electricity
        + c["Maintenance"]
        + c["Cloud"]
        + c["Software"]
    )

    tco = Decimal(capex) + opex

    return {
        "Configuration": c["Configuration"],
        "Hours_day": hours,
        "Days_year": days,
        "Years": 3,
        "Total_hours": total_hours,
        "Power_W": c["Power_W"],
        "Rate_USD_kWh": float(rate),
        "Energy_kWh": float(energy),
        "CAPEX_USD": money(capex),
        "Electricity_USD": money(electricity),
        "Maintenance_USD": c["Maintenance"],
        "Cloud_USD": c["Cloud"],
        "Software_USD": c["Software"],
        "OPEX_USD": money(opex),
        "TCO_USD": money(tco),
        "Annual_USD": money(tco / 3),
        "Monthly_USD": money(tco / 36)
    }

base = [calculate(c) for c in configs]

save("E66", "three_year_tco", "Three-Year TCO", base)

original = [611.48, 2193.19, 7560.25]

reconciliation = []

for row, old in zip(base, original):
    difference = money(row["TCO_USD"] - old)

    reconciliation.append({
        "Configuration": row["Configuration"],
        "Original_USD": old,
        "Recalculated_USD": row["TCO_USD"],
        "Difference_USD": difference,
        "Status": "MATCH" if difference == 0 else "REVIEW"
    })

save("E66", "reconciliation",
     "Historical Budget Reconciliation", reconciliation)

# =====================================================
# E67 - SENSITIVITY ANALYSIS
# =====================================================

sensitivity = [
    calculate(c, hours)
    for hours in [4, 8, 24]
    for c in configs
]

save("E67", "hours_sensitivity",
     "Operating Hours Sensitivity", sensitivity)

continuous = [
    calculate(c, 24, 365)
    for c in configs
]

save("E67", "continuous_operation",
     "Continuous 24/7 Operation", continuous)

rates = [
    calculate(c, 4, 250, rate)
    for rate in ["0.12", "0.1591", "0.20", "0.25"]
    for c in configs
]

save("E67", "electricity_sensitivity",
     "Electricity Rate Sensitivity", rates)

cloud = []

for budget in [0, 180, 360, 720]:
    c = configs[0].copy()
    c["Cloud"] = budget
    result = calculate(c)

    cloud.append({
        "Cloud_3yr_USD": budget,
        "Cloud_monthly_USD": money(budget / 36),
        "TCO_USD": result["TCO_USD"],
        "Status": "Conditional planning scenario"
    })

save("E67", "cloud_sensitivity",
     "Optional EEG Cloud Budget", cloud)

# =====================================================
# E68 - INFRASTRUCTURE DECISION
# =====================================================

reuse = base[0]["TCO_USD"]

comparison = []

for row in base:
    cost = row["TCO_USD"]

    comparison.append({
        "Configuration": row["Configuration"],
        "TCO_USD": cost,
        "ExtraCost_USD": money(cost - reuse),
        "ReuseSavings_pct": round(
            (1 - reuse / cost) * 100, 2
        ),
        "TCO_multiple": round(cost / reuse, 4)
    })

save("E68", "economic_comparison",
     "Economic Comparison", comparison)

growth = records(
    ["Stage", "Decision", "Evidence", "Condition"],
    [
        (0, "Reuse current hardware",
         "Single-client P95 2.483 s",
         "Supervised academic use only"),
        (1, "Evaluate RAM upgrade",
         "Peak host RAM 93.5%",
         "Confirm repeated memory pressure and compatibility"),
        (2, "Evaluate GPU workstation",
         "EEG GPU speedup 65.8899x",
         "Confirm representative workload and cost benefit"),
        (3, "Evaluate independent RAG workers",
         "P95 23.5896 s at 10 concurrent requests",
         "Confirm sustained demand and implement authorization"),
        (4, "Evaluate storage/network expansion",
         "EEG archive 189.1917 MiB uncompressed",
         "Confirm actual data movement bottleneck")
    ]
)

save("E68", "growth_plan",
     "Infrastructure Growth Plan", growth)

rag = records(
    ["Component", "Cost", "Basis"],
    [
        ("Local Qwen API", "0 external token fees assumed",
         "Local Ollama inference"),
        ("Existing Qwen model", "0 additional acquisition",
         "Model already installed"),
        ("Software", "0 additional license fees assumed",
         "Existing academic stack"),
        ("Electricity", "Not separately measured",
         "Included only through assumed combined active power"),
        ("RAM expansion", "Not purchased",
         "Conditional future investment"),
        ("Security administration", "Not quantified",
         "Labor excluded from original TCO")
    ]
)

save("E68", "rag_incremental_cost",
     "Incremental RAG Costs", rag)

formulas = records(
    ["Concept", "Formula"],
    [
        ("CAPEX", "Computer + Backup + UPS"),
        ("Operating hours", "Hours/day * Days/year * 3"),
        ("Energy kWh", "Power W / 1000 * Operating hours"),
        ("Electricity", "Energy kWh * USD/kWh"),
        ("OPEX", "Electricity + Maintenance + Cloud + Software"),
        ("TCO", "CAPEX + OPEX"),
        ("Savings", "(Alternative TCO - Reuse TCO) / Alternative TCO * 100")
    ]
)

save("E68", "formulas", "Economic Formulas", formulas)

references = records(
    ["Source", "Reference", "Status"],
    [
        ("Original budget", "NeuroAI_BOM_TCO.xlsx",
         "Historical planning estimates"),
        ("Original report", "NeuroAI_Final_Capstone_Report.pdf",
         "Historical budget"),
        ("AMD specifications", "https://www.amd.com/",
         "Manufacturer reference; procurement verification pending"),
        ("NVIDIA specifications", "https://www.nvidia.com/",
         "Manufacturer reference; procurement verification pending"),
        ("Electricity", "https://www.eia.gov/electricity/monthly/",
         "Historical planning rate retained; current tariff unverified")
    ]
)

save("E68", "references", "References", references)

limitations = [
    "All acquisition costs are planning estimates, not supplier quotations.",
    "Power consumption is assumed, not measured.",
    "Alternative workstations have not been benchmarked.",
    "Taxes, labor, inflation and residual value are excluded.",
    "Additional software and network fees are assumed zero.",
    "Cloud budget covers optional EEG processing, not local Qwen API usage.",
    "No unrestricted multiuser or clinical deployment is approved.",
    "Hardware compatibility, current pricing and warranty require verification."
]

decision = {
    "Recommendation": "A - Reuse",
    "ThreeYearTCO_USD": reuse,
    "Savings_vs_Dedicated_pct": comparison[1]["ReuseSavings_pct"],
    "Savings_vs_Research_pct": comparison[2]["ReuseSavings_pct"],
    "Scope": "Supervised academic EEG and RAG prototype",
    "Status": "Conditional recommendation",
    "Limitations": limitations
}

(RUN / "E68" / "final_decision.json").write_text(
    json.dumps(decision, indent=2), encoding="utf-8"
)

# =====================================================
# PRESERVE PREVIOUS EXPERIMENTAL EVIDENCE
# =====================================================

patterns = [
    "rag_evidence/concurrency_*/concurrency_summary.csv",
    "rag_evidence/Evidence_57_58_*/Evidence_58_Cold_Warm_Benchmark/benchmark_summary.csv",
    "rag_evidence/Evidence_57_58_*/Evidence_57_Hardware_Sizing/cpu_gpu_speedup.csv",
    "rag_evidence/E61_64_*/Evidence_64_Scaling_and_Expansion/ram_scaling_scenarios.csv",
    "rag_evidence/E61_64_*/Evidence_63_Data_Storage_Network/archive_inventory.csv"
]

source_folder = RUN / "Sources"
source_folder.mkdir()

for pattern in patterns:
    candidates = list(ROOT.glob(pattern))

    if not candidates:
        issues.append("Missing: " + pattern)
        continue

    try:
        path = max(
            candidates,
            key=lambda p: p.stat().st_mtime
        )

        target = source_folder / (
            str(len(sources)+1) + "_" + path.name
        )

        shutil.copy2(path, target)

        sources.append({
            "Original": str(path),
            "Copy": target.name,
            "SHA256": digest(path),
            "Verified": digest(path) == digest(target)
        })

    except Exception as e:
        issues.append(str(e))

(RUN / "source_inventory.json").write_text(
    json.dumps(sources, indent=2), encoding="utf-8"
)

(RUN / "execution_issues.json").write_text(
    json.dumps(issues, indent=2), encoding="utf-8"
)

# =====================================================
# PROFESSIONAL HTML REPORT
# =====================================================

def table(rows):
    fields = list(rows[0])

    result = "<table><tr>"

    result += "".join(
        "<th>" + html.escape(k) + "</th>"
        for k in fields
    )

    result += "</tr>"

    for row in rows:
        result += "<tr>" + "".join(
            "<td>" + html.escape(str(row[k])) + "</td>"
            for k in fields
        ) + "</tr>"

    return result + "</table>"

body = "".join(
    "<section><h2>" + html.escape(title)
    + "</h2>" + table(data) + "</section>"
    for title, data in tables
)

limits = "".join(
    "<li>" + html.escape(x) + "</li>"
    for x in limitations
)

report = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>NeuroAI Infrastructure Economics</title>
<style>
body{background:#f3f6f9;color:#24364b;
font-family:Arial;max-width:1400px;margin:30px auto;padding:20px}
header{background:#17365d;color:white;padding:30px;border-radius:10px}
section{background:white;padding:22px;margin:24px 0;
border-radius:8px;overflow-x:auto}
h2{color:#17365d}
table{border-collapse:collapse;width:100%;font-size:13px}
th{background:#17365d;color:white;padding:11px;text-align:left}
td{padding:10px;border-bottom:1px solid #dce3ea}
tr:nth-child(even){background:#edf2f7}
li{margin:10px 0}
</style>
</head>
<body>
<header>
<h1>NeuroAI - Infrastructure Economics</h1>
<p>ITAI 3374 | Final Capstone</p>
<p>Maria Jose Viveros Riquelme</p>
<p>Evidence 65-68</p>
</header>
<section>
<h2>Recommended configuration: Reuse</h2>
<h1>$611.48 - Three-year estimated TCO</h1>
<p>Conditional supervised academic use.</p>
<p>Historical planning estimates, not current quotations.</p>
</section>
""" + body + """
<section><h2>Limitations</h2><ul>
""" + limits + """
</ul></section>
<p>Source: Author's own elaboration.</p>
</body></html>
"""

report_path = RUN / "NeuroAI_Infrastructure_Economics.html"

report_path.write_text(report, encoding="utf-8")

# =====================================================
# SAVE CODE, MANIFEST AND BACKUP
# =====================================================

shutil.copy2(Path(__file__), RUN / Path(__file__).name)

manifest = [
    {
        "File": str(p.relative_to(RUN)),
        "Bytes": p.stat().st_size,
        "SHA256": digest(p)
    }
    for p in RUN.rglob("*")
    if p.is_file()
]

with (RUN / "evidence_inventory.csv").open(
    "w", newline="", encoding="utf-8-sig"
) as f:
    writer = csv.DictWriter(
        f, fieldnames=["File", "Bytes", "SHA256"]
    )
    writer.writeheader()
    writer.writerows(manifest)

backup = shutil.make_archive(
    str(RUN), "zip", root_dir=RUN
)

# =====================================================
# COMPACT TERMINAL OUTPUT
# =====================================================

print("\n===== THREE-YEAR TCO (USD) =====\n")

print(f'{"Configuration":<15} {"CAPEX":>10} {"OPEX":>10} {"TCO":>12}')
print("-" * 52)

for r in base:
    print(
        f'{r["Configuration"]:<15} '
        f'{r["CAPEX_USD"]:>10.2f} '
        f'{r["OPEX_USD"]:>10.2f} '
        f'{r["TCO_USD"]:>12.2f}'
    )

print("\n===== HOURS SENSITIVITY (USD) =====\n")

print(f'{"Hours/day":<12} {"Reuse":>12} {"Dedicated":>12} {"Research":>12}')
print("-" * 54)

for hours in [4, 8, 24]:
    values = [
        r["TCO_USD"] for r in sensitivity
        if r["Hours_day"] == hours
    ]

    print(
        f'{hours:<12} '
        + " ".join(f'{v:>12.2f}' for v in values)
    )

print("\n===== HISTORICAL RECONCILIATION =====")

for r in reconciliation:
    print(r["Configuration"], r["Status"])

print("\n===== FINAL DECISION =====")

print("Recommended: A - Reuse")
print(f"Three-year TCO: ${reuse:,.2f}")
print("Savings vs Dedicated:", comparison[1]["ReuseSavings_pct"], "%")
print("Savings vs Research:", comparison[2]["ReuseSavings_pct"], "%")
print("Evidence sections: 4")
print("Economic tables:", len(tables))
print("Verified source copies:", sum(s["Verified"] for s in sources), "/", len(sources))
print("Evidence collection issues:", len(issues))
print("New model inferences: 0")
print("Evidence files:", len(manifest) + 1)
print("Price status: PLANNING ESTIMATES")
print("Power status: NOT MEASURED")

print("\nEVIDENCE SAVED:")
print(RUN)

print("\nZIP BACKUP:")
print(backup)
print("ZIP verified:", Path(backup).is_file())
print("HTML verified:", report_path.is_file())

webbrowser.open(report_path.resolve().as_uri())


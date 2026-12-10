import json
import csv
import hashlib
from pathlib import Path
from datetime import datetime

ROOT = Path.cwd()

RUN = ROOT / "rag_evidence" / datetime.now().strftime(
    "metrics_verification_%Y%m%d_%H%M%S"
)

RUN.mkdir(parents=True)

FILES = [
    ("Acceptance Criteria", "acceptance_results.csv"),
    ("Concurrency Summary", "concurrency_summary.csv"),
    ("Request Measurements", "request_measurements.csv"),
    ("Resource Monitoring", "resource_samples.csv"),
    ("RAG Failure Cases", "rag_failure_results.csv"),
    ("Addendum Worksheet", "Evaluation_Worksheet_15.csv"),
    ("Expected Cases", "expected_cases.csv"),
    ("Held-out Cases", "heldout_cases.csv"),
    ("Addendum Raw Results", "results.csv")
]

manifest = []
verification = []

for title, filename in FILES:

    candidates = [
        p for p in ROOT.rglob(filename)
        if "Final_RAG_Evidence_" not in str(p)
    ]

    if filename == "results.csv":
        candidates = [
            p for p in candidates
            if "Module08_Evaluation" in str(p)
            and "evaluation_runs" in str(p)
        ]

    if not candidates:

        verification.append({
            "Metric": title,
            "File": filename,
            "Rows": 0,
            "Columns": 0,
            "Status": "FAIL"
        })

        continue

    path = max(
        candidates,
        key=lambda p: p.stat().st_mtime
    )

    try:

        with path.open(
            encoding="utf-8-sig", newline=""
        ) as f:

            reader = csv.DictReader(f)
            columns = reader.fieldnames or []
            rows = list(reader)

        digest = hashlib.sha256(
            path.read_bytes()
        ).hexdigest()

        manifest.append({
            "name": title,
            "path": str(path),
            "sha256": digest,
            "rows": len(rows),
            "columns": len(columns)
        })

        verification.append({
            "Metric": title,
            "File": filename,
            "Rows": len(rows),
            "Columns": len(columns),
            "Status": "PASS" if rows and columns else "REVIEW"
        })

    except Exception as error:

        verification.append({
            "Metric": title,
            "File": filename,
            "Rows": 0,
            "Columns": 0,
            "Status": "FAIL",
            "Error": str(error)
        })

(ROOT / "neuroai_metrics_inventory.json").write_text(
    json.dumps(manifest, indent=2),
    encoding="utf-8"
)

(RUN / "metrics_inventory.json").write_text(
    json.dumps(manifest, indent=2),
    encoding="utf-8"
)

(RUN / "metrics_verification.json").write_text(
    json.dumps(verification, indent=2),
    encoding="utf-8"
)

with (RUN / "metrics_verification.csv").open(
    "w", newline="", encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Metric", "File", "Rows",
            "Columns", "Status", "Error"
        ]
    )

    writer.writeheader()
    writer.writerows(verification)

print("\n===== EXPERIMENTAL METRICS VERIFICATION =====")

print(
    f'{"METRIC":<28}'
    f'{"ROWS":>8}'
    f'{"COLUMNS":>10}'
    f'{"STATUS":>12}'
)

print("-" * 58)

for r in verification:

    print(
        f'{r["Metric"]:<28}'
        f'{r["Rows"]:>8}'
        f'{r["Columns"]:>10}'
        f'{r["Status"]:>12}'
    )

print("-" * 58)

print("TOTAL:", len(verification))

print("PASS:", sum(
    r["Status"] == "PASS"
    for r in verification
))

print("EVIDENCE:", RUN.resolve())


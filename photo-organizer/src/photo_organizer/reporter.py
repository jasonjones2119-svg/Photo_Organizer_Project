"""Write CSV and JSON reports for scan results."""
from pathlib import Path
import csv
import json


class Reporter:
    def __init__(self, reports_dir: Path):
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def write(self, results, dry_run=True):
        # Normalize fields and write CSV + JSON
        rows = []
        for r in results:
            rows.append(
                {
                    "original_path": r.get("original_path"),
                    "planned_output_path": r.get("planned_output_path"),
                    "file_type": r.get("file_type"),
                    "category": r.get("category"),
                    "confidence": r.get("confidence"),
                    "reason": r.get("reason"),
                    "action": "would_copy" if dry_run else r.get("action", "copied"),
                    "dry_run": dry_run,
                    "matched_primary_file": r.get("matched_primary_file"),
                }
            )

        csv_path = self.reports_dir / "scan_report.csv"
        json_path = self.reports_dir / "scan_report.json"

        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else [])
            if rows:
                writer.writeheader()
                for row in rows:
                    writer.writerow(row)

        with json_path.open("w", encoding="utf-8") as f:
            json.dump(rows, f, indent=2)

        return csv_path, json_path

import csv
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from databridge.normalizers import normalize_phone, normalize_status
from databridge.reporter import build_markdown_report
from databridge.schema import Field, Schema
from databridge.validator import validate_rows


class DataBridgeTest(unittest.TestCase):
    def test_validates_required_fields_and_duplicates(self):
        schema = Schema(
            fields=[
                Field("external_id", required=True, unique=True),
                Field("email", required=True),
                Field("status", required=True),
            ]
        )
        rows = [
            {"external_id": "C001", "email": "ana@example.com", "status": "active"},
            {"external_id": "C001", "email": "", "status": "inactive"},
        ]

        result = validate_rows(rows, schema)

        self.assertEqual(result.total_rows, 2)
        self.assertEqual(result.valid_rows, 1)
        self.assertEqual(len(result.issues), 2)
        self.assertIn("duplicate value", result.issues[0].message)
        self.assertIn("required value is missing", result.issues[1].message)

    def test_normalizes_phone_and_status_values(self):
        self.assertEqual(normalize_phone("(21) 99186-5330"), "+5521991865330")
        self.assertEqual(normalize_status(" Em atendimento "), "in_progress")

    def test_generates_markdown_report_with_quality_score(self):
        schema = Schema(fields=[Field("external_id", required=True)])
        result = validate_rows([{"external_id": ""}, {"external_id": "C002"}], schema)

        report = build_markdown_report("customers.csv", result)

        self.assertIn("# Data Quality Report", report)
        self.assertIn("Source file: `customers.csv`", report)
        self.assertIn("Quality score: 50.00%", report)
        self.assertIn("required value is missing", report)

    def test_reads_csv_for_cli_like_flow(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "customers.csv"
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=["external_id", "email"])
                writer.writeheader()
                writer.writerow({"external_id": "C001", "email": "ana@example.com"})

            with path.open(encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))

        schema = Schema(fields=[Field("external_id", required=True), Field("email", required=True)])
        result = validate_rows(rows, schema)
        self.assertEqual(result.valid_rows, 1)


if __name__ == "__main__":
    unittest.main()

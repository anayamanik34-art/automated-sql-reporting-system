import csv
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import psycopg

ROOT = Path(__file__).resolve().parents[1]


class ReportIntegrationTests(unittest.TestCase):
    def setUp(self):
        dsn = os.environ["DATABASE_URL"]
        with psycopg.connect(dsn) as connection:
            connection.execute("DROP SCHEMA IF EXISTS reporting CASCADE")
            connection.execute((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
            connection.execute((ROOT / "sql" / "seed.sql").read_text(encoding="utf-8"))

    def run_report(self, output_dir):
        with patch.object(sys, "argv", ["run_report.py", "--output-dir", str(output_dir)]):
            from src import run_report

            return run_report.main()

    def test_monthly_totals_are_written_to_csv_and_markdown(self):
        with tempfile.TemporaryDirectory() as temp:
            output_dir = Path(temp)
            self.assertEqual(self.run_report(output_dir), 0)

            with (output_dir / "monthly_sales.csv").open(encoding="utf-8", newline="") as file:
                rows = list(csv.DictReader(file))

            january = next(row for row in rows if row["month"] == "2025-01-01")
            self.assertEqual(january["orders"], "2")
            self.assertEqual(january["units_sold"], "4")
            self.assertEqual(january["gross_revenue"], "127.80")
            self.assertEqual(january["average_order_value"], "63.90")
            self.assertIn("| 2025-01-01 | 2 | 4 | 127.80 | 63.90 |", (output_dir / "monthly_summary.md").read_text(encoding="utf-8"))

    def test_empty_result_still_writes_valid_outputs(self):
        with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
            connection.execute("DELETE FROM reporting.order_items")
            connection.execute("DELETE FROM reporting.orders")

        with tempfile.TemporaryDirectory() as temp:
            output_dir = Path(temp)
            self.assertEqual(self.run_report(output_dir), 0)
            with (output_dir / "monthly_sales.csv").open(encoding="utf-8", newline="") as file:
                self.assertEqual(list(csv.reader(file)), [[
                    "month", "orders", "units_sold", "gross_revenue", "average_order_value"
                ]])
            self.assertIn("No completed sales", (output_dir / "monthly_summary.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

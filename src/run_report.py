from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path
import sys

import psycopg


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export the monthly PostgreSQL sales report.")
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    return parser.parse_args()


def main() -> int:
    dsn = os.environ.get("DATABASE_URL")
    if not dsn:
        print("Set DATABASE_URL to a PostgreSQL connection string.", file=sys.stderr)
        return 2

    root = Path(__file__).resolve().parents[1]
    query = (root / "sql" / "monthly_sales_report.sql").read_text(encoding="utf-8")
    output_dir = parse_args().output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    with psycopg.connect(dsn) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)
            columns = [item.name for item in cursor.description]
            rows = cursor.fetchall()

    csv_path = output_dir / "monthly_sales.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(columns)
        writer.writerows(rows)

    markdown_path = output_dir / "monthly_summary.md"
    with markdown_path.open("w", encoding="utf-8") as output:
        output.write("# Monthly sales summary\\n\\n")
        output.write("| Month | Orders | Units | Revenue | Average order value |\\n")
        output.write("|---|---:|---:|---:|---:|\\n")
        for row in rows:
            output.write(
                f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} |\\n"
            )
        if not rows:
            output.write("\\nNo completed sales were found for the selected period.\\n")

    print(f"Wrote {csv_path} and {markdown_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
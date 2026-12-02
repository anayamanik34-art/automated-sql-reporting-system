# Automated SQL Reporting System

[![Quality checks](https://github.com/anayamanik34-art/automated-sql-reporting-system/actions/workflows/quality.yml/badge.svg)](https://github.com/anayamanik34-art/automated-sql-reporting-system/actions/workflows/quality.yml)

A reproducible PostgreSQL-to-CSV reporting pipeline. SQL calculates monthly sales KPIs; Python runs the query and writes both a CSV and a Markdown summary. The included data is fictional.

## Start here

See [the architecture notes](docs/architecture.md) for the data flow and reporting boundary. The CI workflow provisions a disposable PostgreSQL database, loads the sample schema and seed data, and checks report output including an empty-result case.

## Requirements

- Python 3.11+
- PostgreSQL 14+
- Dependencies in `requirements.txt`

## Run locally

Create an empty database, then load the sample schema and seed rows:

```bash
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f sql/schema.sql -f sql/seed.sql
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python src/run_report.py --output-dir outputs
```

Set `DATABASE_URL` to a connection string for that database before running these commands. The script does not print or save the connection string. It creates `monthly_sales.csv` and `monthly_summary.md` under `outputs/`.

## Schedule it

The optional `.github/workflows/monthly-report.yml` runs monthly or manually. To enable report generation, add a repository secret named `DATABASE_URL` for a reachable PostgreSQL database that has this project's schema. Reports are uploaded as a GitHub Actions artifact. The scheduled workflow is separate from quality checks and skips report generation if the secret is not configured.

## Report fields

- `month`: month start date
- `orders`: completed orders in the month
- `units_sold`: completed units
- `gross_revenue`: revenue after line-item discounts
- `average_order_value`: monthly revenue divided by completed orders

## Business value

Repeatable monthly metrics reduce manual report assembly and give teams a consistent view of orders, units, revenue, and average order value. The sample data is synthetic and the output is only as complete as its source database.

## Stack

PostgreSQL · Python · psycopg · SQL · CSV and Markdown · GitHub Actions

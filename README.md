# Automated SQL Reporting System

A small PostgreSQL-to-CSV reporting pipeline. SQL produces monthly sales KPIs; Python runs the query, writes a CSV and a Markdown summary, and GitHub Actions can schedule the report.

The included database and rows are fictional demo data. The workflow needs a PostgreSQL database URL stored as a repository secret; no credentials belong in this repository.

## Requirements

- PostgreSQL 14+
- Python 3.11+
- A database populated from \`sql/schema.sql\` and \`sql/seed.sql\`

## Run locally

\`\`\`sh
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
\`\`\`

Set \`DATABASE_URL\` in your shell to a PostgreSQL connection string, then run:

\`\`\`sh
python src/run_report.py --output-dir outputs
\`\`\`

The script writes \`monthly_sales.csv\` and \`monthly_summary.md\`. It does not print or save the connection string.

## Schedule it

The workflow in \`.github/workflows/monthly-report.yml\` runs monthly and can also be started manually. In repository Settings → Secrets and variables → Actions, add a repository secret named \`DATABASE_URL\` pointing to a reachable PostgreSQL database with this project's schema and data. The workflow uploads its reports as an Actions artifact.

For a local machine, schedule the command with Windows Task Scheduler or cron. Example cron schedule (08:00 on the first day of each month):

\`\`\`cron
0 8 1 * *
\`\`\`

## Report fields

- \`month\` — month start date
- \`orders\` — completed orders in the month
- \`units_sold\` — completed units
- \`gross_revenue\` — revenue after item discounts
- \`average_order_value\` — monthly revenue divided by completed orders

## Project structure

- \`sql/schema.sql\` — demo sales tables
- \`sql/seed.sql\` — fictional rows
- \`sql/monthly_sales_report.sql\` — reporting query
- \`src/run_report.py\` — query runner and CSV/Markdown writer
- \`.github/workflows/monthly-report.yml\` — scheduled/manual automation

The scheduled workflow requires a reachable database and the secret above. It is intentionally not configured with real credentials or a hosted database.

## Screenshots and sample output

This is an automated report pipeline rather than a graphical application. Running the command produces monthly_sales.csv and monthly_summary.md; the workflow stores generated reports as a GitHub Actions artifact.

## Business value

Repeatable monthly metrics and scheduled delivery reduce manual report assembly and give teams a consistent starting point for reviewing orders, units, revenue, and average order value.

## Tech stack

PostgreSQL 14+ · Python 3.11+ · SQL · CSV/Markdown outputs · GitHub Actions.

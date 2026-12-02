# Automated SQL Reporting Architecture

## Data flow

```mermaid
flowchart LR
    A[PostgreSQL reporting schema] --> B[Monthly KPI SQL]
    B --> C[Python runner via psycopg]
    C --> D[CSV export]
    C --> E[Markdown summary]
    subgraph Quality workflow
      F[Disposable PostgreSQL service] --> G[Load schema and fixture rows]
      G --> H[Run report integration tests]
      H --> I[Check populated and empty outputs]
    end
```

## Boundaries

- PostgreSQL owns relational storage and aggregation; Python handles connection setup and file output.
- The runner reads the SQL query from the repository and obtains connection details only from `DATABASE_URL`.
- The scheduled workflow needs a configured database secret. It is a delivery workflow, not the quality gate.
- The quality workflow uses an ephemeral database and synthetic fixtures so contributors can verify output without a personal hosted database.

## Output contract

The report includes month, completed orders, units sold, gross revenue after line-item discounts, and average order value. Months without completed sales are absent from the grouped query; a completely empty result still produces a header-only CSV and an explanatory Markdown note.

## Limits and next steps

The project currently reads a single database connection and writes local files for the workflow to upload. A production service would need retry policy, connection timeout, structured operational logs, retention rules, and a defined policy for partial query failures.

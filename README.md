# E-Commerce Data Warehouse

A portfolio project demonstrating an end-to-end analytics engineering and data engineering workflow for e-commerce data.

## Architecture

```text
Source CSV/API
    |
    v
Python ingestion  --->  data/raw/*.csv
    |
    v
Parquet landing   --->  data/processed/*.parquet
    |
    v
DuckDB warehouse
    |
    v
dbt staging and dimensional models
    |
    v
Analytics dashboard
```

The project is designed to run locally first. Later milestones will add orchestration, data quality checks, containerization, and continuous integration.

## Project milestones

1. Repository scaffold and CSV-to-Parquet ingestion
2. Raw data contracts and incremental ingestion
3. DuckDB warehouse initialization
4. dbt staging models
5. Star schema: customers, products, orders, and order items
6. Data quality checks and documentation
7. Orchestration with Airflow or Prefect
8. Dashboard and GitHub Actions CI

## Local setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
pytest
```

## Current usage

```powershell
python -c "from ecommerce_dw.ingestion.orders import ingest_orders; ingest_orders('data/raw/orders.csv', 'data/processed/orders.parquet')"
```


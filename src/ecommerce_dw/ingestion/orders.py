"""Ingestion utilities for order data."""

from pathlib import Path

import duckdb


def ingest_orders(input_path: str | Path, output_path: str | Path) -> Path:
    """Convert an orders CSV file into a typed Parquet landing file.

    DuckDB performs schema inference at the boundary and writes a columnar,
    analytics-friendly file for downstream warehouse loading.
    """
    source = Path(input_path)
    destination = Path(output_path)

    if not source.is_file():
        raise FileNotFoundError(f"Orders source file does not exist: {source}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    source_sql = source.resolve().as_posix().replace("'", "''")
    destination_sql = destination.resolve().as_posix().replace("'", "''")

    query = f"""
        COPY (
            SELECT
                CAST(order_id AS BIGINT) AS order_id,
                CAST(customer_id AS BIGINT) AS customer_id,
                CAST(order_date AS DATE) AS order_date,
                CAST(status AS VARCHAR) AS status,
                CAST(total_amount AS DECIMAL(12, 2)) AS total_amount
            FROM read_csv_auto('{source_sql}', header = true)
        ) TO '{destination_sql}' (FORMAT PARQUET, COMPRESSION ZSTD)
    """

    with duckdb.connect() as connection:
        connection.execute(query)

    return destination


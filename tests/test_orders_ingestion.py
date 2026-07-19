from datetime import date
from decimal import Decimal

import duckdb
import pytest

from ecommerce_dw.ingestion.orders import ingest_orders


def test_ingest_orders_writes_typed_parquet(tmp_path):
    source = tmp_path / "orders.csv"
    destination = tmp_path / "processed" / "orders.parquet"
    source.write_text(
        "order_id,customer_id,order_date,status,total_amount\n"
        "1001,501,2026-01-02,completed,89.99\n",
        encoding="utf-8",
    )

    result = ingest_orders(source, destination)

    assert result == destination
    assert destination.exists()
    with duckdb.connect() as connection:
        row = connection.execute(f"SELECT * FROM read_parquet('{destination}')").fetchone()

    assert row == (1001, 501, date(2026, 1, 2), "completed", Decimal("89.99"))


def test_ingest_orders_fails_for_missing_source(tmp_path):
    with pytest.raises(FileNotFoundError, match="does not exist"):
        ingest_orders(tmp_path / "missing.csv", tmp_path / "orders.parquet")

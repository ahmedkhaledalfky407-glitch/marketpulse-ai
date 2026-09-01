"""Regenerate the missing Instacart prior/all prepared tables from public raw data."""
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq


ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "datasets" / "raw" / "instacart"
OUT = ROOT / "domains" / "instacart" / "03_data_preparation" / "data"
PRIOR_RAW = RAW / "order_products__prior.csv"
TRAIN_PREP = OUT / "prepared_order_products_train.parquet"
PRIOR_OUT = OUT / "prepared_order_products_prior.parquet"
ALL_OUT = OUT / "prepared_order_products_all.parquet"


DTYPES = {"order_id": "int32", "product_id": "int32", "add_to_cart_order": "int16", "reordered": "int8"}


def write_prior() -> int:
    writer = None
    rows = 0
    try:
        for chunk in pd.read_csv(PRIOR_RAW, dtype=DTYPES, chunksize=2_000_000):
            table = pa.Table.from_pandas(chunk, preserve_index=False)
            if writer is None:
                writer = pq.ParquetWriter(PRIOR_OUT, table.schema, compression="snappy")
            writer.write_table(table)
            rows += len(chunk)
    finally:
        if writer is not None:
            writer.close()
    return rows


def write_all() -> int:
    writer = None
    rows = 0
    try:
        for chunk in pd.read_csv(PRIOR_RAW, dtype=DTYPES, chunksize=2_000_000):
            chunk["source"] = "prior"
            table = pa.Table.from_pandas(chunk, preserve_index=False)
            if writer is None:
                writer = pq.ParquetWriter(ALL_OUT, table.schema, compression="snappy")
            writer.write_table(table)
            rows += len(chunk)
        train = pd.read_parquet(TRAIN_PREP)
        train["source"] = "train"
        writer.write_table(pa.Table.from_pandas(train, preserve_index=False))
        rows += len(train)
    finally:
        if writer is not None:
            writer.close()
    return rows


if __name__ == "__main__":
    if not PRIOR_RAW.exists():
        raise FileNotFoundError(PRIOR_RAW)
    n_prior = write_prior()
    n_all = write_all()
    prior = pd.read_parquet(PRIOR_OUT, columns=["order_id", "product_id"])
    all_rows = pd.read_parquet(ALL_OUT, columns=["order_id", "product_id", "source"])
    assert len(prior) == n_prior and n_prior == 32_434_489, (len(prior), n_prior)
    assert n_all == 33_819_106 and len(all_rows) == n_all, (len(all_rows), n_all)
    assert not prior.duplicated().any()
    assert all_rows["source"].value_counts().to_dict() == {"prior": n_prior, "train": 1_384_617}
    print(f"PASS prior={n_prior:,} all={n_all:,} duplicates=0")

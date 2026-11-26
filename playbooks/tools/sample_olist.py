#!/usr/bin/env python3
"""Export Olist raw tables from olist.duckdb to CSV, optionally sampled.

Run it from the skill after the project context is mounted:

    python tools/sample_olist.py --rows 1000
    python tools/sample_olist.py --table olist_orders_dataset --rows 200
    python tools/sample_olist.py --table olist_orders_dataset --full
    python tools/sample_olist.py --out-dir ./exports --rows 500

The database defaults to context/olist.duckdb, the output defaults to the
current directory. Files are named <table>.csv or <table>.sample.csv.
Needs duckdb: pass packages: ["duckdb"] to execute_sandboxed_code.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db", default="context/olist.duckdb", help="path to olist.duckdb")
    parser.add_argument("--table", action="append", help="table to export (repeatable, default: all)")
    parser.add_argument("--rows", type=int, default=1000, help="rows per table when sampling (default: 1000)")
    parser.add_argument("--full", action="store_true", help="export the whole table instead of a sample")
    parser.add_argument("--out-dir", default=".", help="directory for the CSV files (default: current directory)")
    return parser.parse_args()


def connect(db_path: str):
    try:
        import duckdb
    except ImportError as error:  # pragma: no cover - depends on the sandbox image
        raise SystemExit(
            "duckdb is not installed; run `pip install duckdb` or pass packages: [\"duckdb\"] "
            "to execute_sandboxed_code"
        ) from error
    path = Path(db_path)
    if not path.is_file():
        raise SystemExit(f"database not found: {path}")
    return duckdb.connect(str(path), read_only=True)


def export_table(con, table: str, rows: int | None, out_dir: Path) -> Path:
    suffix = "" if rows is None else ".sample"
    target = out_dir / f"{table}{suffix}.csv"
    query = f'SELECT * FROM "{table}"'
    if rows is not None:
        query += f" USING SAMPLE {rows} ROWS"
    escaped = str(target).replace("'", "''")
    con.execute(f"COPY ({query}) TO '{escaped}' (HEADER)")
    return target


def main() -> int:
    args = parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = None if args.full else max(args.rows, 1)

    con = connect(args.db)
    try:
        available = [row[0] for row in con.execute("SHOW TABLES").fetchall()]
        unknown = [table for table in (args.table or []) if table not in available]
        if unknown:
            raise SystemExit(f"unknown table(s): {', '.join(unknown)}\navailable: {', '.join(available)}")

        written = []
        for table in args.table or available:
            written.append(export_table(con, table, rows, out_dir))
    finally:
        con.close()

    mode = "full" if rows is None else f"sample {rows} rows"
    print(f"exported {len(written)} table(s) [{mode}] to {out_dir.resolve()}")
    for path in written:
        print(f"  {path.name} ({path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

from pathlib import Path
import sqlite3
import pandas as pd
from generate_synthetic_books import generate_datasets

REPO_ROOT = Path(__file__).resolve().parents[1]
SQL_DIR = REPO_ROOT / "sql"
OUT_DIR = REPO_ROOT / "data" / "synthetic"


def run_reconciliation() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    book_a, book_b, pending_loans = generate_datasets()
    loans_unified = pd.concat([book_a, book_b], ignore_index=True)

    ddl_sql = (SQL_DIR / "01_create_tables.sql").read_text(encoding="utf-8")
    kpi_sql = (SQL_DIR / "02_reconcile_and_kpis.sql").read_text(encoding="utf-8")

    conn = sqlite3.connect(":memory:")
    try:
        conn.executescript(ddl_sql)
        loans_unified.to_sql("loans_unified", conn, if_exists="append", index=False)
        pending_loans.to_sql("pending_loans", conn, if_exists="append", index=False)

        queries = [q.strip() for q in kpi_sql.split(";") if q.strip()]
        names = [
            "recon_01_dual_book_kpis.csv",
            "recon_02_pending_aging_rollup.csv",
            "recon_03_reconciliation_exceptions.csv",
        ]

        for idx, query in enumerate(queries[: len(names)]):
            result_df = pd.read_sql_query(query, conn)
            out_path = OUT_DIR / names[idx]
            result_df.to_csv(out_path, index=False)
            print(f"Saved {out_path.name} ({len(result_df)} rows)")
    finally:
        conn.close()


if __name__ == "__main__":
    run_reconciliation()

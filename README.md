# Kenya Dual Loan-Book & DFI Credit Intelligence

A Business Analyst (BA) portfolio repository demonstrating how separating two loan books (`BOOK_A` vs. `BOOK_B`), unifying pending exposures into one queue, and modeling World Bank / IFC risk-sharing structures address credit pricing and MSME financing frictions in Kenya.

## Data Governance & Transparency Notice
* **Public Benchmarks (`data/public/`):** Macro and DFI reference figures are drawn from public disclosures (such as Central Bank of Kenya policy/lending rate releases and IFC Catalytic First Loss Guarantee announcements in Kenya).
* **Synthetic Operational Ledger (`data/synthetic/` and `scripts/generate_synthetic_books.py`):** All borrower, loan tranche, and pending-exposure rows are **synthetic** data generated deterministically for portfolio demonstration. No confidential bank, SACCO, or borrower-level data is included.

## Repository Structure
* `docs/` — Problem statement, BRD, data dictionary/governance rules, and DFI risk-sharing methodology.
* `data/public/` — Public benchmark CSV (`cbk_ifc_kenya_benchmarks.csv`).
* `data/synthetic/` — Synthetic data disclosure and generated CSV outputs.
* `scripts/` — Synthetic data generator (`generate_synthetic_books.py`) and SQLite reconciliation runner (`run_reconciliation.py`).
* `sql/` — Table definitions (`01_create_tables.sql`) and reconciliation/KPI queries (`02_reconcile_and_kpis.sql`).
* `app/` — Streamlit entry point (`streamlit_app.py`) and four multi-page analytical views (`pages/01_*.py` through `pages/04_*.py`).

## Quickstart (GitHub Codespaces / Cloud)
```bash
pip install -r requirements.txt
python scripts/generate_synthetic_books.py
python scripts/run_reconciliation.py
streamlit run app/streamlit_app.py

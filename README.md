# Kenya Dual Loan-Book & DFI Credit Intelligence

A Business Analyst (BA) portfolio project demonstrating how separating two loan books (`BOOK_A` vs. `BOOK_B`), unifying pending exposures into one queue, and modeling World Bank / IFC risk-sharing facilities address credit pricing and MSME financing constraints in Kenya.

## Live Links
* **Interactive Streamlit App:** https://kenya-dual-loanbook-dfi-intelligence-g3kzqccgjwrpydnpzobx7l.streamlit.app/
* **GitHub Repository (`main`):** https://github.com/gikonyon/kenya-dual-loanbook-dfi-intelligence/tree/main

## Data Governance & Transparency Notice
* **Public Benchmarks (`data/public/`):** Macro policy/lending rate indicators and DFI reference metrics come from public disclosures (such as Central Bank of Kenya releases and IFC Catalytic First Loss Guarantee announcements in Kenya).
* **Synthetic Operational Ledger (`data/synthetic/` and `scripts/generate_synthetic_books.py`):** All borrower, loan tranche, and pending-exposure records are **synthetic** data generated deterministically (`seed=42`) for portfolio demonstration. Zero confidential bank, SACCO, or borrower-level data is stored or exposed in this repository.

## Repository Structure
```text
kenya-dual-loanbook-dfi-intelligence/
├── README.md
├── requirements.txt
├── .gitignore
├── .github/
│   └── workflows/
│       └── ci_pipeline.yml
├── docs/
│   ├── 01_problem_statement_and_brd.md
│   ├── 02_data_dictionary_and_governance.md
│   └── 03_dfi_risk_sharing_methodology.md
├── data/
│   ├── public/
│   │   └── cbk_ifc_kenya_benchmarks.csv
│   └── synthetic/
│       └── README_SYNTHETIC_DATA.md
├── scripts/
│   ├── generate_synthetic_books.py
│   └── run_reconciliation.py
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_reconcile_and_kpis.sql
├── tests/
│   └── test_pipeline.py
└── app/
    ├── streamlit_app.py
    ├── data_loader.py
    └── pages/
        ├── 01_Executive_Pricing_Gap.py
        ├── 02_Dual_Book_Reconciliation.py
        ├── 03_Pending_Exposure_Hub.py
        └── 04_DFI_Risk_Sharing_Simulator.py

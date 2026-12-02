# Synthetic Data Governance & Disclosure

## Privacy & Confidentiality Compliance
All CSV files in this directory (`synthetic_book_a.csv`, `synthetic_book_b.csv`, `synthetic_pending_loans.csv`, and generated `recon_*.csv` outputs) contain **100% synthetic data**. No confidential bank, SACCO, credit bureau, or individual borrower records are stored or exposed in this repository.

## Reproducibility & Calibration
* **Generator Script:** `scripts/generate_synthetic_books.py`
* **Deterministic Seed:** `numpy.random.default_rng(42)` ensures anyone cloning the repository or running GitHub Actions reproduces the exact same operational rows.
* **Macro Calibration:** While individual loan rows are synthetic, interest rate spreads, segment NPL distributions (`BOOK_A` vs. `BOOK_B`), and DFI eligibility flags are calibrated against public Central Bank of Kenya (CBK) and International Finance Corporation (IFC) disclosures stored in `data/public/cbk_ifc_kenya_benchmarks.csv`.
* **Lineage Tagging:** Every operational row carries `data_origin = "SYNTHETIC_DEMO"` to maintain strict separation from empirical macro benchmarks during SQL reconciliation and Streamlit visualization.

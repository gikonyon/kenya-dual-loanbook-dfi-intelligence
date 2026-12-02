from pathlib import Path
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = REPO_ROOT / "data" / "synthetic"


def generate_datasets(seed: int = 42) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Generate clearly labeled synthetic dual-book and pending-exposure records
    for GitHub demonstration. No real borrower-level data is used.
    """
    rng = np.random.default_rng(seed)
    sectors = ["Trade & Retail", "Agribusiness", "Manufacturing", "Services & Transport"]

    book_a = pd.DataFrame(
        {
            "loan_id": [f"BA-{i:04d}" for i in range(1, 36)],
            "source_book": "BOOK_A",
            "borrower_segment": "Core / Standard",
            "sector": rng.choice(sectors, size=35),
            "principal_kes": rng.integers(1_500_000, 12_000_000, size=35).astype(float),
            "interest_rate_pct": np.round(rng.uniform(12.2, 15.2, size=35), 2),
            "days_past_due": rng.choice([0, 0, 0, 15, 45, 95], size=35, p=[0.72, 0.10, 0.08, 0.04, 0.03, 0.03]),
            "is_npl": 0,
            "dfi_eligible": rng.choice([0, 1], size=35, p=[0.75, 0.25]),
            "data_origin": "SYNTHETIC_DEMO",
        }
    )
    book_a["is_npl"] = (book_a["days_past_due"] >= 90).astype(int)

    book_b = pd.DataFrame(
        {
            "loan_id": [f"BB-{i:04d}" for i in range(1, 46)],
            "source_book": "BOOK_B",
            "borrower_segment": "MSME / Higher-Friction",
            "sector": rng.choice(sectors, size=45),
            "principal_kes": rng.integers(250_000, 4_500_000, size=45).astype(float),
            "interest_rate_pct": np.round(rng.uniform(15.5, 22.0, size=45), 2),
            "days_past_due": rng.choice([0, 15, 30, 60, 90, 120], size=45, p=[0.48, 0.12, 0.10, 0.08, 0.12, 0.10]),
            "is_npl": 0,
            "dfi_eligible": rng.choice([0, 1], size=45, p=[0.25, 0.75]),
            "data_origin": "SYNTHETIC_DEMO",
        }
    )
    book_b["is_npl"] = (book_b["days_past_due"] >= 90).astype(int)

    pending_loans = pd.DataFrame(
        {
            "pending_id": [f"PND-{i:03d}" for i in range(1, 29)],
            "source_book": rng.choice(["BOOK_A", "BOOK_B"], size=28, p=[0.4, 0.6]),
            "pending_stage": rng.choice(
                ["PENDING_APPROVAL", "PENDING_DISBURSEMENT", "PENDING_RESTRUCTURE"],
                size=28,
            ),
            "amount_kes": rng.integers(200_000, 3_500_000, size=28).astype(float),
            "aging_days": rng.integers(2, 45, size=28),
            "reconciliation_status": rng.choice(
                ["MATCHED", "TIMING_GAP", "STATUS_MISMATCH"],
                size=28,
                p=[0.70, 0.20, 0.10],
            ),
            "data_origin": "SYNTHETIC_DEMO",
        }
    )

    return book_a, book_b, pending_loans


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    book_a, book_b, pending_loans = generate_datasets()
    book_a.to_csv(OUT_DIR / "synthetic_book_a.csv", index=False)
    book_b.to_csv(OUT_DIR / "synthetic_book_b.csv", index=False)
    pending_loans.to_csv(OUT_DIR / "synthetic_pending_loans.csv", index=False)
    print(f"Wrote synthetic files to {OUT_DIR}")


if __name__ == "__main__":
    main()

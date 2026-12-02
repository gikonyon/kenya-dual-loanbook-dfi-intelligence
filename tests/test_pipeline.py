from pathlib import Path
import sys
import pandas as pd
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "app" / "pages"))

from generate_synthetic_books import generate_datasets
from run_reconciliation import run_reconciliation
import importlib.util

# Dynamically import simulator page module (starts with digits)
spec = importlib.util.spec_from_file_location(
    "sim_page", REPO_ROOT / "app" / "pages" / "04_DFI_Risk_Sharing_Simulator.py"
)
sim_page = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sim_page)


def test_synthetic_data_generation():
    book_a, book_b, pending = generate_datasets(seed=42)
    assert len(book_a) == 35
    assert len(book_b) == 45
    assert len(pending) == 28
    assert (book_a["data_origin"] == "SYNTHETIC_DEMO").all()
    assert (book_b["data_origin"] == "SYNTHETIC_DEMO").all()
    assert set(pending["source_book"]).issubset({"BOOK_A", "BOOK_B"})


def test_reconciliation_outputs():
    run_reconciliation()
    out_dir = REPO_ROOT / "data" / "synthetic"
    kpis = pd.read_csv(out_dir / "recon_01_dual_book_kpis.csv")
    aging = pd.read_csv(out_dir / "recon_02_pending_aging_rollup.csv")
    exceptions = pd.read_csv(out_dir / "recon_03_reconciliation_exceptions.csv")

    assert len(kpis) == 2
    assert not aging.empty
    assert (exceptions["reconciliation_status"] != "MATCHED").all()


def test_dfi_simulation_math():
    book_a, book_b, _ = generate_datasets(seed=42)
    loans = pd.concat([book_a, book_b], ignore_index=True)

    sim_df = sim_page.simulate_dfi_impact(
        loans,
        guarantee_coverage_pct=50.0,
        loss_given_default_pct=45.0,
        rate_relief_pass_through_pct=60.0,
    )

    # Residual loss must never exceed baseline expected loss
    assert (sim_df["residual_el_kes"] <= sim_df["baseline_el_kes"]).all()

    # Ineligible loans must see zero rate reduction
    ineligible = sim_df[sim_df["dfi_eligible"] == 0]
    assert (ineligible["rate_reduction_pp"] == 0.0).all()

    # Eligible loans must not drop below the 9.0% floor
    eligible = sim_df[sim_df["dfi_eligible"] == 1]
    assert (eligible["simulated_rate_pct"] >= 9.0).all()

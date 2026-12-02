import importlib.util
from pathlib import Path
import sys
import types
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
APP_DIR = REPO_ROOT / "app"
SCRIPTS_DIR = REPO_ROOT / "scripts"
SIM_PAGE_PATH = APP_DIR / "pages" / "04_DFI_Risk_Sharing_Simulator.py"

for path in (str(APP_DIR), str(SCRIPTS_DIR)):
    if path not in sys.path:
        sys.path.insert(0, path)

# Provide a no-op cache_data decorator when running pytest outside a Streamlit runtime
if "streamlit" not in sys.modules:
    st_stub = types.ModuleType("streamlit")
    st_stub.cache_data = lambda func=None, **kwargs: (func if func is not None else (lambda f: f))
    st_stub.set_page_config = lambda **kwargs: None
    sys.modules["streamlit"] = st_stub

from data_loader import load_synthetic_dual_books
from generate_synthetic_books import generate_datasets
from run_reconciliation import run_reconciliation

spec = importlib.util.spec_from_file_location("sim_page", SIM_PAGE_PATH)
sim_page = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(sim_page)


def test_load_synthetic_dual_books():
    all_loans, pending_loans = load_synthetic_dual_books(seed=42)
    assert len(all_loans) == 80
    assert set(all_loans["source_book"]) == {"BOOK_A", "BOOK_B"}
    assert (all_loans["data_origin"] == "SYNTHETIC_DEMO").all()
    assert len(pending_loans) == 28
    assert (pending_loans["data_origin"] == "SYNTHETIC_DEMO").all()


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
    all_loans, _ = load_synthetic_dual_books(seed=42)

    sim_df = sim_page.simulate_dfi_impact(
        all_loans,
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

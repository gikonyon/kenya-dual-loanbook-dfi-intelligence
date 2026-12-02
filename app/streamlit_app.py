
from pathlib import Path
import sys
import streamlit as st

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from data_loader import load_public_benchmarks, load_synthetic_dual_books

st.set_page_config(
    page_title="Kenya Dual Loan-Book & DFI Intelligence",
    page_icon="📊",
    layout="wide",
)


def main() -> None:
    st.title("Kenya Dual Loan-Book & DFI Credit Intelligence")
    st.info(
        "**Governance & Data Disclosure:** Public benchmarks reflect CBK and IFC/World Bank disclosures. "
        "Loan and pending-exposure records are **synthetic** data generated on GitHub for Business Analysis demonstration."
    )

    benchmarks = load_public_benchmarks()
    all_loans, pending_loans = load_synthetic_dual_books()

    blended_npl_pct = (
        100.0 * all_loans.loc[all_loans["is_npl"] == 1, "principal_kes"].sum() / all_loans["principal_kes"].sum()
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CBK CBR Benchmark", "8.75%", "Oct 2026 MPC")
    c2.metric("Avg Lending Rate", "14.40%", "Sep 2026 CBK avg")
    c3.metric("Synthetic Gross Book", f"KES {all_loans['principal_kes'].sum() / 1e6:,.1f}M", f"Blended NPL: {blended_npl_pct:.1f}%")
    c4.metric("Unified Pending Queue", f"KES {pending_loans['amount_kes'].sum() / 1e6:,.1f}M", f"{len(pending_loans)} items")

    st.markdown(
        "Use the left sidebar to open **Executive Pricing Gap**, **Dual Book Reconciliation**, "
        "**Pending Exposure Hub**, or **DFI Risk Sharing Simulator**."
    )

    with st.expander("Inspect Public Benchmarks & Synthetic Sample"):
        st.dataframe(benchmarks, use_container_width=True)
        st.dataframe(all_loans.head(10), use_container_width=True)


main()

from pathlib import Path
import sys
import plotly.graph_objects as go
import streamlit as st

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from data_loader import load_public_benchmarks, load_synthetic_dual_books

st.set_page_config(page_title="01 Executive Pricing Gap", page_icon="📉", layout="wide")


def main() -> None:
    st.title("01 | Why Affordable Financing Is Constrained & Why Single-Book Views Miss It")
    st.caption("Public CBK and IFC benchmarks paired with a clearly labeled synthetic dual-book demonstration.")

    benchmarks = load_public_benchmarks()
    all_loans, pending_loans = load_synthetic_dual_books()

    rate_labels = ["CBK CBR (Oct 2026)", "Avg Lending Rate (Sep 2026)", "MSME Financing Gap (% GDP)"]
    rate_values = [8.75, 14.40, 21.00]

    fig = go.Figure(
        go.Bar(
            x=rate_labels,
            y=rate_values,
            text=[f"{v:.2f}%" for v in rate_values],
            textposition="outside",
        )
    )
    fig.update_layout(
        title="Key Kenyan Credit Rate & MSME Gap Benchmarks (%)",
        yaxis_title="Percentage (%)",
        yaxis_range=[0, 26],
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("BA Recommendation")
    st.markdown(
        "1. **Split one blended book into Book A and Book B:** Separate lower-friction core loans (`BOOK_A`) from higher-stress/MSME loans (`BOOK_B`) so risk premiums are priced transparently.\n"
        "2. **Unify pending exposures:** Consolidate pending approvals, disbursements, and restructures from both books into one queue to catch liquidity and aging bottlenecks early.\n"
        "3. **Structure DFI risk-sharing on eligible tranches:** Use World Bank / IFC guarantee mechanisms (modeled on Kenya's Catalytic First Loss Guarantee structure) to lower unmitigated loss buffers and support more affordable MSME lending."
    )

    st.caption(
        f"Synthetic portfolio check: {len(all_loans)} loans and {len(pending_loans)} pending records loaded."
    )
    st.dataframe(benchmarks, use_container_width=True)


if __name__ == "__main__":
    main()

from pathlib import Path
import sys
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from data_loader import load_synthetic_dual_books

st.set_page_config(page_title="02 Dual Book Reconciliation", page_icon="⚖️", layout="wide")


def main() -> None:
    st.title("02 | Dual-Book Comparison & Reconciliation Audit (Synthetic Data)")
    all_loans, pending_loans = load_synthetic_dual_books()

    sectors = sorted(all_loans["sector"].unique().tolist())
    selected_sectors = st.multiselect("Filter by Sector", options=sectors, default=sectors)

    filtered = all_loans[all_loans["sector"].isin(selected_sectors)].copy()
    if filtered.empty:
        st.warning("Select at least one sector.")
        return

    summary = (
        filtered.groupby(["source_book", "borrower_segment"], as_index=False)
        .agg(
            loan_count=("loan_id", "count"),
            total_principal_kes=("principal_kes", "sum"),
            avg_rate_pct=("interest_rate_pct", "mean"),
            npl_principal_kes=("principal_kes", lambda s: s[filtered.loc[s.index, "is_npl"] == 1].sum()),
        )
    )
    summary["npl_rate_pct"] = (summary["npl_principal_kes"] / summary["total_principal_kes"] * 100.0).round(2)
    summary["avg_rate_pct"] = summary["avg_rate_pct"].round(2)

    fig = go.Figure(
        go.Bar(
            x=summary["source_book"],
            y=summary["npl_rate_pct"],
            text=[f"{v:.1f}%" for v in summary["npl_rate_pct"]],
            textposition="outside",
        )
    )
    fig.update_layout(
        title="Synthetic NPL Share by Loan Book (% of Principal)",
        yaxis_title="NPL Share (%)",
        yaxis_range=[0, max(35.0, float(summary["npl_rate_pct"].max()) + 8.0)],
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Book Summary Table (Synthetic)")
    st.dataframe(summary, use_container_width=True)

    st.subheader("Reconciliation Exceptions in Pending Queue (Synthetic)")
    exceptions = pending_loans[pending_loans["reconciliation_status"] != "MATCHED"]
    st.dataframe(exceptions, use_container_width=True)

    st.download_button(
        label="Download Reconciliation Exceptions (CSV)",
        data=exceptions.to_csv(index=False).encode("utf-8"),
        file_name="kenya_dual_book_reconciliation_exceptions.csv",
        mime="text/csv",
    )


if __name__ == "__main__":
    main()

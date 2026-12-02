from pathlib import Path
import sys
import pandas as pd
import plotly.express as px
import streamlit as st

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from data_loader import load_synthetic_dual_books

st.set_page_config(page_title="03 Pending Exposure Hub", page_icon="⏳", layout="wide")


def main() -> None:
    st.title("03 | Unified Pending-Exposure Hub (Synthetic Data)")
    _, pending_loans = load_synthetic_dual_books()

    df = pending_loans.copy()
    df["aging_bucket"] = pd.cut(
        df["aging_days"],
        bins=[0, 7, 15, 30, 999],
        labels=["0-7d", "8-15d", "16-30d", "30+d"],
    )

    books = st.multiselect("Source Book", ["BOOK_A", "BOOK_B"], default=["BOOK_A", "BOOK_B"])
    stages = st.multiselect(
        "Pending Stage",
        ["PENDING_APPROVAL", "PENDING_DISBURSEMENT", "PENDING_RESTRUCTURE"],
        default=["PENDING_APPROVAL", "PENDING_DISBURSEMENT", "PENDING_RESTRUCTURE"],
    )

    view = df[df["source_book"].isin(books) & df["pending_stage"].isin(stages)]
    if view.empty:
        st.warning("No pending records match the selected filters.")
        return

    k1, k2, k3 = st.columns(3)
    k1.metric("Pending Exposure Value", f"KES {view['amount_kes'].sum() / 1e6:,.2f}M")
    k2.metric("Pending Items", f"{len(view)}")
    k3.metric("30+ Days Aged Items", f"{(view['aging_days'] > 30).sum()}")

    grouped = view.groupby(["pending_stage", "aging_bucket"], observed=False, as_index=False)["amount_kes"].sum()
    fig = px.bar(
        grouped,
        x="pending_stage",
        y="amount_kes",
        color="aging_bucket",
        barmode="stack",
        title="Unified Pending Exposure by Stage and Aging Bucket (KES)",
        labels={"amount_kes": "Amount (KES)", "pending_stage": "Pending Stage", "aging_bucket": "Aging"},
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(view.sort_values("aging_days", ascending=False), use_container_width=True)


if __name__ == "__main__":
    main()

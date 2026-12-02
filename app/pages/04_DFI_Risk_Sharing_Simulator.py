from pathlib import Path
import sys
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

APP_DIR = Path(__file__).resolve().parents[1]
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from data_loader import load_synthetic_dual_books

st.set_page_config(page_title="04 DFI Risk Sharing Simulator", page_icon="🛡️", layout="wide")


def simulate_dfi_impact(
    df: pd.DataFrame,
    guarantee_coverage_pct: float,
    loss_given_default_pct: float,
    rate_relief_pass_through_pct: float,
) -> pd.DataFrame:
    out = df.copy()
    lgd = loss_given_default_pct / 100.0
    cov = guarantee_coverage_pct / 100.0
    pass_through = rate_relief_pass_through_pct / 100.0

    out["baseline_el_kes"] = out["principal_kes"] * out["is_npl"] * lgd
    out["dfi_covered_loss_kes"] = out["baseline_el_kes"] * out["dfi_eligible"] * cov
    out["residual_el_kes"] = out["baseline_el_kes"] - out["dfi_covered_loss_kes"]

    rate_cut_pp = (out["dfi_eligible"] * cov * lgd * pass_through * 100.0).clip(upper=3.50)
    out["simulated_rate_pct"] = (out["interest_rate_pct"] - rate_cut_pp).clip(lower=9.0)
    out["rate_reduction_pp"] = out["interest_rate_pct"] - out["simulated_rate_pct"]
    return out


def main() -> None:
    st.title("04 | World Bank & DFI Risk-Sharing Simulator (Synthetic Data)")
    st.caption(
        "Models credit-risk transfer and indicative rate relief on DFI-eligible tranches "
        "(anchored to Kenya's IFC Catalytic First Loss Guarantee structure targeting ~11:1 leverage)."
    )

    all_loans, _ = load_synthetic_dual_books()

    cov_pct = st.sidebar.slider("DFI Guarantee Coverage (%)", 0.0, 80.0, 50.0, 5.0)
    lgd_pct = st.sidebar.slider("Loss Given Default — LGD (%)", 20.0, 80.0, 45.0, 5.0)
    pass_pct = st.sidebar.slider("Rate Relief Pass-Through (%)", 0.0, 100.0, 60.0, 5.0)
    pool_usd_m = st.sidebar.number_input("DFI Facility Pool (USD Millions)", 1.0, 150.0, 24.2, 0.2)
    leverage_x = st.sidebar.slider("Target Leverage Multiple (x)", 2.0, 15.0, 11.0, 0.5)

    sim = simulate_dfi_impact(all_loans, cov_pct, lgd_pct, pass_pct)
    base_el = sim["baseline_el_kes"].sum()
    res_el = sim["residual_el_kes"].sum()
    eligible = sim[sim["dfi_eligible"] == 1]

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Baseline Expected Loss", f"KES {base_el / 1e6:,.2f}M")
    m2.metric("Post-DFI Residual Loss", f"KES {res_el / 1e6:,.2f}M")
    m3.metric(
        "Eligible Avg Rate",
        f"{eligible['simulated_rate_pct'].mean():.2f}%",
        f"from {eligible['interest_rate_pct'].mean():.2f}%",
    )
    m4.metric("Mobilized Lending", f"${pool_usd_m * leverage_x:,.1f}M", f"at {leverage_x:.1f}x")

    by_book = sim.groupby("source_book", as_index=False)[["baseline_el_kes", "residual_el_kes"]].sum()
    fig = go.Figure()
    fig.add_trace(go.Bar(name="Baseline Expected Loss", x=by_book["source_book"], y=by_book["baseline_el_kes"]))
    fig.add_trace(go.Bar(name="Post-DFI Residual Loss", x=by_book["source_book"], y=by_book["residual_el_kes"]))
    fig.update_layout(barmode="group", title="Expected Loss Before vs. After DFI Guarantee (KES)", yaxis_title="KES")
    st.plotly_chart(fig, use_container_width=True)

    export_cols = [
        "loan_id",
        "source_book",
        "sector",
        "principal_kes",
        "interest_rate_pct",
        "simulated_rate_pct",
        "rate_reduction_pp",
        "baseline_el_kes",
        "residual_el_kes",
    ]
    st.dataframe(eligible[export_cols].round(2), use_container_width=True)

    st.download_button(
        label="Download DFI Simulation Scenario (CSV)",
        data=eligible[export_cols].round(2).to_csv(index=False).encode("utf-8"),
        file_name="kenya_dfi_risk_sharing_simulation.csv",
        mime="text/csv",
    )


if __name__ == "__main__":
    main()

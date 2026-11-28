"""Business Dashboard page — live session risk portfolio.

Added 2026-11-28 to complete V1 (``pages/`` contained only a .gitkeep).
Summarizes predictions made in this session on the Churn Prediction page
and estimates retention value with the Phase 06 business assumptions.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import streamlit as st

from components.ui import footer, kpi_card, page_header, tier_mix_bar
from config.settings import APP_TITLE, COLORS, RECOVERY

st.set_page_config(page_title=f"Business Dashboard — {APP_TITLE}",
                   layout="wide")

# Load the shared design-token stylesheet (app.py does the same for Home;
# each page must inject it on its own run). Added with the 2026-11-28 UI polish.
_css_path = Path(__file__).resolve().parent.parent / "assets" / "style.css"
if _css_path.exists():
    st.markdown(f"<style>{_css_path.read_text(encoding='utf-8')}</style>",
                unsafe_allow_html=True)
page_header("📊 Business Dashboard",
            "Session risk portfolio and estimated retention opportunity.")

portfolio = st.session_state.get("portfolio", [])
if not portfolio:
    st.info("No predictions yet in this session. Run an assessment on the "
            "**Churn Prediction** page and it will appear here.")
    footer()
    st.stop()

df = pd.DataFrame(portfolio)
df["probability"] = df["probability"].astype(float)
n = len(df)
n_high = int((df["tier"] == "High").sum())
n_med = int((df["tier"] == "Medium").sum())
contacted = n_high + n_med
est_saved = contacted * RECOVERY["recovery_rate"]
net_value = (est_saved * RECOVERY["clv_recovered"]
             - contacted * RECOVERY["cost_per_contact"])

c1, c2, c3, c4 = st.columns(4)
with c1:
    kpi_card("Customers assessed", f"{n}", "This session", COLORS["primary"])
with c2:
    kpi_card("High risk", f"{n_high}", "Immediate outreach", COLORS["danger"])
with c3:
    kpi_card("Medium risk", f"{n_med}", "Re-engagement", COLORS["accent"])
with c4:
    kpi_card("Est. net retention value", f"R$ {net_value:,.0f}",
             "Illustrative", COLORS["success"])

n_low = int((df["tier"] == "Low").sum())
tier_mix_bar(n_low, n_med, n_high)

st.markdown("#### Portfolio")
show = df.copy()
show["probability"] = show["probability"].map(lambda p: f"{p:.1%}")
st.dataframe(show[["probability", "tier"]], use_container_width=True)
st.bar_chart(df["tier"].value_counts())

footer()

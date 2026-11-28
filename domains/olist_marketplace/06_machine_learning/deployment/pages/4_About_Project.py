"""About Project page — methodology and dataset summary.

Added 2026-11-28 to complete V1 (``pages/`` contained only a .gitkeep).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from components.ui import footer, page_header
from config.settings import APP_TITLE

st.set_page_config(page_title=f"About — {APP_TITLE}", layout="wide")

# Load the shared design-token stylesheet (app.py does the same for Home;
# each page must inject it on its own run). Added with the 2026-11-28 UI polish.
_css_path = Path(__file__).resolve().parent.parent / "assets" / "style.css"
if _css_path.exists():
    st.markdown(f"<style>{_css_path.read_text(encoding='utf-8')}</style>",
                unsafe_allow_html=True)
page_header("ℹ️ About Project",
            "Methodology, dataset and how this demo was built.")

st.markdown(
    """
    **Business problem.** Olist marketplace customers rarely return after a
    first purchase. This demo wraps the Phase 06 churn model so CRM and
    marketing teams can prioritize retention outreach where it pays back.

    **Dataset.** Brazilian E-Commerce Public Dataset by Olist (~100k orders,
    2016–2018), aggregated to one row per customer from the unified
    analytical dataset.

    **Label.** A customer is *churned* when their last order is more than
    365 days before the dataset snapshot — a lapsed-buyer definition.
    Recency-derived fields are deliberately **excluded** from the features
    to prevent label leakage.

    **Model.** Gradient Boosting over 12 behavioral, monetary, satisfaction
    and delivery features (standardized in a scikit-learn pipeline),
    selected against a Logistic Regression baseline with stratified
    5-fold cross-validation. The operating threshold (0.45) is
    profit-optimal under the documented retention economics, and individual
    predictions are explained with SHAP (TreeExplainer).

    **Scope.** Local demonstration only — predictions are not connected to
    a live production data source.
    """
)

footer()

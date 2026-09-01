"""Olist Churn Predictor — Home page and application shell.

This is the Streamlit entry point. Streamlit automatically discovers the
``pages/`` directory for multi-page navigation.
"""

import streamlit as st

from components.ui import error_banner, footer, kpi_card, page_header
from config.settings import APP_SUBTITLE, APP_TITLE, COLORS
from utils.load_model import load_artifacts


def _load_css() -> None:
    try:
        with open("assets/style.css", "r", encoding="utf-8") as fh:
            st.markdown(f"<style>{fh.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass


def main() -> None:
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🛒",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _load_css()
    page_header(APP_TITLE, APP_SUBTITLE)

    try:
        artifacts = load_artifacts()
    except FileNotFoundError as exc:
        error_banner(
            "Model artifacts could not be loaded.<br>"
            f"<small>{exc}</small><br>"
            "Place <code>churn_pipeline.joblib</code>, <code>model_card.json</code> and "
            "<code>metrics_report.json</code> in the <code>deployment/artifacts/</code> folder."
        )
        footer()
        return

    card = artifacts["model_card"]
    metrics = artifacts["metrics"]
    threshold = artifacts["threshold"]

    st.markdown(
        "Welcome to the **Olist Churn Predictor** deployment demo. This application "
        "wraps the Phase 06 gradient-boosting churn model behind an enterprise-grade "
        "interface so business teams can assess churn risk, explain individual "
        "predictions, and monitor a live risk portfolio."
    )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kpi_card("Model", card.get("model_name", "—"), f"Version {card.get('version', '—')}")
    with col2:
        kpi_card("Operating Threshold", f"{threshold:.2f}", "Profit-optimal", COLORS["accent"])
    with col3:
        kpi_card(
            "Test ROC-AUC",
            f"{metrics.get('test_metrics', {}).get('roc_auc', 0):.2f}",
            "Discrimination",
            COLORS["secondary"],
        )
    with col4:
        kpi_card(
            "Features",
            f"{len(card.get('features', []))}",
            "Leakage-controlled",
            COLORS["success"],
        )

    st.markdown("### What you can do")
    st.markdown(
        "- **🛒 Churn Prediction** — enter a customer's profile and get a churn risk "
        "score, risk tier, recommended action, and SHAP-based risk drivers.<br>"
        "- **📊 Business Dashboard** — review the live session risk portfolio and "
        "estimated retention opportunities.<br>"
        "- **🧠 Model Insights** — inspect model governance, evaluation metrics and "
        "limitations.<br>"
        "- **ℹ️ About Project** — understand the methodology and dataset.",
        unsafe_allow_html=True,
    )

    st.info(
        "This is a local demonstration. Predictions use a pre-trained model and are "
        "not connected to a live production data source.",
        icon="ℹ️",
    )

    footer()


if __name__ == "__main__":
    main()

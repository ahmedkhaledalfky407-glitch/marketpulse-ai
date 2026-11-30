"""Olist Churn Predictor — Home page and application shell.

This is the Streamlit entry point. Streamlit automatically discovers the
``pages/`` directory for multi-page navigation.
"""

import streamlit as st

from components.ui import (
    error_banner, feature_card, footer, inject_css, kpi_card, page_header,
)
from config.settings import APP_SUBTITLE, APP_TITLE, COLORS
from utils.load_model import load_artifacts


def main() -> None:
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🛒",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_css()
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
    fc1, fc2, fc3, fc4 = st.columns(4)
    with fc1:
        feature_card(
            "🛒", "Churn Prediction",
            "Enter a customer's profile and get a churn risk score, risk tier, "
            "recommended action, and SHAP-based risk drivers.")
    with fc2:
        feature_card(
            "📊", "Business Dashboard",
            "Review the live session risk portfolio and estimated retention "
            "opportunities.")
    with fc3:
        feature_card(
            "🧠", "Model Insights",
            "Inspect model governance, evaluation metrics and limitations.")
    with fc4:
        feature_card(
            "ℹ️", "About Project",
            "Understand the methodology, label definition and dataset.")
    lc1, lc2, lc3, lc4 = st.columns(4)
    with lc1:
        st.page_link("pages/1_Churn_Prediction.py", label="Start an assessment →")
    with lc2:
        st.page_link("pages/2_Business_Dashboard.py", label="Open the dashboard →")
    with lc3:
        st.page_link("pages/3_Model_Insights.py", label="Explore the model →")
    with lc4:
        st.page_link("pages/4_About_Project.py", label="About the project →")

    st.info(
        "This is a local demonstration. Predictions use a pre-trained model and are "
        "not connected to a live production data source.",
        icon="ℹ️",
    )

    footer()


if __name__ == "__main__":
    main()

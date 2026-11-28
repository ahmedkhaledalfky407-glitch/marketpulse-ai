"""Churn Prediction page — single-customer risk assessment.

Added 2026-11-28 to complete V1 (``pages/`` contained only a .gitkeep).
Uses the existing ``utils/predict.py`` orchestration unchanged.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import streamlit as st

from components.ui import error_banner, footer, page_header
from config.settings import (
    APP_TITLE, DEFAULTS, FEATURE_GROUPS, FEATURE_HELP, FEATURE_LABELS,
    RISK_TIERS,
)
from utils.load_model import load_artifacts
from utils.predict import predict_and_explain

st.set_page_config(page_title=f"Churn Prediction — {APP_TITLE}", layout="wide")
page_header("🛒 Churn Prediction",
            "Enter a customer profile to assess churn risk.")

try:
    artifacts = load_artifacts()
except FileNotFoundError as exc:
    error_banner(f"Model artifacts could not be loaded.<br><small>{exc}</small>")
    footer()
    st.stop()

pipeline = artifacts["pipeline"]
threshold = artifacts["threshold"]

inputs = {}
for group, features in FEATURE_GROUPS.items():
    st.markdown(f"#### {group}")
    cols = st.columns(len(features))
    for col, f in zip(cols, features):
        with col:
            default = DEFAULTS[f]
            if f == "late_delivery_rate":
                inputs[f] = st.number_input(FEATURE_LABELS[f], 0.0, 1.0,
                                            float(default), 0.05,
                                            help=FEATURE_HELP[f])
            elif isinstance(default, int):
                inputs[f] = st.number_input(FEATURE_LABELS[f], 0, 100000,
                                            int(default), 1,
                                            help=FEATURE_HELP[f])
            else:
                inputs[f] = st.number_input(FEATURE_LABELS[f], 0.0, 1e7,
                                            float(default), 10.0,
                                            help=FEATURE_HELP[f])

if st.button("Assess churn risk", type="primary"):
    result = predict_and_explain(pipeline, inputs, threshold)
    st.session_state.setdefault("portfolio", []).append(
        {"inputs": inputs, "probability": result["probability"],
         "tier": result["tier"]})
    tier_cfg = RISK_TIERS[result["tier"]]
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Churn probability", f"{result['probability']:.1%}")
        st.progress(min(max(result["probability"], 0.0), 1.0))
    with c2:
        st.markdown(
            f"### <span style='color:{tier_cfg['color']}'>"
            f"{tier_cfg['label']}</span>", unsafe_allow_html=True)
        rec = result["recommendation"]
        st.markdown(f"**Recommended action:** {rec['action']}  \n"
                    f"**Owner:** {rec['owner']} · **Priority:** {rec['priority']}")
    st.markdown("#### Top risk drivers (SHAP)")
    drivers = result["top_drivers"]
    chart_df = pd.DataFrame(
        {"feature": list(drivers.keys()), "impact": list(drivers.values())})
    st.bar_chart(chart_df.set_index("feature"))

footer()

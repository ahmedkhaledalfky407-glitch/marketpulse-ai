"""Model Insights page — governance, metrics and limitations.

Added 2026-11-28 to complete V1 (``pages/`` contained only a .gitkeep).
Reads everything from the Phase 06 artifacts via ``utils.load_model``.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import streamlit as st

from components.ui import error_banner, footer, metric_bars, page_header
from config.settings import APP_TITLE
from utils.load_model import load_artifacts

st.set_page_config(page_title=f"Model Insights — {APP_TITLE}", layout="wide")

# Load the shared design-token stylesheet (app.py does the same for Home;
# each page must inject it on its own run). Added with the 2026-11-28 UI polish.
_css_path = Path(__file__).resolve().parent.parent / "assets" / "style.css"
if _css_path.exists():
    st.markdown(f"<style>{_css_path.read_text(encoding='utf-8')}</style>",
                unsafe_allow_html=True)
page_header("🧠 Model Insights",
            "Governance, evaluation metrics and known limitations.")

try:
    artifacts = load_artifacts()
except FileNotFoundError as exc:
    error_banner(f"Model artifacts could not be loaded.<br><small>{exc}</small>")
    footer()
    st.stop()

card = artifacts["model_card"]
metrics = artifacts["metrics"]
pipeline = artifacts["pipeline"]

st.markdown(f"**Model:** {card.get('model_name')} · "
            f"**Version:** {card.get('version')} · "
            f"**Owner:** {card.get('owner')} · **Date:** {card.get('date')}")
st.markdown(f"**Intended use:** {card.get('intended_use')}")
st.markdown(f"**Methodology:** {card.get('methodology')}")
st.markdown(f"**Label definition:** {card.get('label_definition')}")

st.markdown("#### Test metrics (documented Phase 06 evaluation)")
tm = metrics.get("test_metrics", {})
if tm:
    metric_bars(tm)
    st.dataframe(pd.DataFrame([tm]).T.rename(columns={0: "value"}),
                 use_container_width=True)

st.markdown("#### Cross-validation comparison")
cv = metrics.get("cv_metrics", {})
if cv:
    st.dataframe(pd.DataFrame(cv).T, use_container_width=True)

st.markdown("#### Feature importance (deployed pipeline)")
try:
    clf = pipeline.named_steps["clf"]
    importances = pd.Series(clf.feature_importances_,
                            index=card.get("features", []))
    st.bar_chart(importances.sort_values(ascending=True))
except Exception as exc:  # pragma: no cover - display guard
    st.warning(f"Feature importances unavailable: {exc}")

st.markdown("#### Limitations")
st.markdown(f"- {card.get('limitations', '—')}")
st.markdown(f"#### Ethical considerations")
st.markdown(f"- {card.get('ethical_considerations', '—')}")

footer()

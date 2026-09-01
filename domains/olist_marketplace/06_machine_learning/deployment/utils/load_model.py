"""Artifact loading and logging setup for the deployment app.

The model pipeline, model card and metrics report are loaded once and cached
by Streamlit. Missing or corrupt artifacts are surfaced as a clear, friendly
error rather than crashing the application.
"""

import json
import logging
from pathlib import Path

import joblib
import streamlit as st

from config.settings import ARTIFACTS_DIR, LOGS_DIR

_LOGGER = logging.getLogger("churn_app")


def _configure_logging() -> None:
    """Create the logs directory and a file handler (idempotent)."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    if _LOGGER.handlers:
        return
    _LOGGER.setLevel(logging.INFO)
    handler = logging.FileHandler(LOGS_DIR / "app.log", encoding="utf-8")
    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    )
    _LOGGER.addHandler(handler)


@st.cache_resource(show_spinner="Loading model artifacts…")
def load_artifacts():
    """Load the pipeline, model card and metrics report.

    Returns a dict with keys: pipeline, model_card, metrics, threshold.
    Raises FileNotFoundError with a readable message when artifacts are absent.
    """
    _configure_logging()
    expected = {
        "pipeline": ARTIFACTS_DIR / "churn_pipeline.joblib",
        "model_card": ARTIFACTS_DIR / "model_card.json",
        "metrics": ARTIFACTS_DIR / "metrics_report.json",
    }
    missing = [str(p) for p in expected.values() if not Path(p).exists()]
    if missing:
        raise FileNotFoundError(
            "Required artifacts not found: " + ", ".join(missing)
        )

    pipeline = joblib.load(expected["pipeline"])
    with open(expected["model_card"], "r", encoding="utf-8") as fh:
        model_card = json.load(fh)
    with open(expected["metrics"], "r", encoding="utf-8") as fh:
        metrics = json.load(fh)

    # Prefer the artifact-declared threshold; fall back to the config constant.
    threshold = float(
        metrics.get("selected_threshold") or model_card.get("operating_threshold") or 0.45
    )

    _LOGGER.info(
        "Artifacts loaded | model=%s version=%s threshold=%.3f",
        model_card.get("model_name"),
        model_card.get("version"),
        threshold,
    )
    return {
        "pipeline": pipeline,
        "model_card": model_card,
        "metrics": metrics,
        "threshold": threshold,
    }

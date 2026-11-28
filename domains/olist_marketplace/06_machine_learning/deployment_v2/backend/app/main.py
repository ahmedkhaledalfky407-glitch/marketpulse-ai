"""Deployment V2 — FastAPI backend for the Olist Churn Predictor.

Implemented 2026-11-28 (addition only). Until now ``deployment_v2/`` held
only the README and ``run_local.ps1``; this backend implements the API the
README specifies (Sprint 2): ``/health``, ``/version``, ``/model-info``,
``/metrics`` and ``/predict``. All ML logic lives here — the React frontend
only renders API responses and never predicts.

The Phase 06 pipeline is reused: the same 12 features, the 0.45 operating
threshold and SHAP (TreeExplainer) explanations as V1. Artifacts are loaded
from ``backend/artifacts/`` (read-only copies), falling back to the Phase 06
``../artifacts/`` folder.

Run:  cd backend && uvicorn app.main:app --port 8000
"""

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Dict, List

import joblib
import numpy as np
import pandas as pd
import shap
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent.parent  # backend/
CANDIDATE_ARTIFACT_DIRS = [
    BASE_DIR / "artifacts",
    BASE_DIR.parent.parent / "artifacts",          # 06_machine_learning/artifacts
    BASE_DIR.parent.parent / "deployment" / "artifacts",
]

FEATURES = [
    "n_orders", "total_spend", "avg_order_value", "total_freight",
    "avg_review", "n_reviews", "n_products", "n_sellers", "n_categories",
    "n_payments", "avg_payment_value", "late_delivery_rate",
]
RISK_TIERS = {
    "Low": {"min": 0.0, "max": 0.30, "label": "Low Risk"},
    "Medium": {"min": 0.30, "max": 0.45, "label": "Medium Risk"},
    "High": {"min": 0.45, "max": 1.01, "label": "High Risk"},
}
RECOMMENDATIONS = {
    "High": {"action": "Personalized win-back offer + customer-success call",
             "owner": "CRM Team", "priority": "P1"},
    "Medium": {"action": "Automated re-engagement email sequence",
               "owner": "Marketing Team", "priority": "P2"},
    "Low": {"action": "No action required; continue monitoring",
            "owner": "—", "priority": "P3"},
}
APP_VERSION = "2.0.0-implementation (2026-11-28)"


def _find_artifacts() -> Path:
    for d in CANDIDATE_ARTIFACT_DIRS:
        if (d / "churn_pipeline.joblib").exists():
            return d
    raise FileNotFoundError(
        "churn_pipeline.joblib not found in any candidate artifacts dir: "
        + ", ".join(str(d) for d in CANDIDATE_ARTIFACT_DIRS))


@lru_cache(maxsize=1)
def load_artifacts() -> Dict:
    d = _find_artifacts()
    pipeline = joblib.load(d / "churn_pipeline.joblib")
    with open(d / "model_card.json", encoding="utf-8") as fh:
        card = json.load(fh)
    metrics = {}
    metrics_path = d / "metrics_report.json"
    if metrics_path.exists():
        with open(metrics_path, encoding="utf-8") as fh:
            metrics = json.load(fh)
    threshold = float(metrics.get("selected_threshold")
                      or card.get("operating_threshold") or 0.45)
    return {"pipeline": pipeline, "model_card": card, "metrics": metrics,
            "threshold": threshold, "artifacts_dir": str(d)}


class PredictRequest(BaseModel):
    n_orders: float = Field(ge=0)
    total_spend: float = Field(ge=0)
    avg_order_value: float = Field(ge=0)
    total_freight: float = Field(ge=0)
    avg_review: float = Field(ge=1, le=5)
    n_reviews: float = Field(ge=0)
    n_products: float = Field(ge=0)
    n_sellers: float = Field(ge=0)
    n_categories: float = Field(ge=0)
    n_payments: float = Field(ge=0)
    avg_payment_value: float = Field(ge=0)
    late_delivery_rate: float = Field(ge=0, le=1)


class PredictResponse(BaseModel):
    probability: float
    tier: str
    tier_label: str
    threshold: float
    recommendation: Dict[str, str]
    top_drivers: Dict[str, float]
    base_value: float


def risk_tier(probability: float) -> str:
    for tier, bounds in RISK_TIERS.items():
        if bounds["min"] <= probability < bounds["max"]:
            return tier
    return "High"


def explain(pipeline, feature_df: pd.DataFrame):
    clf = pipeline.named_steps.get("clf") or pipeline.steps[-1][1]
    prep = pipeline.named_steps.get("prep") or pipeline.steps[0][1]
    x = prep.transform(feature_df)
    explainer = shap.TreeExplainer(clf)
    values = explainer.shap_values(x)
    if isinstance(values, list):
        values = values[1]
    base = explainer.expected_value
    if isinstance(base, (list, np.ndarray)):
        base = np.atleast_1d(base)[-1]
    return np.asarray(values)[0], float(base)


app = FastAPI(title="Olist Churn Predictor API", version=APP_VERSION)

_origins = os.environ.get(
    "CHURN_CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173").split(",")
app.add_middleware(CORSMiddleware, allow_origins=_origins,
                   allow_methods=["*"], allow_headers=["*"])


@app.get("/health")
def health():
    try:
        load_artifacts()
        return {"status": "ok", "model_loaded": True}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=str(exc))


@app.get("/version")
def version():
    return {"api_version": APP_VERSION, "app": "deployment_v2"}


@app.get("/model-info")
def model_info():
    art = load_artifacts()
    return {"model_card": art["model_card"], "threshold": art["threshold"],
            "features": FEATURES, "artifacts_dir": art["artifacts_dir"]}


@app.get("/metrics")
def metrics():
    return load_artifacts()["metrics"]


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    art = load_artifacts()
    feature_df = pd.DataFrame(
        [{f: float(getattr(req, f)) for f in FEATURES}], columns=FEATURES)
    probability = float(art["pipeline"].predict_proba(feature_df)[0, 1])
    tier = risk_tier(probability)
    shap_values, base_value = explain(art["pipeline"], feature_df)
    order = np.argsort(np.abs(shap_values))[::-1][:5]
    drivers = {FEATURES[i]: float(shap_values[i]) for i in order}
    return PredictResponse(
        probability=probability, tier=tier,
        tier_label=RISK_TIERS[tier]["label"], threshold=art["threshold"],
        recommendation=RECOMMENDATIONS[tier], top_drivers=drivers,
        base_value=base_value)

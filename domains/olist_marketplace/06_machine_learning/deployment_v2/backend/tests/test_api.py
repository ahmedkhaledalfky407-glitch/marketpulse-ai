"""API tests for the Deployment V2 backend (added 2026-11-28)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

SAMPLE = {
    "n_orders": 1, "total_spend": 120.0, "avg_order_value": 120.0,
    "total_freight": 20.0, "avg_review": 2.0, "n_reviews": 1,
    "n_products": 1, "n_sellers": 1, "n_categories": 1, "n_payments": 1,
    "avg_payment_value": 120.0, "late_delivery_rate": 0.5,
}


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["model_loaded"] is True


def test_model_info_features():
    r = client.get("/model-info")
    assert r.status_code == 200
    assert len(r.json()["features"]) == 12
    assert r.json()["threshold"] == 0.45


def test_predict_shape():
    r = client.post("/predict", json=SAMPLE)
    assert r.status_code == 200
    body = r.json()
    assert 0.0 <= body["probability"] <= 1.0
    assert body["tier"] in {"Low", "Medium", "High"}
    assert len(body["top_drivers"]) == 5


def test_predict_validation():
    bad = dict(SAMPLE, avg_review=9.9)
    r = client.post("/predict", json=bad)
    assert r.status_code == 422

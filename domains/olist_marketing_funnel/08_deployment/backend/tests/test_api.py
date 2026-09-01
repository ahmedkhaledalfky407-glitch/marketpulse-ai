import io
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from app import main


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DB_PATH", tmp_path / "test.db")
    main.init_db(seed=False)
    now = datetime.now(timezone.utc).isoformat()
    with main.db() as conn:
        conn.execute(
            "INSERT INTO leads(mql_id,display_name,origin,landing_page_id,channel_name,first_contact_date,status,conversion_score,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
            ("TEST-001", "Lead Test", "organic_search", "unknown", "Organic Search", "2018-05-01", "new", .71, now, now),
        )
        lead_id = conn.execute("SELECT id FROM leads").fetchone()[0]
        conn.execute("INSERT INTO score_history(lead_id,score,event,created_at) VALUES(?,?,?,?)", (lead_id, 71, "Initial model prediction", now))
    with TestClient(main.app) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["model_loaded"] is True


def test_lead_listing_and_details(client):
    listing = client.get("/api/leads?q=TEST-001").json()
    assert listing["total"] == 1
    lead = client.get(f"/api/leads/{listing['items'][0]['id']}")
    assert lead.status_code == 200
    assert lead.json()["mql_id"] == "TEST-001"


def test_prediction_and_score_history(client):
    lead_id = client.get("/api/leads").json()["items"][0]["id"]
    response = client.post(f"/api/leads/{lead_id}/score", json={"origin": "organic_search", "landing_page_id": "unknown"})
    assert response.status_code == 200
    assert 0 <= response.json()["conversion_score"] <= 100
    history = client.get(f"/api/leads/{lead_id}/score-history").json()["items"]
    assert len(history) == 2


def test_invalid_prediction_and_leakage_blocked(client):
    lead_id = client.get("/api/leads").json()["items"][0]["id"]
    response = client.post(f"/api/leads/{lead_id}/score", json={"origin": "organic_search", "seller_id": "leak"})
    assert response.status_code == 422


def test_activity_creation(client):
    lead_id = client.get("/api/leads").json()["items"][0]["id"]
    response = client.post(f"/api/leads/{lead_id}/activities", json={"kind": "contacted", "note": "Reached seller"})
    assert response.status_code == 201
    lead = client.get(f"/api/leads/{lead_id}").json()
    assert lead["status"] == "contacted"
    assert lead["engagement_score"] > 0


def test_csv_validation_and_import(client):
    bad = client.post("/api/leads/import", files={"file": ("bad.csv", b"lead_id,origin,unexpected\nX,organic_search,no", "text/csv")})
    assert bad.status_code == 400
    content = b"lead_id,name,email,origin,landing_page_id,first_contact_date\nNEW-1,New Store,new@example.com,paid_search,unknown,2018-05-01\n"
    good = client.post("/api/leads/import", files={"file": ("leads.csv", io.BytesIO(content), "text/csv")})
    assert good.status_code == 200
    assert good.json()["accepted"] == 1
    assert good.json()["items"][0]["conversion_score"] >= 0


def test_work_queue_ordering(client):
    items = client.get("/api/work-queue").json()["items"]
    scores = [item["priority_score"] for item in items]
    assert scores == sorted(scores, reverse=True)


def test_model_contract_and_artifact(client):
    info = client.get("/api/model/info").json()
    assert info["feature_contract"]["allowed"] == main.FEATURES
    assert "seller_id" in info["feature_contract"]["excluded_leakage"]
    pipeline, metrics, card = main.artifacts()
    assert pipeline is not None
    assert list(pipeline.feature_names_in_) == main.FEATURES
    assert card["features"]["names"] == main.FEATURES
    assert type(pipeline.named_steps["classifier"]).__name__ == "LogisticRegression"
    assert metrics["selection"]["selected_model"] == card["selection"]["selected"]
    assert metrics["threshold_policy"]["uses_test_labels"] is False


def test_marketing_pulse_conversion_rate(client):
    pulse = client.get("/api/marketing-pulse")
    assert pulse.status_code == 200
    body = pulse.json()
    assert body["product"] == "Marketing Funnel"
    assert body["total_mqls"] == 8000
    assert body["closed_won"] == 842
    assert body["conversion_rate"] == 10.53
    assert body["timing"]["best_month"]["conversion_rate"] > 0
    assert body["timing"]["best_day"]["conversion_rate"] > 0


def test_add_lead_scores_and_saves(client):
    response = client.post("/api/leads", json={
        "name": "Committee Demo Store",
        "email": "demo@example.com",
        "phone": "+201000000000",
        "owner": "Marketing Team",
        "origin": "paid_search",
        "landing_page_id": "demo-page",
        "first_contact_date": "2026-08-23",
    })
    assert response.status_code == 201
    body = response.json()
    assert body["display_name"] == "Committee Demo Store"
    assert body["mql_id"].startswith("MP-")
    assert 0 <= body["conversion_score"] <= 100
    assert client.get(f"/api/leads/{body['id']}").status_code == 200


def test_campaign_prediction_uses_model(client):
    response = client.post("/api/marketing/predict", json={
        "origin": "paid_search",
        "landing_page_id": "unknown",
        "campaign_date": "2026-09-15",
        "planned_leads": 1000,
    })
    assert response.status_code == 200
    body = response.json()
    assert 0 <= body["predicted_conversion_rate"] <= 100
    assert body["expected_conversions"] >= 0
    assert body["model_used"] == "Olist Marketing Funnel Conversion Predictor"


def test_unified_analytical_dataset_upload_is_accepted(client):
    content = main.DATASET.read_bytes()
    response = client.post(
        "/api/leads/import",
        files={"file": ("mql_unified_analytical_dataset.csv", content, "text/csv")},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["dataset_mode"] == "historical_marketing_analysis"
    assert body["accepted"] == 8000
    assert body["actual_conversion_rate"] == 10.53
    assert body["closed_won"] == 842

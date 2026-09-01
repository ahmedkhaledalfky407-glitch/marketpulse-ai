from app.main import health, model_info, ranker, recommend
from app.schemas import Candidate, RecommendationRequest


def test_health_is_inspectable():
    response = health()
    assert response["service"] == "instacart-recommendation-service"
    assert response["status"] in ("ok", "degraded")


def test_model_info_contract():
    response = model_info()
    if ranker.ready:
        assert len(response["features"]) == 19


def test_recommendation_contract():
    if not ranker.ready:
        ranker.load()
    request = RecommendationRequest(customer_id=1, kind="reorder", limit=2, candidates=[Candidate(product_id=1, features={})])
    response = recommend(request)
    assert response.recommendations[0].product_id == 1

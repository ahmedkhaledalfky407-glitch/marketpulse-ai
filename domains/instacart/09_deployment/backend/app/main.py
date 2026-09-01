from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .recommender import HybridRanker, ModelNotReady
from .data_service import snapshot
from .schemas import RecommendationRequest, RecommendationResponse

settings = get_settings()
ranker = HybridRanker(settings.model_path, settings.model_version)


@asynccontextmanager
async def lifespan(_: FastAPI):
    try:
        ranker.load()
    except ModelNotReady:
        # The service remains inspectable in CI and can report a degraded health state.
        pass
    yield


app = FastAPI(title="Instacart Recommendation API", version=settings.model_version, lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str | bool]:
    return {"status": "ok" if ranker.ready else "degraded", "service": settings.service_name, "model_ready": ranker.ready, "snapshot_ready": snapshot.ready}


@app.get("/customers")
def customers(limit: int = 20) -> dict[str, object]:
    return {"source": snapshot.history_source if snapshot._loaded else "loading", "customers": snapshot.sample_customers(max(1, min(limit, 100)))}


@app.get("/customers/{customer_id}/recommendations", response_model=RecommendationResponse)
def customer_recommendations(customer_id: int, kind: str = "reorder", limit: int = 10) -> RecommendationResponse:
    if kind not in {"reorder", "discovery", "cross_sell"}:
        raise HTTPException(status_code=422, detail="kind must be reorder, discovery, or cross_sell")
    try:
        candidates = snapshot.candidates(customer_id, kind, limit)
        values = ranker.rank(candidates, min(max(limit, 1), 100), kind)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=f"Customer {customer_id} is not present in the prepared snapshot") from exc
    except ModelNotReady as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return RecommendationResponse(model_version=settings.model_version, customer_id=customer_id, recommendations=values)


@app.get("/new-customer/recommendations", response_model=RecommendationResponse)
def new_customer_recommendations(limit: int = 10) -> RecommendationResponse:
    try:
        candidates = snapshot.cold_start_candidates(limit)
        values = ranker.rank(candidates, min(max(limit, 1), 100), "new_customer")
    except ModelNotReady as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return RecommendationResponse(model_version=settings.model_version, customer_id=None, recommendations=values)


@app.get("/products/search")
def search_products(q: str = "", limit: int = 20) -> dict[str, object]:
    return {"products": snapshot.search_products(q, limit), "source": "prepared_catalog"}


@app.get("/model/info")
def model_info() -> dict[str, object]:
    return {"model_version": settings.model_version, "model_path": str(settings.model_path), "features": ranker._artifact.get("features", []) if ranker.ready else []}


@app.post("/recommend", response_model=RecommendationResponse)
def recommend(request: RecommendationRequest) -> RecommendationResponse:
    if len(request.candidates) > settings.max_candidates:
        raise HTTPException(status_code=413, detail=f"Too many candidates; maximum is {settings.max_candidates}")
    try:
        values = ranker.rank([candidate.model_dump() for candidate in request.candidates], request.limit, request.kind)
    except ModelNotReady as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return RecommendationResponse(model_version=settings.model_version, customer_id=request.customer_id, recommendations=values)

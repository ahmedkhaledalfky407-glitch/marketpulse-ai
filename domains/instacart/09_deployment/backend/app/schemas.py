from typing import Literal

from pydantic import BaseModel, Field


class Candidate(BaseModel):
    product_id: int = Field(gt=0)
    product_name: str | None = None
    features: dict[str, float] = Field(default_factory=dict)


class RecommendationRequest(BaseModel):
    customer_id: int | None = Field(default=None, gt=0)
    candidates: list[Candidate] = Field(min_length=1)
    kind: Literal["reorder", "discovery", "cross_sell"] = "reorder"
    limit: int = Field(default=10, ge=1, le=100)


class Recommendation(BaseModel):
    product_id: int
    product_name: str | None
    score: float
    rank: int
    kind: str


class RecommendationResponse(BaseModel):
    model_version: str
    customer_id: int | None
    recommendations: list[Recommendation]

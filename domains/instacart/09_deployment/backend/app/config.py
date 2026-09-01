from functools import lru_cache
from pathlib import Path
import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    service_name: str = "instacart-recommendation-service"
    environment: str = "development"
    model_path: Path = Path("07_recommendation_system/hybrid_ranker.pkl")
    model_version: str = "1.0"
    max_candidates: int = 500
    cors_origins: str = "http://127.0.0.1:5173,http://localhost:5173,http://127.0.0.1:5174,http://localhost:5174"


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    # Resolve relative model paths from this file's deployment directory.
    if not settings.model_path.is_absolute():
        cwd_path = (Path.cwd() / settings.model_path).resolve()
        domain_path = (Path(__file__).resolve().parents[3] / settings.model_path).resolve()
        settings.model_path = cwd_path if cwd_path.exists() else domain_path
    return settings

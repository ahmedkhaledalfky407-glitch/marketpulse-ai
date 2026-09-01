from pathlib import Path
from threading import Lock
from typing import Any

import joblib
import pandas as pd


FEATURES = [
    "u_n_orders", "u_n_items", "u_reorder_rate", "u_n_unique_prods", "u_avg_basket",
    "p_n_orders", "p_n_users", "p_reorder_rate", "p_n_items", "up_n_purchases",
    "up_n_reorders", "up_reorder_rate", "up_days_since", "up_orders_since", "up_freq",
    "up_in_history", "als_score", "als_rank", "max_embed_sim",
]


class ModelNotReady(RuntimeError):
    pass


class HybridRanker:
    """Thread-safe, startup-loaded wrapper around the validated hybrid ranker."""

    def __init__(self, model_path: Path, version: str):
        self.model_path = model_path
        self.version = version
        self._lock = Lock()
        self._artifact: dict[str, Any] | None = None

    @property
    def ready(self) -> bool:
        return self._artifact is not None

    def load(self) -> None:
        if not self.model_path.exists():
            raise ModelNotReady(f"Model artifact not found: {self.model_path}")
        with self._lock:
            self._artifact = joblib.load(self.model_path)
            actual = self._artifact.get("features")
            if actual != FEATURES:
                raise ModelNotReady("Model feature contract does not match the production contract")

    def rank(self, candidates: list[dict[str, Any]], limit: int, kind: str) -> list[dict[str, Any]]:
        if self._artifact is None:
            raise ModelNotReady("Model has not been loaded")
        rows = []
        for candidate in candidates:
            values = {feature: float(candidate.get("features", {}).get(feature, 0.0)) for feature in FEATURES}
            rows.append(values)
        frame = pd.DataFrame(rows, columns=FEATURES)
        model = self._artifact["model"]
        probabilities = model.predict_proba(frame)[:, 1]
        ranked = sorted(zip(candidates, probabilities), key=lambda item: float(item[1]), reverse=True)[:limit]
        return [
            {"product_id": item[0]["product_id"], "product_name": item[0].get("product_name"),
             "score": round(float(item[1]), 6), "rank": rank, "kind": kind}
            for rank, item in enumerate(ranked, start=1)
        ]

from pathlib import Path
from threading import Lock
from typing import Any

import pandas as pd

from .config import get_settings


class InstacartSnapshot:
    """Builds serving-time features from the prepared Instacart snapshot.

    The repository contains the prepared train order lines, but not the prior-order
    line file used by the offline notebook. This service therefore exposes the
    available prepared snapshot explicitly, instead of silently pretending it is a
    live production order store.
    """

    def __init__(self) -> None:
        self._lock = Lock()
        self._loaded = False

    def _load(self) -> None:
        if self._loaded:
            return
        with self._lock:
            if self._loaded:
                return
            root = Path(__file__).resolve().parents[3]
            data = root / "03_data_preparation" / "data"
            self.orders = pd.read_parquet(data / "prepared_orders.parquet", columns=["order_id", "user_id", "order_number", "eval_set", "days_since_prior_order"])
            prior_path = data / "prepared_order_products_prior.parquet"
            history_path = prior_path if prior_path.exists() else data / "prepared_order_products_train.parquet"
            self.history_source = "prepared_prior" if prior_path.exists() else "prepared_train_snapshot"
            self.lines = pd.read_parquet(history_path, columns=["order_id", "product_id", "reordered"])
            self.products = pd.read_parquet(data / "prepared_products.parquet", columns=["product_id", "product_name", "aisle_id", "department_id"])
            departments = pd.read_parquet(data / "prepared_departments.parquet")
            aisles = pd.read_parquet(data / "prepared_aisles.parquet")
            self.products = self.products.merge(aisles, on="aisle_id", how="left").merge(departments, on="department_id", how="left")
            self.train = self.lines.merge(self.orders[["order_id", "user_id", "order_number"]], on="order_id", how="inner")
            self.user_order_counts = self.orders.groupby("user_id")["order_id"].nunique()
            self.user_stats = self.train.groupby("user_id").agg(
                u_n_items=("product_id", "size"), u_n_unique_prods=("product_id", "nunique"),
                u_reorder_rate=("reordered", "mean"), u_n_orders=("order_number", "max"),
            )
            self.user_stats["u_avg_basket"] = self.user_stats["u_n_items"] / self.user_stats["u_n_orders"].clip(lower=1)
            self.product_stats = self.train.groupby("product_id").agg(
                p_n_orders=("order_id", "nunique"), p_n_users=("user_id", "nunique"),
                p_n_items=("product_id", "size"), p_reorder_rate=("reordered", "mean"),
            )
            self.user_product = self.train.groupby(["user_id", "product_id"]).agg(
                up_n_purchases=("order_id", "size"), up_n_reorders=("reordered", "sum"),
            ).reset_index()
            self.popular = self.product_stats.sort_values(["p_n_orders", "p_n_items"], ascending=False).head(100).index.astype(int).tolist()
            self.product_names = self.products.set_index("product_id")["product_name"].to_dict()
            self._loaded = True

    @property
    def ready(self) -> bool:
        try:
            self._load()
            return True
        except Exception:
            return False

    def sample_customers(self, limit: int = 20) -> list[int]:
        self._load()
        return [int(x) for x in self.user_stats.index.sort_values()[:limit]]

    def candidates(self, user_id: int, kind: str, limit: int) -> list[dict[str, Any]]:
        self._load()
        if user_id not in self.user_stats.index:
            raise KeyError(user_id)
        history = self.user_product[self.user_product.user_id == user_id].copy()
        history_ids = set(history.product_id.astype(int))
        if kind == "discovery":
            ids = [x for x in self.popular if x not in history_ids][: max(limit * 5, 20)]
        else:
            ids = list(history_ids)[: max(limit * 5, 20)]
            if kind == "cross_sell":
                ids += [x for x in self.popular if x not in history_ids][: max(limit * 3, 15)]
        user = self.user_stats.loc[user_id]
        rows = []
        for product_id in dict.fromkeys(int(x) for x in ids):
            p = self.product_stats.loc[product_id] if product_id in self.product_stats.index else pd.Series(dtype=float)
            up = history[history.product_id == product_id]
            purchases = int(up.up_n_purchases.iloc[0]) if len(up) else 0
            reorders = int(up.up_n_reorders.iloc[0]) if len(up) else 0
            orders = max(float(user.u_n_orders), 1.0)
            rows.append({
                "product_id": product_id, "product_name": self.product_names.get(product_id),
                "features": {
                    "u_n_orders": float(user.u_n_orders), "u_n_items": float(user.u_n_items),
                    "u_reorder_rate": float(user.u_reorder_rate), "u_n_unique_prods": float(user.u_n_unique_prods),
                    "u_avg_basket": float(user.u_avg_basket), "p_n_orders": float(p.get("p_n_orders", 0)),
                    "p_n_users": float(p.get("p_n_users", 0)), "p_reorder_rate": float(p.get("p_reorder_rate", 0)),
                    "p_n_items": float(p.get("p_n_items", 0)), "up_n_purchases": float(purchases),
                    "up_n_reorders": float(reorders), "up_reorder_rate": float(reorders / purchases) if purchases else 0.0,
                    "up_days_since": 0.0, "up_orders_since": 0.0, "up_freq": float(purchases / orders),
                    "up_in_history": float(purchases > 0), "als_score": 0.0, "als_rank": 0.0, "max_embed_sim": 1.0 if purchases else 0.0,
                },
            })
        return rows

    def search_products(self, query: str, limit: int = 20) -> list[dict[str, Any]]:
        self._load()
        q = query.strip().lower()
        frame = self.products if not q else self.products[self.products.product_name.str.lower().str.contains(q, na=False)]
        popular = self.product_stats["p_n_orders"] if "p_n_orders" in self.product_stats else pd.Series(dtype=float)
        rows = []
        for _, row in frame.head(max(1, min(limit, 50))).iterrows():
            pid = int(row.product_id)
            rows.append({"product_id": pid, "product_name": row.product_name, "aisle": row.get("aisle", "Grocery"), "popularity": int(popular.get(pid, 0))})
        return rows

    def cold_start_candidates(self, limit: int = 10) -> list[dict[str, Any]]:
        """Popularity fallback for a customer with no order history."""
        self._load()
        rows = []
        for product_id in self.popular[: max(limit * 3, 30)]:
            p = self.product_stats.loc[product_id]
            rows.append({
                "product_id": int(product_id), "product_name": self.product_names.get(int(product_id)),
                "features": {
                    "u_n_orders": 0.0, "u_n_items": 0.0, "u_reorder_rate": 0.0, "u_n_unique_prods": 0.0, "u_avg_basket": 0.0,
                    "p_n_orders": float(p.p_n_orders), "p_n_users": float(p.p_n_users), "p_reorder_rate": float(p.p_reorder_rate),
                    "p_n_items": float(p.p_n_items), "up_n_purchases": 0.0, "up_n_reorders": 0.0, "up_reorder_rate": 0.0,
                    "up_days_since": 0.0, "up_orders_since": 0.0, "up_freq": 0.0, "up_in_history": 0.0,
                    "als_score": 0.0, "als_rank": 0.0, "max_embed_sim": 0.0,
                },
            })
        return rows


snapshot = InstacartSnapshot()

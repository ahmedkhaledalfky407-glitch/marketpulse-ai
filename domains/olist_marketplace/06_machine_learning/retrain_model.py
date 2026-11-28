"""Retrain the Phase 06 Olist churn model from the raw Olist CSV files.

Added 2026-11-28 (addition only — no existing file is modified). The original
``churn_pipeline.joblib`` was never committed to GitHub, so this script
rebuilds it following the exact methodology documented in
``_generate_notebook.py`` (Section 12-14) and ``artifacts/model_card.json``:

- customer-level aggregation of the unified (order-item grain) dataset,
- churn label: recency_days > 365 vs snapshot = max(purchase) + 30 days,
- winsorization of monetary features at 1/99 percentiles,
- 12 leakage-controlled features, stratified 80/20 split (random_state=42),
- Pipeline(ColumnTransformer(StandardScaler) -> GradientBoostingClassifier
  with scikit-learn defaults, random_state=42); Logistic Regression baseline
  is cross-validated for comparison, as in the notebook.

Usage:
    python retrain_model.py --data-dir /path/to/raw_olist_csvs \
        [--out-dir artifacts] [--also-copy-to deployment/artifacts]

Outputs (in --out-dir): churn_pipeline.joblib, metrics_report_retrained.json
The documented metrics_report.json / model_card.json are NOT overwritten.
"""

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = [
    "n_orders", "total_spend", "avg_order_value", "total_freight",
    "avg_review", "n_reviews", "n_products", "n_sellers", "n_categories",
    "n_payments", "avg_payment_value", "late_delivery_rate",
]
RECENCY_THRESHOLD = 365


def build_unified(data_dir: Path) -> pd.DataFrame:
    """Join the raw Olist tables into the order-item grain unified dataset."""
    items = pd.read_csv(data_dir / "olist_order_items_dataset.csv")
    orders = pd.read_csv(data_dir / "olist_orders_dataset.csv")
    customers = pd.read_csv(data_dir / "olist_customers_dataset.csv")
    products = pd.read_csv(data_dir / "olist_products_dataset.csv")
    payments = pd.read_csv(data_dir / "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(data_dir / "olist_order_reviews_dataset.csv")
    try:
        trans = pd.read_csv(data_dir / "product_category_name_translation.csv")
        en_col = ("product_category_name_translation"
                  if "product_category_name_translation" in trans.columns
                  else "product_category_name_english")
        trans = trans.rename(columns={en_col: "product_category_name_en"})
        products = products.merge(
            trans[["product_category_name", "product_category_name_en"]],
            on="product_category_name", how="left")
        products["product_category_name_en"] = products[
            "product_category_name_en"].fillna(products["product_category_name"])
    except FileNotFoundError:
        products["product_category_name_en"] = products["product_category_name"]

    # One review score per order (mean when an order has several reviews).
    rev = reviews.groupby("order_id")["review_score"].mean().reset_index()
    # Primary payment type + mean payment value per order (avoids fan-out).
    pay = payments.sort_values("payment_sequential").groupby("order_id").agg(
        payment_type=("payment_type", "first"),
        payment_value=("payment_value", "mean"),
    ).reset_index()

    df = items.merge(orders, on="order_id", how="left")
    df = df.merge(customers[["customer_id", "customer_unique_id"]],
                  on="customer_id", how="left")
    df = df.merge(products[["product_id", "product_category_name_en"]],
                  on="product_id", how="left")
    df = df.merge(rev, on="order_id", how="left")
    df = df.merge(pay, on="order_id", how="left")
    df["delivery_delayed"] = (
        pd.to_datetime(df["order_delivered_customer_date"], errors="coerce")
        > pd.to_datetime(df["order_estimated_delivery_date"], errors="coerce")
    ).astype(float)
    return df


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Section 12 of the Phase 06 notebook, verbatim logic."""
    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"], errors="coerce")
    snapshot = df["order_purchase_timestamp"].max() + pd.Timedelta(days=30)
    print("Data snapshot (recency reference):", snapshot.date())

    feat = df.groupby("customer_unique_id").agg(
        n_orders=("order_id", "nunique"),
        total_spend=("price", "sum"),
        avg_order_value=("price", "mean"),
        total_freight=("freight_value", "sum"),
        avg_review=("review_score", "mean"),
        n_reviews=("review_score", "count"),
        n_products=("product_id", "nunique"),
        n_sellers=("seller_id", "nunique"),
        n_categories=("product_category_name_en", "nunique"),
        n_payments=("payment_type", "nunique"),
        avg_payment_value=("payment_value", "mean"),
        last_purchase=("order_purchase_timestamp", "max"),
        first_purchase=("order_purchase_timestamp", "min"),
    ).reset_index()

    tmp = df.groupby("customer_unique_id")["delivery_delayed"].mean().reset_index()
    tmp.columns = ["customer_unique_id", "late_delivery_rate"]
    feat = feat.merge(tmp, on="customer_unique_id", how="left")
    feat["late_delivery_rate"] = feat["late_delivery_rate"].fillna(0.0)

    feat["recency_days"] = (snapshot - feat["last_purchase"]).dt.days
    feat["churn"] = (feat["recency_days"] > RECENCY_THRESHOLD).astype(int)

    for col in ["total_spend", "avg_order_value", "total_freight",
                "avg_payment_value"]:
        lo, hi = feat[col].quantile([0.01, 0.99])
        feat[col] = feat[col].clip(lo, hi)

    print("Customer-level rows:", len(feat))
    print("Churn rate: {:.2%}".format(feat["churn"].mean()))
    feat.attrs["snapshot"] = str(snapshot.date())
    return feat


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out-dir", default="artifacts")
    ap.add_argument("--also-copy-to", default=None)
    args = ap.parse_args()

    df = build_unified(Path(args.data_dir))
    print("Unified rows (item grain):", len(df))
    feat = build_features(df)

    X = feat[FEATURES].fillna(0.0)
    y = feat["churn"].astype(int)
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    print("Train:", X_tr.shape, "Test:", X_te.shape)

    preprocess = ColumnTransformer([("scale", StandardScaler(), FEATURES)])
    models = {
        "Logistic Regression": Pipeline([
            ("prep", preprocess),
            ("clf", LogisticRegression(max_iter=2000, class_weight="balanced",
                                       random_state=42))]),
        "Gradient Boosting": Pipeline([
            ("prep", preprocess),
            ("clf", GradientBoostingClassifier(random_state=42))]),
    }
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scoring = {"roc_auc": "roc_auc", "pr_auc": "average_precision",
               "f1": "f1", "recall": "recall", "precision": "precision"}
    cv_metrics = {}
    for name, pipe in models.items():
        res = cross_validate(pipe, X_tr, y_tr, cv=cv, scoring=scoring)
        cv_metrics[name] = {k: float(np.mean(res[f"test_{k}"])) for k in scoring}
        print(f"CV {name}: ROC-AUC={cv_metrics[name]['roc_auc']:.4f} "
              f"PR-AUC={cv_metrics[name]['pr_auc']:.4f}")

    gb = models["Gradient Boosting"].fit(X_tr, y_tr)
    proba = gb.predict_proba(X_te)[:, 1]
    thr = 0.45
    pred = (proba >= thr).astype(int)
    test_metrics = {
        "roc_auc": float(roc_auc_score(y_te, proba)),
        "pr_auc": float(average_precision_score(y_te, proba)),
        "f1": float(f1_score(y_te, pred)),
        "recall": float(recall_score(y_te, pred)),
        "precision": float(precision_score(y_te, pred, zero_division=0)),
        "brier": float(brier_score_loss(y_te, proba)),
    }
    print("Test Gradient Boosting:", {k: round(v, 4) for k, v in test_metrics.items()})

    contacted = int(pred.sum())
    true_churn = int(((pred == 1) & (y_te == 1)).sum())
    saved = true_churn * 0.20
    net = saved * 120.0 - contacted * 15.0

    report = {
        "model": "Gradient Boosting",
        "retrained": "2026-11-28 — rebuilt by retrain_model.py because the "
                     "original churn_pipeline.joblib was never committed.",
        "features": FEATURES,
        "cv_metrics": cv_metrics,
        "test_metrics": test_metrics,
        "business_value": {
            "cost_per_contact": 15.0, "clv_recovered": 120.0,
            "recovery_rate": 0.2, "threshold": thr,
            "threshold_basis": "expected_profit",
            "contacted": contacted, "true_churn_contacted": true_churn,
            "est_saved": saved, "net_value_R$": net,
        },
        "selected_threshold": thr,
        "churn_rate": float(y.mean()),
        "train_shape": list(X_tr.shape),
        "test_shape": list(X_te.shape),
        "recency_threshold_days": RECENCY_THRESHOLD,
        "snapshot_date": feat.attrs["snapshot"],
    }

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(gb, out_dir / "churn_pipeline.joblib")
    with open(out_dir / "metrics_report_retrained.json", "w",
              encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    print("Saved:", out_dir / "churn_pipeline.joblib")

    if args.also_copy_to:
        dest = Path(args.also_copy_to)
        dest.mkdir(parents=True, exist_ok=True)
        joblib.dump(gb, dest / "churn_pipeline.joblib")
        print("Copied pipeline to:", dest / "churn_pipeline.joblib")


if __name__ == "__main__":
    main()

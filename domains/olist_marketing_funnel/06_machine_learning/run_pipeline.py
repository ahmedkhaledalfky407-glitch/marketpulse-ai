"""Train and publish the governed Olist marketing-funnel conversion model.

Selection uses mean five-fold cross-validated PR-AUC. The operating threshold
uses maximum F1 on out-of-fold training predictions, never test labels.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_predict,
    cross_validate,
    train_test_split,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import TargetEncoder

RANDOM_STATE = 42
TEST_SIZE = 0.20
CV_FOLDS = 5
MODEL_NAME = "Olist Marketing Funnel Conversion Predictor"
MODEL_VERSION = "1.1"

PHASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PHASE_DIR.parents[2]
DATA_PATH = (
    PROJECT_ROOT
    / "datasets"
    / "processed"
    / "processed"
    / "marketing_funnel"
    / "mql_unified_analytical_dataset.csv"
)
ARTIFACTS_DIR = PHASE_DIR / "artifacts"

FEATURES = [
    "landing_page_id",
    "origin",
    "contact_year",
    "contact_month",
    "contact_quarter",
    "contact_dayofweek",
    "contact_weekend",
    "channel_name",
    "has_declared_revenue",
]
TARGET = "is_converted"
LEAKAGE_FIELDS = [
    "seller_id",
    "sdr_id",
    "sr_id",
    "won_date",
    "business_segment",
    "lead_type",
    "lead_behaviour_profile",
    "business_type",
    "declared_monthly_revenue",
    "time_to_close_days",
    "mql_id",
    "first_contact_date",
]

COLORS = {
    "primary": "#2E86AB",
    "secondary": "#A23B72",
    "accent": "#F18F01",
    "success": "#2ECC71",
    "danger": "#E74C3C",
    "neutral": "#7F8C8D",
}


def utc_timestamp() -> str:
    """Return an ISO-8601 UTC timestamp."""
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def file_sha256(path: Path) -> str:
    """Calculate a SHA-256 checksum."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_data() -> tuple[pd.DataFrame, pd.Series]:
    """Load data and enforce the prediction-time feature contract."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Prepared dataset not found: {DATA_PATH}")
    frame = pd.read_csv(DATA_PATH)
    missing = [column for column in [*FEATURES, TARGET] if column not in frame]
    if missing:
        raise ValueError(f"Prepared dataset is missing required columns: {missing}")
    features = frame.loc[:, FEATURES].copy().fillna("unknown").astype(str)
    target = frame[TARGET].astype(int)
    if not set(target.unique()).issubset({0, 1}):
        raise ValueError("is_converted must be binary (0/1)")
    return features, target


def preprocessor() -> ColumnTransformer:
    """Build deterministic target encoding for the nine categorical fields."""
    encoder = TargetEncoder(
        target_type="binary",
        smooth="auto",
        cv=CV_FOLDS,
        shuffle=True,
        random_state=RANDOM_STATE,
    )
    return ColumnTransformer(
        [("cat", encoder, FEATURES)],
        remainder="drop",
        verbose_feature_names_out=False,
    )


def candidate_models() -> dict[str, Pipeline]:
    """Return candidates with identical preprocessing."""
    return {
        "DummyClassifier": Pipeline(
            [
                ("preprocessor", preprocessor()),
                ("classifier", DummyClassifier(strategy="prior")),
            ]
        ),
        "Logistic Regression": Pipeline(
            [
                ("preprocessor", preprocessor()),
                (
                    "classifier",
                    LogisticRegression(
                        random_state=RANDOM_STATE,
                        max_iter=2000,
                        C=1.0,
                        solver="lbfgs",
                    ),
                ),
            ]
        ),
        "Hist Gradient Boosting": Pipeline(
            [
                ("preprocessor", preprocessor()),
                (
                    "classifier",
                    HistGradientBoostingClassifier(
                        max_iter=200,
                        learning_rate=0.05,
                        max_leaf_nodes=31,
                        random_state=RANDOM_STATE,
                    ),
                ),
            ]
        ),
    }


def select_threshold(y_true: pd.Series, probabilities: np.ndarray) -> float:
    """Select maximum-F1 threshold from training-only OOF probabilities."""
    precision, recall, thresholds = precision_recall_curve(y_true, probabilities)
    scores = 2 * precision[:-1] * recall[:-1] / np.maximum(
        precision[:-1] + recall[:-1], 1e-12
    )
    return float(thresholds[int(np.argmax(scores))])


def save_json(path: Path, payload: dict[str, Any]) -> None:
    """Write a stable human-readable JSON artifact."""
    path.write_text(json.dumps(payload, indent=4), encoding="utf-8")


def create_charts(
    comparison: pd.DataFrame,
    probabilities: dict[str, np.ndarray],
    y_test: pd.Series,
    selected_name: str,
    threshold: float,
    y_pred: np.ndarray,
    selected_model: Pipeline,
) -> None:
    """Regenerate model-specific charts from the selected artifact."""
    sns.set_theme(style="whitegrid")
    ordered = comparison.sort_values("cv_pr_auc")
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.barh(ordered.index, ordered["cv_pr_auc"], color=COLORS["primary"])
    ax.axvline(y_test.mean(), color=COLORS["neutral"], linestyle="--", label="No-skill")
    ax.set_xlabel("Mean 5-fold CV PR-AUC")
    ax.set_title("Candidate Model Comparison — Governed Selection Metric")
    ax.legend()
    fig.tight_layout()
    fig.savefig(ARTIFACTS_DIR / "model_comparison.png", dpi=140)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))
    palette = [COLORS["neutral"], COLORS["accent"], COLORS["primary"]]
    for (name, scores), color in zip(probabilities.items(), palette):
        label = f"{name}{' (Selected)' if name == selected_name else ''}"
        fpr, tpr, _ = roc_curve(y_test, scores)
        axes[0].plot(
            fpr,
            tpr,
            color=color,
            linewidth=2,
            label=f"{label} (AUC={roc_auc_score(y_test, scores):.3f})",
        )
        precision, recall, _ = precision_recall_curve(y_test, scores)
        axes[1].plot(
            recall,
            precision,
            color=color,
            linewidth=2,
            label=f"{label} (AP={average_precision_score(y_test, scores):.3f})",
        )
    axes[0].plot([0, 1], [0, 1], "k:", label="Random")
    axes[0].set(xlabel="False Positive Rate", ylabel="True Positive Rate", title="ROC Curve")
    axes[1].axhline(y_test.mean(), color="black", linestyle=":", label="No-skill")
    axes[1].set(xlabel="Recall", ylabel="Precision", title="Precision-Recall Curve")
    axes[0].legend(fontsize=8)
    axes[1].legend(fontsize=8)
    fig.suptitle("Classification Curves — All Candidate Models", fontweight="bold")
    fig.tight_layout()
    fig.savefig(ARTIFACTS_DIR / "roc_pr_curves.png", dpi=140)
    plt.close(fig)

    selected_probabilities = probabilities[selected_name]
    grid = np.linspace(0.01, 0.99, 150)
    f1_values = [f1_score(y_test, selected_probabilities >= value) for value in grid]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(grid, f1_values, color=COLORS["primary"], linewidth=2)
    ax.axvline(
        threshold,
        color=COLORS["danger"],
        linestyle="--",
        label=f"Training OOF threshold = {threshold:.3f}",
    )
    ax.set(xlabel="Decision threshold", ylabel="Held-out F1", title="Threshold Validation")
    ax.legend()
    fig.tight_layout()
    fig.savefig(ARTIFACTS_DIR / "threshold_optimisation.png", dpi=140)
    plt.close(fig)

    matrix = confusion_matrix(y_test, y_pred)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    sns.heatmap(matrix, annot=True, fmt="d", cmap="Blues", cbar=False, ax=axes[0])
    axes[0].set(xlabel="Predicted label", ylabel="True label", title=f"Confusion Matrix ({threshold:.3f})")
    y_array = y_test.to_numpy()
    axes[1].hist(selected_probabilities[y_array == 0], bins=35, alpha=0.65, color=COLORS["neutral"], label="Not converted", density=True)
    axes[1].hist(selected_probabilities[y_array == 1], bins=35, alpha=0.65, color=COLORS["primary"], label="Converted", density=True)
    axes[1].axvline(threshold, color=COLORS["danger"], linestyle="--", label="Threshold")
    axes[1].set(xlabel="Predicted conversion probability", ylabel="Density", title="Score Distribution")
    axes[1].legend()
    fig.suptitle("Final Model Evaluation", fontweight="bold")
    fig.tight_layout()
    fig.savefig(ARTIFACTS_DIR / "final_evaluation.png", dpi=140)
    plt.close(fig)

    classifier = selected_model.named_steps["classifier"]
    importance = pd.Series(np.abs(classifier.coef_[0]), index=FEATURES).sort_values()
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(importance.index, importance.values, color=COLORS["secondary"])
    ax.set(xlabel="Absolute logistic coefficient", title="Selected Model Feature Importance")
    fig.tight_layout()
    fig.savefig(ARTIFACTS_DIR / "feature_importance.png", dpi=140)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].bar(
        ["All test leads", "Flagged for review"],
        [len(y_test), int(y_pred.sum())],
        color=[COLORS["neutral"], COLORS["primary"]],
    )
    axes[0].set(ylabel="Lead count", title="Illustrative Review Workload")
    axes[1].bar(
        ["Precision", "Recall", "F1"],
        [precision_score(y_test, y_pred), recall_score(y_test, y_pred), f1_score(y_test, y_pred)],
        color=[COLORS["accent"], COLORS["success"], COLORS["primary"]],
    )
    axes[1].set(ylim=(0, 1), ylabel="Score", title="Held-out Operating Metrics")
    fig.suptitle("Operational Threshold Evidence — No Financial Claim", fontweight="bold")
    fig.tight_layout()
    fig.savefig(ARTIFACTS_DIR / "business_impact.png", dpi=140)
    plt.close(fig)


def main() -> None:
    """Run model comparison, selection, evaluation, and publication."""
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    x, y = load_data()
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
    )
    cv = StratifiedKFold(n_splits=CV_FOLDS, shuffle=True, random_state=RANDOM_STATE)
    candidates = candidate_models()
    comparison_rows: list[dict[str, float | str]] = []
    test_probabilities: dict[str, np.ndarray] = {}

    for name, model in candidates.items():
        cv_result = cross_validate(
            model,
            x_train,
            y_train,
            cv=cv,
            scoring={"roc_auc": "roc_auc", "pr_auc": "average_precision"},
            n_jobs=-1,
        )
        model.fit(x_train, y_train)
        probabilities = model.predict_proba(x_test)[:, 1]
        test_probabilities[name] = probabilities
        comparison_rows.append(
            {
                "model": name,
                "cv_roc_auc": float(cv_result["test_roc_auc"].mean()),
                "cv_roc_auc_std": float(cv_result["test_roc_auc"].std()),
                "cv_pr_auc": float(cv_result["test_pr_auc"].mean()),
                "cv_pr_auc_std": float(cv_result["test_pr_auc"].std()),
                "test_roc_auc": float(roc_auc_score(y_test, probabilities)),
                "test_pr_auc": float(average_precision_score(y_test, probabilities)),
            }
        )

    comparison = pd.DataFrame(comparison_rows).set_index("model")
    selected_name = str(comparison["cv_pr_auc"].idxmax())
    selected_model = candidates[selected_name]
    oof_probabilities = cross_val_predict(
        selected_model,
        x_train,
        y_train,
        cv=cv,
        method="predict_proba",
        n_jobs=-1,
    )[:, 1]
    operating_threshold = select_threshold(y_train, oof_probabilities)
    selected_model.fit(x_train, y_train)
    selected_probabilities = selected_model.predict_proba(x_test)[:, 1]
    predictions = (selected_probabilities >= operating_threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, predictions).ravel()

    trained_at = utc_timestamp()
    test_metrics = {
        "roc_auc": float(roc_auc_score(y_test, selected_probabilities)),
        "pr_auc": float(average_precision_score(y_test, selected_probabilities)),
        "brier_score": float(brier_score_loss(y_test, selected_probabilities)),
    }
    classification = {
        "precision": float(precision_score(y_test, predictions)),
        "recall": float(recall_score(y_test, predictions)),
        "f1": float(f1_score(y_test, predictions)),
        "tp": int(tp),
        "fp": int(fp),
        "fn": int(fn),
        "tn": int(tn),
        "flagged_for_review": int(predictions.sum()),
        "test_rows": int(len(y_test)),
    }
    candidates_report = comparison.reset_index().to_dict(orient="records")
    threshold_policy = {
        "method": "maximum_f1_on_training_out_of_fold_predictions",
        "uses_test_labels": False,
        "status": "illustrative_until_sdr_capacity_is_approved",
    }
    metrics_report = {
        "model_name": MODEL_NAME,
        "version": MODEL_VERSION,
        "trained_at": trained_at,
        "dataset_sha256": file_sha256(DATA_PATH),
        "n_train": int(len(x_train)),
        "n_test": int(len(x_test)),
        "base_rate_train": float(y_train.mean()),
        "base_rate_test": float(y_test.mean()),
        "selection": {
            "primary_metric": "mean_5_fold_cv_pr_auc",
            "selected_model": selected_name,
            "tie_breaker": "mean_5_fold_cv_roc_auc",
            "candidates": candidates_report,
        },
        "test_metrics": test_metrics,
        "operating_threshold": operating_threshold,
        "threshold_policy": threshold_policy,
        "classification_at_threshold": classification,
    }

    algorithm = type(selected_model.named_steps["classifier"]).__name__
    model_card = {
        "model_name": MODEL_NAME,
        "version": MODEL_VERSION,
        "algorithm": f"{algorithm} (sklearn)",
        "trained_at": trained_at,
        "selection": {
            "rule": "Highest mean five-fold cross-validated PR-AUC",
            "selected": selected_name,
            "result": float(comparison.loc[selected_name, "cv_pr_auc"]),
        },
        "intended_use": {
            "primary_use": "Rank incoming MQLs for human-reviewed SDR outreach prioritisation",
            "out_of_scope": [
                "Autonomous acceptance or rejection of a seller",
                "Predicting deal revenue size",
                "Scoring leads from unvalidated markets or time periods",
            ],
        },
        "features": {
            "count": len(FEATURES),
            "names": FEATURES,
            "description": "Nine first-contact fields used consistently by training and deployment.",
        },
        "target": {
            "name": TARGET,
            "definition": "1 = MQL matched to a closed deal; 0 = not observed as closed won",
            "base_rate": float(y.mean()),
        },
        "leakage_controls": {
            "excluded_features": LEAKAGE_FIELDS,
            "rationale": "Identifiers and outcome/post-close fields are excluded from prediction payloads.",
        },
        "performance": {
            "test_roc_auc": test_metrics["roc_auc"],
            "test_pr_auc": test_metrics["pr_auc"],
            "brier_score": test_metrics["brier_score"],
            "operating_threshold": operating_threshold,
            "precision_at_threshold": classification["precision"],
            "recall_at_threshold": classification["recall"],
            "f1_at_threshold": classification["f1"],
        },
        "threshold_policy": threshold_policy,
        "limitations": [
            "Predictors are limited to source, landing-page code and calendar signals.",
            "A random split does not establish out-of-time generalisation.",
            "The threshold is not final until SDR workload capacity is approved.",
            "No causal channel-allocation or realised-return claim is supported.",
            "No geography is available for segmented fairness assessment.",
        ],
        "ethical_considerations": [
            "Scores order human review and must not autonomously deny service.",
            "Monitor performance and calibration on later lead cohorts.",
            "CRM activity and post-outcome data must not enter this historical model.",
        ],
        "governance": {
            "review_schedule": "Quarterly and on every data/contract change",
            "owner": "Data Science Team",
            "last_updated": trained_at[:10],
        },
    }

    joblib.dump(selected_model, ARTIFACTS_DIR / "conversion_pipeline.joblib")
    save_json(ARTIFACTS_DIR / "metrics_report.json", metrics_report)
    save_json(ARTIFACTS_DIR / "model_card.json", model_card)
    create_charts(
        comparison,
        test_probabilities,
        y_test,
        selected_name,
        operating_threshold,
        predictions,
        selected_model,
    )

    reloaded = joblib.load(ARTIFACTS_DIR / "conversion_pipeline.joblib")
    if list(getattr(reloaded, "feature_names_in_", [])) != FEATURES:
        raise RuntimeError("Saved model does not match the nine-field deployment contract")
    if not np.allclose(
        reloaded.predict_proba(x_test)[:, 1], selected_probabilities, atol=1e-12
    ):
        raise RuntimeError("Saved model predictions changed after reload")

    print(comparison.round(4).to_string())
    print(f"Selected model: {selected_name}")
    print(f"Operating threshold: {operating_threshold:.6f}")
    print(json.dumps(test_metrics, indent=2))
    print(json.dumps(classification, indent=2))


if __name__ == "__main__":
    main()

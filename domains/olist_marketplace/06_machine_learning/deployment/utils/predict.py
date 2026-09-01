"""Prediction orchestration: feature build -> probability -> tier -> explanation."""

from typing import Dict

from config.settings import FEATURES, RECOMMENDATIONS, RISK_TIERS, THRESHOLD
from utils.explain import explain_instance, top_drivers
from utils.feature_builder import build_feature_df


def risk_tier(probability: float, threshold: float = THRESHOLD) -> str:
    """Map a churn probability to a risk tier label."""
    for tier, bounds in RISK_TIERS.items():
        if bounds["min"] <= probability < bounds["max"]:
            return tier
    return "High"


def recommendation(tier: str) -> Dict[str, str]:
    return RECOMMENDATIONS[tier]


def predict_and_explain(pipeline, inputs: Dict[str, float], threshold: float) -> Dict:
    """Run a single prediction and produce a full result payload."""
    feature_df = build_feature_df(inputs)
    probability = float(pipeline.predict_proba(feature_df)[0, 1])
    tier = risk_tier(probability, threshold)
    shap_values, base_value = explain_instance(pipeline, feature_df)
    return {
        "probability": probability,
        "tier": tier,
        "tier_label": RISK_TIERS[tier]["label"],
        "recommendation": recommendation(tier),
        "shap_values": shap_values,
        "base_value": base_value,
        "top_drivers": top_drivers(shap_values, top_n=5),
    }

"""SHAP-based explanation of individual predictions.

Uses a TreeExplainer for the gradient-boosting model (no background data
required) so that a single customer prediction can be explained locally.
"""

from typing import Dict, Tuple

import numpy as np
import shap
from sklearn.ensemble import GradientBoostingClassifier

from config.settings import FEATURES


def explain_instance(pipeline, feature_df) -> Tuple[np.ndarray, float]:
    """Return (shap_values, base_value) for the positive (churn) class.

    feature_df is a single-row DataFrame aligned to pipeline features.
    """
    clf = pipeline.named_steps.get("clf") or pipeline.steps[-1][1]
    prep = pipeline.named_steps.get("prep") or pipeline.steps[0][1]

    x_transformed = prep.transform(feature_df)

    if isinstance(clf, GradientBoostingClassifier) or hasattr(clf, "feature_importances_"):
        explainer = shap.TreeExplainer(clf)
        shap_values = explainer.shap_values(x_transformed)
        if isinstance(shap_values, list):
            shap_values = shap_values[1]
        base_value = explainer.expected_value
        if isinstance(base_value, (list, np.ndarray)):
            # Modern SHAP returns expected_value as an ndarray (one element
            # per class, or a single element). NumPy >= 2 refuses float() on
            # ndim >= 1 arrays, so index the positive-class (last) element
            # before converting. Fixed 2026-11-28.
            base_value = float(np.atleast_1d(base_value)[-1])
    else:
        # Linear fallback (e.g. future LogisticRegression swap).
        explainer = shap.LinearExplainer(clf, x_transformed)
        shap_values = explainer.shap_values(x_transformed)
        base_value = explainer.expected_value

    return np.asarray(shap_values)[0], float(base_value)


def top_drivers(shap_values: np.ndarray, top_n: int = 5) -> Dict[str, float]:
    """Return the features contributing most to this prediction (signed)."""
    order = np.argsort(np.abs(shap_values))[::-1][:top_n]
    return {FEATURES[i]: float(shap_values[i]) for i in order}

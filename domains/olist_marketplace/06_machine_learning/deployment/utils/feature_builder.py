"""Build the single-row feature DataFrame the pipeline expects.

Added 2026-11-28 to complete V1: ``utils/predict.py`` imports
``build_feature_df`` from this module, which was missing from the repo.
"""

from typing import Dict

import pandas as pd

from config.settings import FEATURES


def build_feature_df(inputs: Dict[str, float]) -> pd.DataFrame:
    """Return a one-row DataFrame aligned to the 12 pipeline features."""
    row = {f: float(inputs.get(f, 0.0)) for f in FEATURES}
    return pd.DataFrame([row], columns=FEATURES)

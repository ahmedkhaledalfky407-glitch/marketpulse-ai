# Phase 06 - Machine Learning: Olist Marketplace Customer Churn Prediction

This directory delivers the **Sprint 1 + Sprint 2 (Enterprise Enhancement)** machine-learning
deliverable for the Olist Marketplace Intelligence domain: an enterprise-grade, reproducible
**customer churn prediction** notebook built under the **CRISP-ML(Q)** methodology and raised to
consulting-portfolio quality in Sprint 2 (no model retraining was required).

## Scope (Sprint 1)

| Item | Status |
|---|---|
| Business problem | Customer churn prediction (single, approved problem) |
| Notebook | `06_phase06_machine_learning_notebook.ipynb` (37 sections, fully executed) |
| Models | Logistic Regression (baseline family) + Gradient Boosting, baseline-first |
| Explainability | Permutation importance **and** SHAP |
| Artifacts | `artifacts/churn_pipeline.joblib`, `artifacts/metrics_report.json`, `artifacts/model_card.json` |

> **Out of scope for Sprint 1** (pending approval): customer segmentation, sales prediction, fairness
> audit, and production API scaffolding.

## How to Run

```bash
# 1. Install dependencies
pip install -r ../../requirements.txt   # includes shap>=0.42.0

# 2. Execute the notebook end-to-end (regenerates all figures + artifacts)
jupyter nbconvert --to notebook --execute --inplace \
    --ExecutePreprocessor.timeout=600 06_phase06_machine_learning_notebook.ipynb
```

The data is read from:

```
datasets/processed/olist_marketplace/olist_unified_analytical_dataset.csv
```

Artifacts are written to `artifacts/` next to this notebook.

## Notebook Structure (37 sections)

Business framing (Executive Summary → Methodology), Data engineering & labeling, Baseline-first
modeling with **stratified 5-fold CV**, Calibration & learning curves, Threshold optimization by
expected profit, Permutation importance + SHAP, Business value simulation, Model card, Limitations,
Business-question traceability, and a **dynamically generated** validation checklist.

## Key Results (cross-validated, illustrative run)

- Selected model: Gradient Boosting (chosen by PR-AUC).
- Test ROC-AUC ≈ 0.70; PR-AUC ≈ 0.48 vs. churn base rate ≈ 0.27.
- Operating threshold selected by **expected profit**, yielding a positive net retention value under
  conservative recovery assumptions.
- Direct recency/tenure features are **excluded** to avoid label leakage (see Limitations).

## Files

| File | Purpose |
|---|---|
| `06_phase06_machine_learning_notebook.ipynb` | Main deliverable (executed) |
| `artifacts/churn_pipeline.joblib` | Trained, reload-verified scoring pipeline |
| `artifacts/metrics_report.json` | CV + test metrics, business value, threshold |
| `artifacts/model_card.json` | Governance-ready model card |
| `_generate_notebook.py` | Build script for the notebook (reproducibility) |
| `IMPLEMENTATION_STATUS_REPORT.md` | Honest Sprint 1 status |

## Status

**Sprint 1 and Sprint 2 complete and ready for enterprise review. Pending: Phase 06 Quality Gate
(Sprint 3).**

### Sprint 2 additions (notebook §35.1-35.5)
- Candidate Model Comparison table (live from CV/test metrics)
- Experiment Tracking log
- Model Registry entry
- Stakeholder-organized Business Recommendations (§30)
- Documentation Review Summary and Portfolio Readiness Assessment
- Portable data path + documented random seeds for reproducibility

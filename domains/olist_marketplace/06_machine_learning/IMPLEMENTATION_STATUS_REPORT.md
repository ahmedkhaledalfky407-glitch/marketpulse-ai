# Phase 06 - Machine Learning: Implementation Status (Sprints 1, 2 & 3)

## Status: 🟢 PHASE 06 APPROVED WITH MINOR RECOMMENDATIONS (Sprint 3 Quality Gate passed)

This report reflects the **actual** state of the deliverable. It replaces an earlier draft that
incorrectly marked the phase "COMPLETE" with inflated metrics and an inaccurate model description.

## What Was Delivered (Sprint 1)

**✅ Customer Churn Prediction notebook** — `06_phase06_machine_learning_notebook.ipynb`
- 37 required business/technical sections (charter §28), 74 cells, **executed end-to-end** with
  nbconvert (exit code 0, all 29 code cells produce outputs, 11 embedded figures).
- CRISP-ML(Q) methodology; baseline-first; **stratified 5-fold CV** (charter §32).
- Enterprise palette applied (`#2E86AB`, `#A23B72`, `#F18F01`, `#2ECC71`, `#E74C3C`).
- A **dynamically generated** validation checklist (reads executed metrics) reports **ALL CHECKS PASS**.

**✅ Modeling**
- Baseline: `DummyClassifier` (majority class) — catches 0% of churners.
- Candidates: Logistic Regression (class-weighted) and Gradient Boosting.
- Selected model: **Gradient Boosting** (chosen by PR-AUC).
- Business-aligned metrics: ROC-AUC, PR-AUC, recall, precision, F1, Brier (calibration).

**✅ Explainability**
- Permutation importance (global, ROC-AUC drop).
- **SHAP** via the unified `shap.Explainer` API (local attributions). SHAP is in `requirements.txt`.

**✅ Artifacts (in `artifacts/`)**
- `churn_pipeline.joblib` — trained pipeline, **reload-verified** (max proba diff < 1e-9).
- `metrics_report.json` — CV + test metrics, business value, operating threshold.
- `model_card.json` — governance-ready model card.

**✅ Leakage control**
- The churn label is `recency_days > 365`. `recency_days`, `tenure_days`, and `purchase_freq` are
  derived from the customer's last order and therefore **excluded** from features to prevent trivial,
  leaky perfect scores.

## Realistic Results (illustrative executed run)

| Metric | Value |
|---|---|
| Churn base rate | ~0.27 |
| Test ROC-AUC | ~0.70 |
| Test PR-AUC | ~0.48 (vs 0.27 base) |
| Operating threshold | Profit-optimal (~0.45) |
| Net retention value (test simulation) | Positive under conservative assumptions |

These are modest-but-honest first-model results. The model discriminates better than baseline but is
not production-grade; limitations and next steps are documented in the notebook.

## Known Limitations (documented in notebook §33)

- Heuristic label (fixed recency window).
- No temporal/forward validation; features use full purchase history.
- No demographic features (privacy).
- SHAP/permutation show association, not causation.
- Business-value assumptions are illustrative and require a pilot to validate.

## Sprint 2 (Enterprise Enhancement) — COMPLETE

Sprint 2 improved documentation, business storytelling, validation, and governance without retraining
the model (no critical issue warranted it). Delivered:

- Sharper executive summary, business context, KPIs (with targets), and business questions.
- Explicit **feature-selection & leakage-control** rationale and **model/hyperparameter rationale**.
- **Candidate Model Comparison** table (§35.1), **Experiment Tracking** log (§35.2), **Model Registry**
  (§35.3) — all generated live from executed metrics.
- **Stakeholder-organized recommendations** (§30) with evidence, expected impact, and priority.
- **Documentation Review Summary** (§35.4) and **Portfolio Readiness Assessment** (§35.5).
- Portable data-path resolution and documented `random_state=42` seeds.
- Expanded dynamic validation checklist (now 20 items) → **ALL CHECKS PASS**.

## Not Started (Phase 06 backlog / future sprints)

- Customer segmentation model.
- Sales prediction model.
- Fairness/bias audit (Medium recommendation from Quality Gate).
- Production scoring API scaffolding.

## Sprint 3 — Quality Gate (COMPLETE)

Formal enterprise review across business, ML, technical, documentation, and portfolio perspectives.
Result: **APPROVED WITH MINOR RECOMMENDATIONS** (overall score ~8.8/10, no Critical issues). Full
findings in `PHASE06_QUALITY_GATE_REPORT.md`. Key minor recommendations: add a dedicated error-analysis
subsection, run a fairness/bias audit and temporal validation before production, and consider
class-imbalance resampling to lift recall.

## How to Reproduce

```bash
pip install -r ../../requirements.txt
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600 \
    06_phase06_machine_learning_notebook.ipynb
```

## Next Step

Present Sprint 1 deliverables for review. **Do not start Sprint 2 until approved.**

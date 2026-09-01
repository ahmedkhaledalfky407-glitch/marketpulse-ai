# Phase 06 — Machine Learning: Lead Conversion Prediction

This directory contains the reproducible Olist Marketing Funnel conversion model and its governed artifacts.

## Scope

| Item | Implementation |
|---|---|
| Target | `is_converted` (MQL matched to a closed deal) |
| Candidates | DummyClassifier, Logistic Regression, Hist Gradient Boosting |
| Selection rule | Highest mean five-fold cross-validated PR-AUC |
| Selected model | Logistic Regression |
| Feature contract | Nine first-contact fields, including `landing_page_id` |
| Threshold policy | Maximum F1 on out-of-fold training predictions |
| Deployment role | Rank leads for human-reviewed SDR outreach |
| Phase 07 | Reserved; not implemented or modified here |

## Governed Results (v1.1)

| Metric | Held-out result |
|---|---:|
| ROC-AUC | 0.7412 |
| PR-AUC | 0.3119 |
| Brier score | 0.0828 |
| Operating threshold | 0.117440 |
| Precision | 0.1927 |
| Recall | 0.7500 |
| F1 | 0.3066 |
| Flagged for review | 654 of 1,600 |

The threshold is illustrative until SDR workload capacity is approved. It was selected without using test labels. No realised profit, revenue, ROI, or causal uplift is claimed.

## Feature Contract

The serialized training pipeline and deployment API use the same ordered features:

1. `landing_page_id`
2. `origin`
3. `contact_year`
4. `contact_month`
5. `contact_quarter`
6. `contact_dayofweek`
7. `contact_weekend`
8. `channel_name`
9. `has_declared_revenue`

Post-outcome and identifier fields such as `seller_id`, `sdr_id`, `won_date`, `mql_id`, and `first_contact_date` are excluded from scoring payloads.

## Run

```bash
python run_pipeline.py
```

The runner reads `datasets/processed/processed/marketing_funnel/mql_unified_analytical_dataset.csv`, trains and selects the model, reload-verifies the artifact, and writes outputs to `artifacts/`.

## Main Files

| File | Purpose |
|---|---|
| `06_phase06_machine_learning_notebook.ipynb` | Reconciled academic analysis notebook |
| `run_pipeline.py` | Single governed training and artifact-publication path |
| `artifacts/conversion_pipeline.joblib` | Reload-verified scoring pipeline |
| `artifacts/metrics_report.json` | CV, test, threshold, and classification evidence |
| `artifacts/model_card.json` | Intended use, contract, limitations, and governance |
| `IMPLEMENTATION_STATUS_REPORT.md` | Current implementation status |

## Generated Charts

`model_comparison.png`, `roc_pr_curves.png`, `threshold_optimisation.png`, `final_evaluation.png`, `feature_importance.png`, and `business_impact.png` reflect the governed v1.1 results. The last chart reports review workload and held-out performance, not financial return.

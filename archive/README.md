# Archive

This directory holds **superseded or de-scoped** work that is no longer part of the active
portfolio. It is preserved for traceability and to document key engineering decisions — nothing
here is required to run the project.

| Folder | What it is | Why archived |
|--------|-----------|--------------|
| `integration/` | Early cross-domain integration, executive-reporting and final-business-report experiments (`cross_domain_analysis/`, `executive_reporting/`, `final_business_report/`). | Superseded by the per-domain CRISP-DM analytics and, ultimately, by the Olist customer-churn deployment, which became the single flagship deliverable. |
| `power_bi/` | Exploratory Power BI / semantic-model planning (`assets/`, `dashboards/`, `reports/`, `semantic_model/`) and its README. | The Power BI / BI-semantic workstream was de-scoped in favour of the Python + React/FastAPI analytics stack. Retained as a record of the evaluation. |
| `obsolete_notebooks/` | `Instacart_EDA.ipynb` — an exploratory notebook with no corresponding domain implementation. | Instacart remains an exploratory dataset only; the notebook is kept here rather than at repo root. |
| `obsolete_scripts/` | `implementation_scripts_fixed.py` — a duplicate of `shared/utilities/implementation_scripts.py`. | Consolidated into `shared/utilities/`; the duplicate is preserved to avoid losing any divergent logic. |

---

## Decision Log (summary)

- **Single flagship over breadth** — effort was concentrated on the Olist churn predictor and its
  two deployments rather than maintaining parallel integration/executive-reporting streams.
- **Python/React stack over Power BI** — keeps the whole pipeline in code (reproducible, reviewable,
  deployable) instead of a closed BI tool.
- **Exploratory datasets stay exploratory** — Instacart and (partially) Amazon reviews are analysis
  sandboxes, not full production domains.

*Archived during the Repository Publication Preparation sprint — July 2026.*

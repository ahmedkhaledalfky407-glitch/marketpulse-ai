# MarketPulse

<p align="center">
  <img src="assets/logo.svg" alt="MarketPulse logo" width="520" />
</p>

> **MarketPulse: Turning E-Commerce Data into Smarter Business Decisions**

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.13-3776AB.svg)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-19-61DAFB.svg)](https://react.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688.svg)](https://fastapi.tiangolo.com/)
[![Status](https://img.shields.io/badge/status-RC%20v2.0-blue.svg)](domains/olist_marketplace/06_machine_learning/deployment_v2/README.md)

> MarketPulse is an **enterprise analytics and intelligence ecosystem** that demonstrates how modern
> e-commerce businesses can transform data into insights and smarter business decisions — following
> the journey **DATA → ANALYTICS → AI → BUSINESS INTELLIGENCE → INSIGHT → DECISION → BUSINESS VALUE**.
> Its flagship deliverable is a production-style **customer-churn prediction system for the Olist
> marketplace**, wrapped in enterprise-grade governance, multi-domain analytics (Olist, marketing
> funnel, Amazon reviews, Instacart), and two deployable web applications.

---

## Executive Summary

This repository demonstrates a complete, auditable enterprise analytics workflow — from raw
e-commerce data through CRISP-DM analysis to a deployed machine-learning service — organized as four
**independent business domains**. The flagship deliverable is a **customer-churn predictor**
(12 behavioral features, Gradient Boosting) served by both a quick Streamlit prototype and a React 19
/ FastAPI application, with cloud-deployment configuration ready for Render (backend) and Vercel
(frontend). Everything is documented to enterprise standards: project charter, governance,
methodology, KPI definitions, and a model card.

---

## Key Features

- **Flagship churn model** — full CRISP-ML(Q) pipeline with a documented model card, metrics report,
  and business-value analysis (`domains/olist_marketplace/06_machine_learning/`).
- **Two working deployments**
  - **V1 — Streamlit** (`deployment/`): single-command local prototype.
  - **V2 — React 19 + FastAPI** (`deployment_v2/`): production-style SPA + REST API, currently at
    **Release Candidate v2.0**.
- **Cloud-ready** — `render.yaml` + `runtime.txt` (backend) and `vercel.json` (frontend) configured
  for one-command publish to Render and Vercel.
- **Multi-domain analytics** — Olist marketplace (Phases 01–06 ✅, Phase 07 BI 🔄 rebuild), Olist
  marketing funnel (01–05 ✅), Amazon reviews (01–04 ✅), and Instacart (Phases 01–04 🔄 official
  rebuild).
- **Enterprise documentation** — charter, governance/risk register, CRISP-DM methodology, KPI
  definitions, RACI, and stakeholder analysis under `docs/`.
- **Reproducible by design** — trained model artifacts are committed; datasets are downloaded via
  documented links (kept out of Git to stay within size limits).

---

## Repository Structure

```
enterprise-ecommerce-analytics/
├── datasets/                 # CSV data — git-ignored; download + processed outputs
│   └── README.md             # sources, licenses, setup instructions
├── domains/                  # per-domain CRISP-DM analytics
│   ├── olist_marketplace/    # ⭐ flagship: churn ML + deployments
│   │   ├── 01_business_understanding/ … 06_machine_learning/
│   │   ├── deployment/       # V1 — Streamlit app
│   │   └── deployment_v2/     # V2 — React 19 + FastAPI
│   ├── olist_marketing_funnel/
│   ├── amazon_reviews_analytics/
│   └── instacart/            # 🔄 Phase 01–04 official rebuild (in progress)
├── docs/                     # charter, methodology, governance, reports
├── shared/                   # notebook templates + shared Python utilities
├── archive/                  # superseded work (integration, power_bi) — see archive/README.md
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Quick Start

### Prerequisites
- Python **3.13**
- Node.js **18+** (only for the V2 frontend)
- Git

### 1. Clone & environment
```bash
git clone <repo-url> && cd enterprise-ecommerce-analytics
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Datasets
Large CSVs are intentionally **not** in Git. Follow [`datasets/README.md`](datasets/README.md) to
download each source (Olist, marketing funnel, Amazon reviews, Instacart) and run the domain
notebooks to produce the processed analytical tables.

### 3. Run the notebooks
Open any `domains/<domain>/0*/` Jupyter notebook and run top-to-bottom to reproduce the analysis and
the churn model.

### 4. Run the applications
```bash
# V1 — Streamlit (Olist churn prototype)
streamlit run domains/olist_marketplace/06_machine_learning/deployment/app.py

# V2 — React 19 + FastAPI (from the V2 folder)
cd domains/olist_marketplace/06_machine_learning/deployment_v2/backend && uvicorn app.main:app --reload
cd domains/olist_marketplace/06_machine_learning/deployment_v2/frontend && npm install && npm run dev
```
See [`domains/olist_marketplace/06_machine_learning/deployment_v2/README.md`](domains/olist_marketplace/06_machine_learning/deployment_v2/README.md)
for full V2 setup, API contract, and components.

---

## Flagship: Olist Customer Churn Predictor

A churn model that scores each Olist customer and assigns a **Low / Medium / High** risk tier so
retention budget can be spent where it pays off.

| Property | Value |
|----------|-------|
| Algorithm | Gradient Boosting (selected over Logistic Regression via CV) |
| Features | 12 customer-behavioral signals (orders, spend, freight, reviews, late-delivery rate, …) |
| Label | `recency_days > 365` (lapsed buyer); churn rate ≈ **27.2%** |
| Operating threshold | **0.45** (profit-optimized) |
| Test ROC-AUC | **0.702** |
| Test PR-AUC | **0.483** |
| Precision (churn) @ 0.45 | **0.968** |
| Recall (churn) @ 0.45 | **0.052** |

> **Honest assessment.** At the profit-optimized threshold the model is *high-precision / low-recall*:
> when it flags a churner it is right ~97% of the time, but it only catches ~5% of all churners.
> That is a deliberate business trade-off (minimize wasted retention spend), not a defect — but it is
> the clearest improvement area. The model card documents these limitations, ethical considerations,
> and expected concept drift.

**Business value (illustrative):** targeting the 467 highest-risk customers at R$15/contact, with a
20% recovery assumption and R$120 CLV, yields an estimated **net R$ 2,331**.

**Outputs (committed to Git):**
- `artifacts/churn_pipeline.joblib` — trained pipeline
- `artifacts/model_card.json` — provenance, ethics, limitations
- `artifacts/metrics_report.json` — CV + test metrics & business-value calc

---

## Domains & Analyses

| Domain | Status | Highlights |
|--------|--------|-----------|
| **olist_marketplace** | ⭐ Phases 01–06 ✅ · Phase 07 🔄 rebuild | Full CRISP-DM, churn model, V1 + V2 deployments — **primary enterprise BI implementation** |
| **olist_marketing_funnel** | Phases 01–05 ✅ | Lead-to-deal funnel analysis |
| **amazon_reviews_analytics** | Phases 01–04 ✅ | Review sentiment / rating analytics |
| **instacart** | 🔄 Phase 01–04 rebuild | Customer & merchandising analytics — official rebuild in progress (current: Phase 01 Business Understanding) |

---

## Deployment

### Local
- **V1 (Streamlit)** — fully runnable with `streamlit run` (see above).
- **V2 (React 19 + FastAPI)** — fully runnable locally; see
  [`deployment_v2/README.md`](domains/olist_marketplace/06_machine_learning/deployment_v2/README.md).
  Status: **Release Candidate v2.0** (frozen pending live-deployment validation).

### Cloud (Render + Vercel) — configuration complete, **not yet live-published**
- Backend → **Render**: `render.yaml` (web service, build + start) + `runtime.txt` (Python 3.13).
- Frontend → **Vercel**: `vercel.json` (SPA rewrites) with `VITE_API_BASE_URL`.
- Configuration was validated for production parity locally; **live publication is pending account
  provisioning**. The repository is publish-ready.

---

## Documentation

All planning and governance material lives in [`docs/`](docs/):

- [`docs/README.md`](docs/README.md) — documentation index
- `docs/proposal/` — executive charter & project proposal
- `docs/methodology/` — CRISP-DM guide, business questions, KPI definitions, RACI, quality framework
- `docs/governance/` — risk register, data governance, enterprise standards, assumptions log
- `docs/reports/` — phase summaries, deliverables checklist, executive PDF report
- `docs/references/` — portfolio standards, repository strategy, scalability notes

---

## Model Artifacts & Reproducibility

- **Model artifacts are committed** (`*.joblib`, `model_card.json`, `metrics_report.json`) so the
  deployments run without retraining.
- **Datasets are not committed** — they are large and licensed; download via
  [`datasets/README.md`](datasets/README.md) and regenerate processed tables with the notebooks.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Data / ML | Python 3.13, pandas, scikit-learn, joblib, Jupyter |
| V1 app | Streamlit |
| V2 backend | FastAPI, Pydantic, scikit-learn |
| V2 frontend | React 19, Vite, TypeScript |
| Cloud | Render (backend), Vercel (frontend) |
| Docs | Markdown, enterprise templates |

---

## Project Status & Roadmap

- [x] CRISP-DM analytics across Olist marketplace, marketing funnel, and Amazon reviews
- [x] Olist churn model + model card + metrics report
- [x] V1 Streamlit deployment (runnable)
- [x] V2 React 19 + FastAPI deployment — **RC v2.0**
- [x] Cloud deployment configuration (Render + Vercel)
- [ ] **Instacart Phase 01–04 official rebuild** — Phase 01 (Business Understanding) active
- [ ] **Olist Phase 07 Enterprise BI rebuild** — sprint roadmap 07.0–07.7 approved
- [ ] Live cloud publication (pending account provisioning)
- [ ] Churn-model recall improvement (rebalancing / threshold tuning)

---

## Archived Work

Superseded and de-scoped material (early integration/executive-reporting experiments and the Power BI
planning) is preserved in [`archive/`](archive/README.md) with full rationale.

---

## License & Acknowledgements

- **License:** MIT — see [`LICENSE`](LICENSE).
- **Data:** Olist, Olist Marketing Funnel, Amazon Fine Food Reviews (Stanford SNAP), and Instacart
  datasets are used under their respective providers' terms; see [`datasets/README.md`](datasets/README.md).
- Built as an enterprise analytics capstone; model and code are provided for education and portfolio use.

---

*Last updated: August 2026.*

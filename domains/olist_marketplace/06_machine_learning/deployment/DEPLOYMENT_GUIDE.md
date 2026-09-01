# Deployment Guide — Olist Churn Predictor (Streamlit)

**Domain:** Olist Marketplace Intelligence
**Phase:** Deployment Demo (Sprint 3 — Business Polish & Portfolio Packaging)
**Standard:** Streamlit + joblib + Python (local enterprise demo; no cloud/Docker/CI-CD)

This guide explains how to run, understand, and extend the Olist Churn Predictor
demonstration built on the approved Phase 06 churn model.

---

## 1. Application Overview

The Olist Churn Predictor is a local Streamlit application that lets business users
consume a pre-trained customer churn model without writing code. It presents
plain-language outputs (risk tier, business interpretation, SHAP drivers, recommended
action, and expected impact) rather than raw model scores.

| Page | Purpose |
|------|---------|
| **Home** | App introduction, model/threshold/ROC-AUC KPIs, navigation. |
| **🛒 Churn Prediction** | Manual customer scoring form → 6-step explanation + session history. |
| **📊 Business Dashboard** | Live session risk portfolio (counts, distribution, avg probability, est. retention value). |
| **🧠 Model Insights** | Model card, evaluation metrics, features, limitations, ethics. |
| **ℹ️ About Project** | Methodology, dataset, intended audience. |

The model artifact is **loaded read-only** and is never retrained or modified by the app.

---

## 2. Folder Structure

```
deployment/
├── app.py                      # Home page + app shell
├── pages/
│   ├── 01_Churn_Prediction.py  # Scoring form + 6-step business explanation + history
│   ├── 02_Business_Dashboard.py # Session risk portfolio KPIs
│   ├── 03_Model_Insights.py     # Governance & evaluation
│   └── 04_About_Project.py      # Methodology & dataset
├── config/
│   └── settings.py             # Single source of truth (palette, 12 features, threshold, tiers)
├── utils/
│   ├── load_model.py           # Cached artifact loading + logging
│   ├── feature_builder.py      # Feature DataFrame + input validation
│   ├── explain.py              # SHAP TreeExplainer explanations
│   └── predict.py              # Prediction orchestration
├── components/
│   ├── ui.py                   # KPI cards, badges, banners, footer, page header
│   └── charts.py               # SHAP driver + risk distribution charts
├── assets/
│   ├── style.css               # Enterprise palette styling
│   └── screenshots/            # GitHub portfolio images (Home, Prediction, Dashboard, Insights, About)
├── artifacts/                  # Read-only copies of Phase 06 artifacts
│   ├── churn_pipeline.joblib
│   ├── model_card.json
│   └── metrics_report.json
├── logs/                       # Runtime logs (app.log)
├── 01_DEPLOYMENT_ARCHITECTURE.md … 07_ARCHITECTURE_DIAGRAM.*   # Sprint 1 planning
├── 08_VALIDATION_REPORT.md     # Sprint 2 build/validation evidence
├── 09_FINAL_VALIDATION_REPORT.md # Sprint 3 final validation
└── README.md
```

---

## 3. How to Run

```powershell
# 1. (Optional) create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. install dependencies
pip install -r ..\..\..\requirements.txt   # repo root requirements (includes streamlit)

# 3. run the app
cd domains/olist_marketplace/06_machine_learning/deployment
python -m streamlit run app.py
```

Then open the printed Local URL (default `http://localhost:8501`) in a browser.

**Notes**
- Predictions are made on a **single manual form entry**; no live data connection.
- Prediction history is kept **only for the active browser session** (`st.session_state`);
  it is not written to disk and is cleared when the session ends.

---

## 4. Dependencies

Defined in the repository root `requirements.txt` (key entries):

| Package | Use |
|---------|-----|
| `streamlit>=1.30.0` | Web application framework |
| `scikit-learn>=1.3.0` | Model pipeline (preprocessing + Gradient Boosting) |
| `joblib` | Model artifact serialization |
| `shap>=0.42.0` | Local feature-attribution explanations |
| `pandas`, `numpy` | Data handling |
| `matplotlib` | Chart rendering |

Python 3.13 was used for development.

---

## 5. Screenshots

![Home](assets/screenshots/home.png)
![Churn Prediction](assets/screenshots/prediction.png)
![Business Dashboard](assets/screenshots/dashboard.png)
![Model Insights](assets/screenshots/insights.png)
![About Project](assets/screenshots/about.png)

---

## 6. Known Limitations

- **Local demo only.** No authentication, persistence, API, database, Docker, or cloud
  deployment. Not intended for production customer decisions.
- **Model scope.** Uses the Phase 06 Gradient Boosting model with 12 leakage-controlled
  features and a fixed profit-optimal threshold of **0.45**. Recency, tenure, and
  purchase-frequency features were intentionally excluded to prevent target leakage.
- **Modest discrimination.** Test ROC-AUC ≈ 0.70, PR-AUC ≈ 0.48 vs a 0.27 base rate.
  The model is a decision-support aid, not a precise classifier.
- **Session-only history.** Predictions are not stored between sessions.
- **Illustrative business value.** "Estimated Retention Opportunities" applies documented
  Phase 06 assumptions (recovery rate 20% × recovered CLV R$ 120 − contact cost R$ 15) and
  is a demonstration estimate, not a financial forecast.
- **Manual entry.** The demo scores one customer at a time via the form; batch scoring is
  out of scope for this sprint.

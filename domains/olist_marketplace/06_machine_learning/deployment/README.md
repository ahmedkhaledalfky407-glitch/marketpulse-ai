# Deployment Demo — Olist Churn Predictor (Streamlit)

**Domain:** Olist Marketplace Intelligence
**Standard:** Streamlit + joblib + Python (local enterprise demo; no cloud/Docker/CI-CD)
**Status:** 🟢 Sprint 1 (planning) complete · 🟢 Sprint 2 (implementation) complete & validated · 🟢 Sprint 3 (polish & packaging) complete · ⚪ Sprint 4 (final testing & release) pending

This folder contains a lightweight Streamlit application that lets business users
consume the approved Phase 06 churn-prediction model. Sprint 1 produced the planning
artifacts; Sprint 2 implemented the application code below.

## Planning deliverables (Sprint 1)
1. `01_DEPLOYMENT_ARCHITECTURE.md` — solution architecture & component responsibilities
2. `02_APPLICATION_SPECIFICATION.md` — pages, features, and behavior spec
3. `03_USER_WORKFLOW.md` — end-to-end user journey
4. `04_FOLDER_STRUCTURE.md` — planned repo layout
5. `05_UI_WIREFRAME.md` — ASCII wireframes (executive style)
6. `06_DEPLOYMENT_READINESS_REPORT.md` — readiness & gap analysis
7. `07_ARCHITECTURE_DIAGRAM.md` (+ `07_ARCHITECTURE_DIAGRAM.puml`) — PlantUML / Mermaid diagrams

## Implementation deliverables (Sprint 2)
- `app.py` + `pages/` — Home, Churn Prediction, Business Dashboard, Model Insights, About
- `config/`, `utils/`, `components/`, `assets/`, `artifacts/` (read-only copies), `logs/`
- `08_VALIDATION_REPORT.md` — build & validation evidence

## Portfolio deliverables (Sprint 3)
- `DEPLOYMENT_GUIDE.md` — overview, folder structure, how to run, dependencies, screenshots, limitations
- `assets/screenshots/` — `home.png`, `prediction.png`, `dashboard.png`, `insights.png`, `about.png`
- `09_FINAL_VALIDATION_REPORT.md` — final testing checklist & validation evidence

## Reused Phase 06 outputs (read-only)
The Phase 06 artifacts are loaded, never modified or retrained. Copies live in
`deployment/artifacts/`; the authoritative sources remain in `../artifacts/`.
- `artifacts/churn_pipeline.joblib` — trained, reload-verified pipeline (preprocessing + Gradient Boosting)
- `artifacts/model_card.json` — registry entry (v1.1-sprint2, 12 features)
- `artifacts/metrics_report.json` — CV/test metrics, profit-optimal threshold (0.45)
- `../06_phase06_machine_learning_notebook.ipynb` — methodology, SHAP, business recommendations

## Design principles
- **Business-first:** plain-language outputs (risk tier, drivers, recommended action), not raw scores.
- **Governed:** the model artifact is loaded, never modified or retrained.
- **Reproducible:** `utils/` isolates model loading, feature building, and explanation.
- **Enterprise palette:** `#2E86AB` (primary), `#A23B72`, `#F18F01`, `#2ECC71`, `#E74C3C`, `#1F3A5F`.

## Verified local run (2026-11-28)

```bash
pip install streamlit scikit-learn shap joblib pandas numpy
cd deployment
streamlit run app.py --server.port 8501   # http://localhost:8501
```

Verified end-to-end (Streamlit AppTest + live server, HTTP 200): Home and all
four pages run with zero exceptions; clicking "Assess churn risk" with the
default inputs returns probability 13.7% (Low Risk) with SHAP top drivers —
identical to the V2 API result for the same inputs. Note: `utils/explain.py`
was fixed for SHAP >= 0.44 / NumPy >= 2 (`expected_value` ndarray conversion).

## UI polish (2026-11-28, visual only)
Design-token stylesheet (`assets/style.css`, injected by every page) and
class-based components in `components/ui.py`: navy header band, KPI cards
with accent rules and tabular numbers, a segmented risk gauge (Low/Medium/
High bands + 0.45 threshold tick + probability marker) with tier badge on
the prediction result, diverging SHAP driver bars around a zero line,
a stacked tier-mix bar on the dashboard, and labelled metric bars on
Model Insights. No prediction logic changed; re-verified end-to-end
(AppTest: all pages zero exceptions, predict click -> 13.7% Low Risk).

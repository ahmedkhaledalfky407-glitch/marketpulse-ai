---
title: MarketPulse — Olist Churn Predictor (V2)
emoji: 📊
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
license: mit
---

# Deployment V2 — Enterprise Web Application (React 19 + FastAPI)

**Domain:** Olist Marketplace Intelligence
**Initiative:** Re-platform the V1 Streamlit churn demo into an enterprise React 19 + FastAPI web app.
**Charter alignment:** implements the post-capstone enhancement *"Model deployment (FastAPI + Docker)"* (PROJECT_CHARTER §39).
**Status:** 🟢 Sprint 1 (Architecture) complete · 🟢 Sprint 2 (FastAPI backend) complete & validated · 🟢 Sprint 3 (React frontend) complete & validated · 🟢 **Sprint 4 (Integration, E2E & Certification) complete — Release Candidate v2.0 APPROVED**.

Sprint 1 contains architecture-only deliverables. Sprint 2 implemented and validated the
full FastAPI backend in `backend/`. Sprint 3 implemented and validated the React 19 frontend
in `frontend/`. Sprint 4 validated the integrated system end-to-end and produced the certification
package below. **No code was changed in Sprint 4 — validation/QA only.**

## Sprint 1 deliverables
1. `01_ENTERPRISE_ARCHITECTURE.md` — layering, principles, technology decisions, reused assets.
2. `02_BACKEND_DESIGN.md` — FastAPI folder structure, service responsibilities, reuse traceability.
3. `03_FRONTEND_DESIGN.md` — React/Vite/Tailwind/Shadcn structure, pages, state management.
4. `04_API_SPECIFICATION.md` — REST endpoints + Pydantic/JSON schemas for `/predict`, `/model-info`, `/metrics`, `/health`, `/version`.
5. `05_FOLDER_STRUCTURE.md` — consolidated `backend/` + `frontend/` layout and conventions.
6. `06_COMPONENT_MAP.md` — reusable components and their API bindings (V1 → V2 map).
7. `07_ARCHITECTURE_DIAGRAMS.md` — System, Component, Request Flow, Deployment, Migration (Mermaid).
8. `08_MIGRATION_PLAN.md` — how Streamlit → FastAPI → React reuses the model with zero behavior change.
9. `09_IMPLEMENTATION_ROADMAP.md` — proposed Sprints 2–5 and exit criteria.

## Core principle
ML logic lives **only** in the backend. The frontend renders API responses; it never predicts.
The existing Phase 06 pipeline (`churn_pipeline.joblib`), its 12 features, the 0.45 threshold, and the
SHAP method are reused unchanged. No retraining, no Phase 06 changes.

## Reused artifacts (read-only)
- `../artifacts/churn_pipeline.joblib`
- `../artifacts/model_card.json`
- `../artifacts/metrics_report.json`

## Sprint 2 deliverables (implemented)
- `backend/` — FastAPI app (api/routers, core, services, schemas, models, utils, middleware, dependencies, main.py).
- `backend/artifacts/` — read-only copies of Phase 06 artifacts.
- `backend/tests/` — 16 passing tests (API + service parity + feature validation).
- `backend/10_BACKEND_VALIDATION_REPORT.md` — validation results (16/16 pass, live boot 200s, V1 parity confirmed).
- `backend/README.md` — run/test/API docs.

## Sprint 3 deliverables (implemented)
- `frontend/` — React 19 SPA (Vite + TS + Tailwind + Shadcn UI): app shell, 5 pages, charts, forms, API client, hooks, context.
- `frontend/src/components/ui/` — Shadcn primitives (button, card, badge, input, select, dialog, table, skeleton, separator, tooltip, scroll-area, sonner).
- `frontend/README.md` — run/connect/CORS docs.
- `screenshots/` — 6 UI screenshots (Dashboard empty/populated, Prediction, Model Insights, Business Analytics, About).
- `11_FRONTEND_VALIDATION_REPORT.md` — build + in-browser validation (0 TS errors, 0 console errors).

## Sprint 4 deliverables (validation & certification)
- `12_END_TO_END_TEST_REPORT.md` — 13/13 Playwright E2E scenarios PASS; live API contract confirmed.
- `13_BUSINESS_ACCEPTANCE_REPORT.md` — CRM/Marketing/Executive/Analyst acceptance (4.5/5 each).
- `14_PERFORMANCE_REVIEW.md` — load 186 ms, predict 263 ms, gzip ≈ 288 KB; optimization tips.
- `15_ACCESSIBILITY_REPORT.md` — landmarks/keyboard/ARIA pass; 1 minor contrast note (4.1:1 vs 4.5:1).
- `16_SECURITY_REVIEW.md` — dual validation, no PII logs, CORS allow-list, clean error exposure.
- `17_DOCUMENTATION_AUDIT.md` — consistent versions/threshold/features; no duplication.
- `18_REPOSITORY_AUDIT.md` — clean tree, licensed, ignore rules correct, no temp files.
- `19_PORTFOLIO_CERTIFICATION_REPORT.md` — 8-dimension scorecard; **Overall Readiness 8.8/10**.
- `20_RELEASE_CANDIDATE_v2.0.md` — RC scope, gate results, known limitations, sign-off.
- `21_FINAL_DEPLOYMENT_CHECKLIST.md` — all quality-gate items checked.
- `screenshots/e2e/` — E2E evidence (01-low, 02-medium, 03-high, 04-invalid, 05-api-error, 06-dashboard-multi) + `e2e-results.json`.

## Release Candidate Summary
Deployment V2 is an enterprise React 19 + FastAPI application for the APPROVED Phase 06 Olist churn
model. The backend owns all ML logic; the frontend renders API responses (never predicts). All
validation gates pass. **Certified Release Candidate v2.0 — approved for pilot/demo use.** Deployment
V2 is frozen at v2.0 unless a new approved change request arrives.

## How to run
- Backend: `cd backend && pip install -r requirements.txt && uvicorn app.main:app --port 8000`
- Frontend: `cd frontend && npm install && npm run dev` (serves on `:5173`; expects `VITE_API_BASE_URL=http://localhost:8000`)
- See `backend/README.md` and `frontend/README.md` for full detail and CORS configuration.

## Verified local run (2026-11-28)
- Backend tests: `cd backend && pytest` → 4 passed.
- Live API: `uvicorn app.main:app --port 8000` → `/health` ok; `POST /predict`
  with the V1 default inputs returns probability 0.13711849 (Low) — identical
  to V1 Streamlit for the same inputs; invalid payloads return HTTP 422.
- Frontend: `npm install && npm run build` succeeds (requires
  `src/vite-env.d.ts`, added 2026-11-28); `npx vite preview --port 5173`
  serves the built app, and CORS preflight from `http://localhost:5173` is
  accepted by the backend.

## Hugging Face Spaces deployment (prepared 2026-11-28, not yet live)
Single-service Docker packaging for Spaces (chosen as a faster alternative
to Streamlit Cloud): `Dockerfile` builds the frontend and serves it together
with the FastAPI API on port **7860** via `backend/app/hf.py`
(same-origin, `frontend/.env.production`). Locally verified end-to-end
(built frontend served, `/health` 200, real `/predict` 0.13711849 = V1
parity, startup ~3s warm). Full file list, measurements and the one
remaining account step are in `HF_SPACES.md`.

## UI polish (2026-11-28, visual only)
Token-based redesign of `frontend/src/styles.css` + `App.tsx`: navy header
band with API status pill, pill tabs, two-column predict layout, result
hero with the same segmented risk gauge and tier badge as V1, diverging
SHAP driver bars, dashboard stat tiles + tier-mix bar, and metric bars on
Model Insights. Frontend still never predicts (API-only). Re-verified:
pytest 4 passed, live /predict unchanged (0.13711849), build + preview OK.

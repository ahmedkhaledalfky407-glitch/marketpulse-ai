# Cloud Deployment v1.0 — Enterprise Hosting Architecture

**New workstream** separate from Deployment V2 (frozen at Release v2.0). This workstream publishes the
approved React 19 + FastAPI churn predictor online via managed PaaS.

**Status:** 🟢 Sprint 1 (Planning) **COMPLETE** · 🟢 Sprint 2 (Backend → Render) **COMPLETE (deployment-ready, validated)** · 🟢 Sprint 3 (Frontend → Vercel) **COMPLETE (deployment-ready, validated)** · 🟡 Sprint 4 (Production Integration & E2E Cloud Validation) pending approval.

Sprints 2 & 3 authored the Render/Vercel config and validated both tiers in **production-identical
local runs** (backend + real-browser frontend). Live public services require your GitHub repo + Render/Vercel
accounts (none in this sandbox) — go-live steps are in the respective reports.

## Charter alignment
Realizes PROJECT_CHARTER §830 *"Model deployment (FastAPI + Docker)"* (High-priority MLOps showcase)
using managed PaaS (Render + Vercel) instead of self-hosted Docker — zero budget, lower friction.
Supersedes the earlier "local development only" constraint (PROJECT_CONTEXT §342) for this authorized
post-capstone showcase.

## Hosting strategy
| Layer | Platform | Tier |
|-------|----------|------|
| Source control | GitHub | Free |
| Backend API | Render (Web Service) | Free |
| Frontend SPA | Vercel | Free |
| Model artifacts | `backend/artifacts/` (read-only) | — |
| Transport | HTTPS only | — |

No Docker, no database, no authentication (per Sprint-1 scope).

## Sprint 1 deliverables
1. `01_CLOUD_ARCHITECTURE.md` — components, request flow, design principles.
2. `02_DEPLOYMENT_WORKFLOW.md` — GitHub → Render + Vercel CI/CD, deploy sequence.
3. `03_ENVIRONMENT_CONFIGURATION.md` — every variable, defaults, prod values (incl. brief↔code naming reconciliation).
4. `04_REPOSITORY_DEPLOYMENT_GUIDE.md` — deployment roots, artifact integrity, GitHub strategy.
5. `05_VERSIONING_STRATEGY.md` — deploy/app/api/model/doc versions + consistency rules.
6. `06_DEPLOYMENT_RISK_ASSESSMENT.md` — 10 risks + mitigations.
7. `07_SPRINT1_VALIDATION_REPORT.md` — checklist, findings, exit criteria.

## Sprint 2 deliverables (Backend → Render)
- **Config:** `deployment_v2/backend/render.yaml` + `deployment_v2/backend/runtime.txt` (Python 3.13).
- `BACKEND_DEPLOYMENT_REPORT.md` — config, startup, API, parity, logging, go-live steps.
- `API_VALIDATION_REPORT.md` — 10 endpoint checks + CORS + parity evidence.
- `PERFORMANCE_REPORT.md` — startup 3.3 s, predict ~23 ms (server-side), free-tier notes.
- `RENDER_CONFIGURATION.md` — render.yaml reference, env vars, troubleshooting.

## Sprint 3 deliverables (Frontend → Vercel)
- **Config:** `deployment_v2/frontend/vercel.json` (SPA rewrites + Vite preset).
- `FRONTEND_DEPLOYMENT_REPORT.md` — build, browser validation, go-live steps.
- `VERCEL_CONFIGURATION.md` — vercel.json reference, env vars, troubleshooting.
- `FRONTEND_VALIDATION_REPORT.md` — Chromium + Firefox results (0 console errors, 0 failed requests, responsive).

## Key planning decisions
- **Env-var names:** use the *implemented* names — `CHURN_LOG_LEVEL`, `CHURN_ARTIFACTS_DIR`,
  `CHURN_CORS_ORIGINS` (backend) and `VITE_API_BASE_URL` (frontend). The brief's `LOG_LEVEL`,
  `MODEL_PATH`, `VITE_API_URL` are conceptual and were reconciled; **no code change required**.
- **Port:** Render injects `PORT`; start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
- **CORS:** `CHURN_CORS_ORIGINS` must be set to the Vercel URL in production.
- **Artifacts:** `backend/artifacts/` (3 files) must be Git-tracked so Render loads the model.

## Next step
Await approval, then begin **Sprint 4 (Production Integration & End-to-End Cloud Validation)** — publish
both services (or validate the deployed URLs), confirm Vercel→Render connectivity end-to-end, and run the
full cloud E2E (all pages, prediction, SHAP, error states) against the live public URLs.

## Constraints (Sprint 1 honored)
No deployment · no ML/backend/frontend logic change · no Docker/DB/auth · remained within Sprint 1.

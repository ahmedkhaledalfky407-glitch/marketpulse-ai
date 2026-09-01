# Instacart Production Deployment

This directory is the first production foundation for the Instacart recommendation system.

## Current slice

- FastAPI service with `/health`, `/model/info`, and `/recommend` endpoints.
- Startup-loaded, feature-contract-checked hybrid ranker.
- Reorder, discovery, and cross-sell request types.
- Candidate-count protection and degraded health reporting when the artifact is unavailable.
- Dockerfile and API tests.
- A dependency-free browser UI in `frontend/` for local recommendation testing.
- The UI can now call the prepared customer snapshot directly; manual feature JSON remains available for model diagnostics.
- New customers are supported through `/new-customer/recommendations`, using a popularity-based cold-start fallback until purchase history exists.
- Render Blueprint configuration in `render.yaml`, based on the repository's validated deployment pattern.

The service expects the validated artifact at `07_recommendation_system/hybrid_ranker.pkl` by default. In a container, mount the model directory or set `MODEL_PATH` to an absolute path. The artifact was produced with scikit-learn 1.9.0; the runtime pins that version to prevent silent incompatibility.

The missing historical tables were regenerated from the public Instacart prior-order export using `prepare_missing_data.py`. They now exist under `03_data_preparation/data/`, and the serving layer automatically prefers `prepared_order_products_prior.parquet` when available.

For Render, create a Blueprint from `render.yaml`, then set `CORS_ORIGINS` to the deployed console URL. The model artifact must be included in the connected repository or copied to managed object storage; Render deployment has not been published from this workspace.

## Local run

```powershell
Set-Location .\domains\instacart\09_deployment\backend
python -m pip install -r requirements.txt
$env:PYTHONPATH = "."
python -m uvicorn app.main:app --reload --port 8080
```

Run tests with:

```powershell
$env:PYTHONPATH = "."
python -m pytest -q
```

Serve the local UI from another terminal:

```powershell
Set-Location .\domains\instacart\09_deployment\frontend
python -m http.server 5173
```

Then open `http://127.0.0.1:5173`. The API must be running on port 8080.

Run the repeatable end-to-end smoke test from the repository root:

```powershell
Set-Location .\domains\instacart\09_deployment
.\smoke_test.ps1 -ApiUrl http://127.0.0.1:8086 -UiOrigin http://127.0.0.1:5174
```

This verifies model readiness, browser CORS, and a complete 19-feature recommendation request. It uses real product IDs from the prepared Instacart catalog; the feature vector is a controlled test fixture, not a claim that the API is already connected to a live customer database.

## Next production increments

1. Add PostgreSQL-backed event and recommendation logging.
2. Add Redis caching and batch recommendation jobs.
3. Add authentication, rate limiting, structured logs, metrics, and tracing.
4. Add React client, CI/CD, staging, canary rollout, and A/B assignment.
5. Add retraining, model registry, drift checks, backup, and disaster recovery.

"""Hugging Face Spaces entrypoint — single-service wrapper (addition only).

Imports the unchanged V2 FastAPI app from ``app.main`` and, when a built
frontend is present, serves it from the same origin/port as the API via
``StaticFiles``. This is what the Space's Dockerfile runs:

    uvicorn app.hf:app --host 0.0.0.0 --port 7860

The frontend is built with ``VITE_API_BASE_URL=`` (see
``frontend/.env.production``), so its fetches are relative (``/health``,
``/predict``, ...) and hit this same service — no CORS, no second host.

Static directory resolution (first existing wins):
  1. ``$FRONTEND_DIST`` environment variable (set by the Dockerfile),
  2. ``<repo>/frontend_dist`` (Docker layout: sibling of ``backend/``),
  3. ``backend/static``,
  4. ``frontend/dist`` (local ``npm run build`` next to the backend).

API routes registered in ``app.main`` are matched before the static mount,
so ``/health``, ``/version``, ``/model-info``, ``/metrics`` and ``/predict``
keep working exactly as before. The React app uses state-based tabs (no
URL router), so serving ``index.html`` + assets is sufficient.
"""

import os
from pathlib import Path

from fastapi.staticfiles import StaticFiles

from app.main import app  # noqa: F401  (re-exported for uvicorn)

_BACKEND_DIR = Path(__file__).resolve().parent.parent  # backend/
_CANDIDATES = [
    Path(os.environ["FRONTEND_DIST"]) if os.environ.get("FRONTEND_DIST") else None,
    _BACKEND_DIR.parent / "frontend_dist",
    _BACKEND_DIR / "static",
    _BACKEND_DIR.parent / "frontend" / "dist",
]

_static_dir = next((p for p in _CANDIDATES if p and (p / "index.html").exists()), None)

if _static_dir is not None:
    app.mount("/", StaticFiles(directory=str(_static_dir), html=True), name="static")

#!/usr/bin/env bash
# Deployment V2 local runner (Linux/macOS) — added 2026-11-28 alongside the
# V2 implementation; complements the existing run_local.ps1 (Windows).
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
API_PORT="${API_PORT:-8000}"
FRONTEND_PORT="${FRONTEND_PORT:-5173}"
export PYTHONPATH="$ROOT/backend"
export CHURN_CORS_ORIGINS="http://localhost:$FRONTEND_PORT,http://127.0.0.1:$FRONTEND_PORT"
(cd "$ROOT/backend" && uvicorn app.main:app --host 127.0.0.1 --port "$API_PORT") &
(cd "$ROOT/frontend" && npm run dev -- --host 127.0.0.1 --port "$FRONTEND_PORT") &
echo "Olist frontend: http://127.0.0.1:$FRONTEND_PORT"
echo "Olist API docs: http://127.0.0.1:$API_PORT/docs"
wait

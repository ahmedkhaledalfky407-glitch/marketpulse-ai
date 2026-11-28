# MarketPulse V2 — single-service image for Hugging Face Spaces (Docker SDK).
#
# Stage 1 builds the React frontend (Vite). Stage 2 installs the FastAPI
# backend and copies in the built frontend; one uvicorn process on port
# 7860 serves BOTH the API and the static frontend (backend/app/hf.py).
#
# Build context = this folder (deployment_v2/).
# Local check:  docker build -t marketpulse-v2 . && docker run -p 7860:7860 marketpulse-v2

# ---------- Stage 1: frontend build ----------
FROM node:20-slim AS frontend-build
WORKDIR /build/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
# frontend/.env.production sets VITE_API_BASE_URL= (same-origin API calls)
RUN npm run build

# ---------- Stage 2: runtime ----------
FROM python:3.11-slim AS runtime

# Hugging Face Spaces runs containers as uid 1000.
RUN useradd -m -u 1000 user
ENV HOME=/home/user \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/backend \
    FRONTEND_DIST=/app/frontend_dist \
    CHURN_CORS_ORIGINS="*"

WORKDIR /app

COPY backend/requirements-space.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/
COPY --from=frontend-build /build/frontend/dist ./frontend_dist

RUN chown -R user:user /app
USER user

EXPOSE 7860
CMD ["uvicorn", "app.hf:app", "--host", "0.0.0.0", "--port", "7860"]

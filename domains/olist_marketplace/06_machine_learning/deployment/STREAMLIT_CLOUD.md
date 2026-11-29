# Deploying V1 on Streamlit Community Cloud (free, no credit card)

Prepared 2026-11-29 as the final fallback host for MarketPulse after
Hugging Face (Docker Spaces paid / zero free quota on the account),
Render (mandatory card-verification popup at Deploy time, on both the
Blueprint and manual paths), Northflank (pricing page itself states a
valid payment method is required), Koyeb (card + $29 hold), Zeabur
(shared cluster closed to new projects since 2026-03-15) and Back4App
Containers (officially card-free but only 256 MB RAM — too small for
pandas + scikit-learn + SHAP) were each ruled out with evidence.

## One-time setup (Ahmed, in his own account)

1. Go to https://share.streamlit.io and sign in with GitHub
   (`ahmedkhaledalfky407-glitch`). No credit card is asked.
2. **New app** → deploy from GitHub:
   - Repository: `ahmedkhaledalfky407-glitch/marketpulse-ai`
   - Branch: `main`
   - Main file path:
     `domains/olist_marketplace/06_machine_learning/deployment/app.py`
3. **Advanced settings** → Python version: **3.11** (safest wheels for
   shap/numba; 3.12 also acceptable).
4. **Deploy.** Streamlit Cloud installs `deployment/requirements.txt`
   (the lean app-level file added alongside this note), not the heavy
   repo-root requirements file.
5. Expected URL: `https://<chosen-name>.streamlit.app`

## What is already in place (verified statically, 2026-11-29)

- Entry point `app.py` + 4 pages in `pages/` + `components/`, `config/`,
  `utils/` — complete; imports resolve to local packages only.
- Model artifacts inside `deployment/artifacts/`:
  `churn_pipeline.joblib` (45,424 bytes — the retrained pipeline),
  `model_card.json`, `metrics_report.json`.
- `utils/explain.py` carries the 2026-11-28 NumPy ≥ 2 / SHAP fix.
- `requirements.txt` (this folder) covers the app's full import set.

## Honest limits of the free tier

- ~1 GB RAM, shared CPU. The app + model are small; imports of
  pandas/scikit-learn/SHAP are the heavy part but fit this class of host.
- The app **sleeps after inactivity** and the first visit afterwards
  takes roughly a minute to wake — this is the known Streamlit Cloud
  trade-off, accepted as the fallback of last resort.
- `app.py` loads `assets/style.css` via a path relative to the working
  directory; on Streamlit Cloud that read can miss and is safely caught
  (page renders without the extra CSS). Cosmetic only; not a blocker.

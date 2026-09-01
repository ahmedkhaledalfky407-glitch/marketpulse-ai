# Repository Publication Audit — MarketPulse

**Mode:** AUDIT ONLY (no files modified, no deletions, no commits).
**Date:** 2026-07-14
**Scope:** Pre-publication review of the entire repository against enterprise open-source portfolio standards.
**Standard:** PROJECT_CHARTER.md / PROJECT_CONTEXT.md (Single Source of Truth), CRISP-DM, enterprise consulting quality.

> All recommendations below are for **Sprint 2 (Implementation)** to execute. This document changes nothing.

---

## 1. Executive Summary

The repository is a **large, documentation-rich, multi-domain analytics & ML platform** with a fully
validated Phase 06 churn model, a React 19 + FastAPI deployment (V2), and a cloud deployment plan
(Render + Vercel). Documentation rigor and ML/deployment quality are **enterprise-grade**.

However, the repository is **not yet publication-ready** as-is. Four issues would actively break or
embarrass a public GitHub release:

1. **Datasets are tracked** — the `.gitignore` dataset rules are *commented out*, so a 550 MB Instacart
   CSV (and ~900 MB total) would be committed. This exceeds GitHub's 100 MB/file limit and bloats the repo.
2. **Model artifacts are git-ignored** — `*.joblib` is ignored globally, which would **exclude the churn
   model** the backend loads at runtime → deployed app returns 503. Must be un-ignored for the specific
   `artifacts/` paths.
3. **Root `README.md` is outdated/misleading** — it predates the deployment work, claims a 4th "Instacart"
   domain that has **no folder**, shows phases as "Pending / In Progress" (project is feature-complete),
   uses placeholder team/URL text, and **omits the entire ML deployment story** (the strongest portfolio asset).
4. **Auto-generated / stray files** — `*.nbconvert.ipynb` (4) and an orphan root `Instacart_EDA.ipynb`
   are present and (for nbconvert) not ignored; root has miscellaneous strays (`dashboard_data.json`,
   a PDF, `output.txt`, `phase03_init.log`, a misplaced sprint report, `.TAG`).

Structural gaps: `environment/`, `power_bi/` subdirs, `integration/`, and `docs/presentation/` are
**empty scaffolding**. These read as "unfinished" to a reviewer.

**Verdict:** Strong content, needs a focused cleanup + README rewrite before going public. After fixes,
this is an 9/10 portfolio. Today it is ~7.5/10.

---

## 2. Repository Audit Report

| Area | State | Risk |
|------|-------|------|
| Documentation (`docs/`) | Excellent — charter, context, methodology, governance, reports | Low |
| Domain analytics (`domains/`) | Strong CRISP-DM notebooks + reports | Low |
| ML & Deployment | Phase 06 validated; V2 + cloud planned; well documented | Medium (artifact gitignore) |
| Datasets | Present but **tracked / huge** | **High** |
| Root README | Outdated, inaccurate, incomplete | **High** |
| Git hygiene | Good base, missing key patterns; datasets/joblib wrong | **High** |
| Scaffolding completeness | Several empty dirs | Medium |
| Stray/temp files | Present at root & as nbconvert | Medium |

---

## 3. Folder Structure Assessment

**Current top-level:** `.venv/`, `datasets/`, `docs/`, `domains/`, `environment/`, `integration/`,
`power_bi/`, `shared/`, plus root files (`README.md`, `LICENSE`, `requirements.txt`, `.gitignore`,
and strays).

`deployment/`, `deployment_v2/`, and `deployment_cloud/` live under
`domains/olist_marketplace/06_machine_learning/` (not at repo root as the brief's mental model assumed —
this is fine, just note it).

**Issues:**
- **Empty scaffolding:** `environment/` (completely empty), `power_bi/{assets,dashboards,reports,semantic_model}/`
  (empty), `integration/` (README only), `docs/presentation/` (empty). Empty directories signal an
  unfinished project.
- **Misleading README diagram:** the README's architecture tree lists `environment.yml`, `datasets/external/`,
  `integration/cross_domain_analysis/`, `shared/{styles,themes,assets}` as populated — most are empty/absent.
- **Root clutter:** strays listed in §12 sit at the repo root, the first thing a visitor sees.

**Recommendation:** either populate the scaffolding with real content or prune it (ARCHIVE/REMOVE). Do not
ship empty directories.

---

## 4. Notebook Assessment

19 notebooks total. CRISP-DM structure per domain is clean and portfolio-appropriate.

| Notebook | Verdict | Reason |
|----------|---------|--------|
| `domains/*/0x_*/0x_*.ipynb` (canonical phase notebooks) | **KEEP** | Primary deliverables |
| `domains/amazon_reviews_analytics/02_data_understanding/executed.ipynb` | **REMOVE** | Auto-run duplicate of `02_data_understanding.ipynb` |
| `domains/amazon_reviews_analytics/03_data_preparation/03_data_preparation.nbconvert.ipynb` | **REMOVE** | Auto-generated convert artifact |
| `domains/amazon_reviews_analytics/04_eda/04_eda.nbconvert.ipynb` (1.33 MB) | **REMOVE** | Auto-generated; large |
| `Instacart_EDA.nbconvert.ipynb` (root) | **REMOVE** | Auto-generated; root stray |
| `Instacart_EDA.ipynb` (root) | **REMOVE/ARCHIVE** | Orphan — no `instacart` domain exists; abandoned exploratory |
| `shared/notebook_templates/analysis_template.ipynb` | **KEEP** | Template (intentional) |

**Note:** Only 3 domains have notebook folders (olist_marketplace, olist_marketing_funnel,
amazon_reviews_analytics). The README's 4th domain (Instacart) has **no folder** — only the stray
root notebook. Either build the domain or drop the claim.

---

## 5. Documentation Assessment

~100 markdown files. Volume is a **strength** (shows rigor) but several are worth pruning/relocating.

- **KEEP:** `docs/` (charter, context, methodology, governance, reports, references, proposal),
  `deployment_v2/01–21_*.md`, `deployment_cloud/*.md`, per-domain `README.md` and phase reports.
- **RELOCATE:** `sprint_01_phase06_assessment_report.md` (root) →
  `domains/olist_marketplace/06_machine_learning/`.
- **REVIEW (legacy):** `deployment/` (V1 Streamlit) is superseded by `deployment_v2/`. **KEEP** as a
  labeled "legacy V1" reference, or ARCHIVE if only V2/cloud are the story.
- **No true duplicates** found across the deployment iterations — they are versioned and folder-separated.
- **Stray doc-adjacent files at root:** `Enterprise_Analytics_Phases_01_04_Report_v2.pdf` (move to
  `docs/reports/`), `dashboard_data.json` (move to `power_bi/` or remove).

---

## 6. Deployment Assessment

- `deployment/` (V1 Streamlit): functional, documented. KEEP (legacy).
- `deployment_v2/` (FastAPI + React 19): 22 architecture/validation docs, backend + frontend source,
  screenshots. **Strong.** KEEP.
- `deployment_cloud/` (Render + Vercel): 15 planning/deployment reports. **Strong.** KEEP.
- **Critical:** the model the backend loads (`artifacts/churn_pipeline.joblib`) is excluded by the global
  `*.joblib` gitignore → must be un-ignored (see §8). Otherwise a fresh clone/deploy fails at startup.
- Screenshots (`.png`, 55 total) are small and valuable for README — KEEP (ensure referenced).

---

## 7. README Assessment

The root `README.md` (318 lines) is **well-formatted but stale and partly inaccurate**:

| Aspect | Status |
|--------|--------|
| Badges, Executive Summary | Good |
| Architecture diagram | **Inaccurate** (lists nonexistent dirs/files) |
| "4 business domains" incl. Instacart | **Wrong** — no instacart domain folder |
| CRISP-DM table | Good |
| Tech stack | Good (but says Python 3.12; deployment uses 3.13) |
| Team / Contact / clone URL | **Placeholders** (`Member 1…5`, `your-username`) |
| Timeline | **Wrong** — shows phases "In Progress / Pending" (project is complete) |
| **Deployment / Cloud section** | **MISSING** — the FastAPI/React/Vercel/Render work is absent |
| Contributing / License | Adequate |

**Recommendation (HIGH):** rewrite the README for publication — fix the architecture tree, correct the
domain list, replace placeholders with real/role-based info, mark the project complete, and **add a
prominent "Machine Learning Deployment" section** covering V2 + cloud (this is the headline portfolio
asset). A README rewrite is a Sprint 2 task; flagged here.

---

## 8. GitIgnore Recommendations

Current root `.gitignore` is solid for Python/IDE/secrets but has **four gaps** that block clean publication.

**ADD / CHANGE:**

```gitignore
# --- Datasets: ignore large data, keep structure + README ---
datasets/raw/
datasets/processed/
datasets/external/
!datasets/README.md

# --- Jupyter auto-generated ---
*.nbconvert.ipynb
*.nbconvert.ipynbMetadata

# --- Frontend build artifacts (safety at repo root) ---
node_modules/
*.tsbuildinfo

# --- Databases ---
*.sqlite
*.db

# --- Un-ignore REQUIRED model artifacts (override *.joblib / *.json ignores) ---
!domains/olist_marketplace/06_machine_learning/artifacts/*.joblib
!domains/olist_marketplace/06_machine_learning/artifacts/*.json
!domains/olist_marketplace/06_machine_learning/deployment_v2/backend/artifacts/*.joblib
!domains/olist_marketplace/06_machine_learning/deployment_v2/backend/artifacts/*.json
```

**Already correct (keep):** `.venv/`, `.env` (and `.env.*.local`), `__pycache__/`, `.pytest_cache/`,
`*.log`, `logs/`, `dist/`, `build/`, `Thumbs.db`, `.DS_Store`, `*.tmp`, `*.cache`, coverage.

**Decision needed:** `*.pbix` is currently ignored, so any Power BI files are excluded. Since `power_bi/`
subdirs are empty anyway, confirm whether BI assets should ship (if yes, add `!power_bi/**/*.pbix`).

**Do NOT ignore:** the model artifacts and `datasets/README.md` (explicitly un-ignored above).

---

## 9. Large File Assessment

| File | Size | Verdict |
|------|------|---------|
| `datasets/raw/instacart/order_products__prior.csv` | **550.8 MB** | **REMOVE from tracking** (exceeds GitHub 100 MB limit) |
| `datasets/raw/instacart/orders.csv` | 103.9 MB | REMOVE from tracking |
| `datasets/processed/olist_marketplace/olist_unified_analytical_dataset.csv` | 66.5 MB | REMOVE from tracking |
| `datasets/raw/olist_marketplace/olist_geolocation_dataset.csv` | 58.4 MB | REMOVE from tracking |
| ~15 more CSVs (2–42 MB) | — | REMOVE from tracking (keep structure via `datasets/README.md`) |
| `amazon_reviews_analytics/04_eda/04_eda.nbconvert.ipynb` | 1.33 MB | REMOVE |
| `Enterprise_Analytics_Phases_01_04_Report_v2.pdf` | 1.11 MB | RELOCATE to `docs/reports/` |
| `*.joblib` model artifacts (3) | small | **KEEP (un-ignore)** — required |

**Approach:** keep dataset *structure* and a `datasets/README.md` explaining sources + how to obtain/regenerate
data (Kaggle download script). Use `.gitignore` to exclude the CSVs; optionally Git LFS for small samples.

---

## 10. Files to KEEP

- Root: `README.md` (post-rewrite), `LICENSE`, `requirements.txt`, `.gitignore` (post-update).
- `docs/` — entire tree (charter, context, methodology, governance, reports, references, proposal).
- `domains/olist_marketplace/**` — all notebooks, reports, README, `artifacts/` (model files un-ignored).
- `domains/olist_marketing_funnel/**`, `domains/amazon_reviews_analytics/**` — notebooks + reports.
- `shared/` — `notebook_templates/`, `utilities/` (except `_fixed.py`), `README.md`, populated subdirs.
- `deployment/`, `deployment_v2/`, `deployment_cloud/` — all source + docs.
- `datasets/README.md` + directory skeleton (CSVs excluded by gitignore).
- `.venv/`, `node_modules/`, `dist/`, `__pycache__/`, `.pytest_cache/` — already ignored.

---

## 11. Files to ARCHIVE

- `environment/` — empty scaffolding (archive or delete; not needed for publication).
- `integration/` — stub (README only); archive unless cross-domain content is added.
- `power_bi/{assets,dashboards,reports,semantic_model}/` — empty; archive until BI assets exist.
- `docs/presentation/` — empty; archive until deck is added.
- `deployment/` (V1 Streamlit) — if only V2/cloud is the story, archive as "legacy V1".
- `shared/utilities/implementation_scripts_fixed.py` — superseded duplicate of `implementation_scripts.py`.
- `sprint_01_phase06_assessment_report.md` (root) — relocate into the Phase 06 domain folder.

---

## 12. Files to REMOVE

> Recommendations for Sprint 2 (no deletions performed in this audit).

**Auto-generated / temp:**
- `*.nbconvert.ipynb` × 4 (root `Instacart_EDA.nbconvert.ipynb`; amazon `executed.ipynb`,
  `03_data_preparation.nbconvert.ipynb`, `04_eda.nbconvert.ipynb`).

**Root strays:**
- `Instacart_EDA.ipynb` (orphan; no instacart domain).
- `dashboard_data.json` (move to `power_bi/` or remove).
- `Enterprise_Analytics_Phases_01_04_Report_v2.pdf` (move to `docs/reports/`).
- `output.txt`, `phase03_init.log` (logs/output).
- `.TAG` (mystery marker file).

**Large data (remove from Git tracking):**
- All `datasets/raw/**/*.csv` and `datasets/processed/**/*.csv` (use `.gitignore`; do not commit).
- `sprint_01_phase06_assessment_report.md` (relocate, not delete).

---

## 13. Publication Checklist

- [ ] Rewrite root `README.md` (accurate architecture, real domains, complete status, deployment section, real URLs/roles).
- [ ] Update `.gitignore`: exclude datasets, add `*.nbconvert.ipynb`, `node_modules/`, `*.tsbuildinfo`, `*.sqlite/*.db`; **un-ignore model artifacts**.
- [ ] Remove/relocate root strays and `*.nbconvert.ipynb`.
- [ ] Decide on empty scaffolding (`environment/`, `integration/`, `power_bi/`, `docs/presentation/`) — populate or prune.
- [ ] Ensure `datasets/README.md` documents data sources + acquisition (no CSVs committed).
- [ ] Verify model artifacts will be committed (`git check-ignore -v artifacts/churn_pipeline.joblib` should be **not ignored**).
- [ ] Consolidate `implementation_scripts_fixed.py` → remove duplicate.
- [ ] Add screenshots to README (deployment_v2/screenshots) for visual impact.
- [ ] Confirm `LICENSE` (MIT) present and referenced.
- [ ] Run `git init` only after the above; first commit should be clean (no >100 MB files).

---

## 14. Repository Quality Score (0–10)

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Repository Structure | 6 | Strong domain layout, but empty scaffolding + root strays |
| Documentation | 9 | Extensive, professional, SSOT-aligned |
| Code Organization | 8 | Clean domains/shared pattern; minor `_fixed.py` duplicate |
| Notebook Quality | 8 | CRISP-DM discipline; stray nbconvert/executed files |
| Analytics Quality | 8 | Per prior Phase reports (strong EDA/stats) |
| Machine Learning | 9 | Validated Phase 06, profit-optimal threshold, SHAP, deployed |
| Deployment | 9 | V2 (FastAPI+React) + cloud plan, well documented |
| Maintainability | 7 | Empties/strays + README drift reduce it |
| Readability | 7 | README inaccurate; otherwise clear |
| Portfolio Value | 8 | Excellent content; needs polish to land |
| **Overall Enterprise Quality** | **7.5** | **9 after the §15 fixes** |

---

## 15. Prioritized Recommendations

### HIGH (blockers for publication)
1. **Fix `.gitignore` for datasets** — enable dataset excludes; prevent 550 MB+ commits / GitHub push failure.
2. **Un-ignore model artifacts** (`*.joblib`/`*.json` in `artifacts/`) — otherwise deployment 503s on a clean clone.
3. **Rewrite root `README.md`** — accurate architecture, correct domains, complete status, **add ML deployment section**, replace placeholders.
4. **Remove `*.nbconvert.ipynb`** (4) and add the pattern to `.gitignore`.

### MEDIUM
5. Prune/archive empty scaffolding: `environment/`, `power_bi/*` subdirs, `integration/`, `docs/presentation/`.
6. Relocate/remove root strays (`dashboard_data.json`, the PDF, `output.txt`, `phase03_init.log`, `.TAG`, misplaced sprint report).
7. Resolve orphan `Instacart_EDA.ipynb` (build the domain or remove the claim from README).
8. Add `node_modules/`, `*.tsbuildinfo`, `*.sqlite/*.db` to root `.gitignore` (safety).
9. Consolidate `implementation_scripts_fixed.py`.

### LOW
10. Align Python version wording (README 3.12 vs deployment 3.13).
11. Add deployment screenshots to README for visual impact.
12. Decide whether `*.pbix` BI assets should ship (currently ignored).
13. Label `deployment/` (V1) clearly as "legacy" if kept alongside V2/cloud.

---

*End of audit. No files were modified, moved, or deleted. Await approval before Sprint 2 (Implementation).*

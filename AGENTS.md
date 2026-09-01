# AGENTS.md — AI Operating Manual

**Purpose:** This file is the **entry point for every AI agent** working in this repository. Read it
fully before making any decision or change. It defines *how* to work here, *who* decides what, *where*
information lives, and *which* existing documents are authoritative. It is **not** a charter, README,
or architecture doc — those are referenced, not duplicated.

---

## 0. Start Here

This repository is **MarketPulse** — an **Enterprise Data Analytics Platform** that simulates a real
enterprise analytics consultancy. Every dataset is treated as an **independent consulting engagement**
(a "domain"). Domains share **engineering standards** but **never share business objectives**, and
**datasets are never mixed**.

If you are about to do *anything*, follow the [Operating Procedure](#3-operating-procedure-mandatory) in
§3. When documents conflict, apply the [Decision Hierarchy](#9-documentation-hierarchy--decision-authority).

**Key orientation pointers**
- Project overview & current status → [`README.md`](README.md)
- Governance & scope → [`docs/PROJECT_CHARTER.md`](docs/PROJECT_CHARTER.md)
- Live operational context → [`docs/PROJECT_CONTEXT.md`](docs/PROJECT_CONTEXT.md)
- De-scoped / archived material → [`archive/README.md`](archive/README.md)

---

## 1. Project Identity

| Aspect | Summary |
|--------|---------|
| **Project name** | MarketPulse — "Turning E-Commerce Data into Smarter Business Decisions" |
| **What it is** | Enterprise analytics and intelligence ecosystem; portfolio / capstone simulation of an analytics consultancy (DATA → ANALYTICS → AI → BUSINESS INTELLIGENCE → INSIGHT → DECISION → BUSINESS VALUE) |
| **Domains (engagements)** | Olist Marketplace Intelligence · Olist Marketing Funnel · Amazon Reviews Analytics · Instacart Customer & Basket Analytics |
| **Primary BI implementation** | Olist Marketplace — Phase 07 (Enterprise BI) rebuild in progress (07.0–07.7) |
| **Shared** | Engineering standards, folder conventions, CRISP-DM method, unified visual identity (Light/Dark themes) |
| **NOT shared** | Business objectives, success criteria, datasets |
| **Golden rule** | Treat each domain as an independent CRISP-DM engagement. **Never mix datasets or business questions across domains.** |

Authoritative source: `PROJECT_CHARTER.md` §9–13, `README.md` (Executive Summary, Domains & Analyses).

---

## 2. Engineering Philosophy

Act like an enterprise consultant from organizations such as **Microsoft, Deloitte, Accenture, EY, PwC**.

- **Business value first.** Every technical decision must map to a business objective (see
  `docs/methodology/business_objectives.md`, `docs/methodology/business_questions.md`).
- **Avoid Kaggle-style development.** No accuracy-chasing notebooks detached from a business question.
- **Favor maintainability, scalability, and production readiness** over cleverness.
- **Baseline before models; explainability before black boxes; reproducibility always.**
- **Minimize unnecessary edits.** Preserve architecture. Touch only what the task requires.

Authoritative source: `PROJECT_CHARTER.md` §8 (Business Problem), §11–12 (Objectives / Value).

---

## 3. Operating Procedure (mandatory)

Run this routine **before every task**:

1. **Read `AGENTS.md`** (this file) in full.
2. **Identify the business objective** and the **affected domain**. If the objective is unclear,
   read the domain's `01_business_understanding/` before doing anything else.
3. **Pull the governing docs** for the task from the [Documentation Map](#documentation-map).
4. **Follow CRISP-DM** (§4). *Never skip Business Understanding. Never jump straight to implementation.*
5. **Select the matching OpenCode skill** (§10) and use it *before* writing code.
6. **Preserve architecture & decision hierarchy.** Avoid unrelated modifications.
7. **Implement**, keeping changes minimal and standards-compliant (`docs/governance/enterprise_standards.md`).
8. **Update documentation** when architecture, standards, or decisions change (see §9 "Where things belong").
9. **Verify** against the [Definition of Done](#11-quality--definition-of-done) and relevant quality gates.
Final Step — Mandatory Validation

Every implementation task must conclude with a comprehensive validation before requesting approval.

The AI must verify technical correctness, standards compliance, governance alignment, documentation quality, architecture consistency, and deliverables.

Implementation is not complete until validation has been performed and the results are documented.
---

## 4. Methodology — CRISP-DM

All analytics work follows **CRISP-DM** (adapted to a 00–09 phase model). This is non-negotiable.

| Phase | Name | Mandatory? |
|-------|------|-----------|
| 00 | Project Planning | Yes (governance) |
| 01 | Business Understanding | **Yes — never skip** |
| 02 | Data Understanding | Yes |
| 03 | Data Preparation | Yes |
| 04 | Exploratory Data Analysis | Yes |
| 05 | Statistical Analysis | Yes |
| 06 | Machine Learning | Only where ML fits (§6) |
| 07 | Business Intelligence | Yes — Olist (Enterprise BI rebuild, roadmap 07.0–07.7) |
| 08 | Business Insights & Recommendations | Yes |
| 09 | Final Integration | Cross-domain (de-scoped — see `archive/integration/`) |

Reference: [`docs/methodology/crisp_dm_guide.md`](docs/methodology/crisp_dm_guide.md). Each domain is an
independent CRISP-DM cycle; domain phases live under `domains/<domain>/<phase>_*/`. The technical record
of each phase is its Jupyter notebook (see §9, Notebook-First Documentation Strategy); per-phase Markdown
READMEs are not created.

---

## 5. Data Architecture & Long-Term Roadmap

The platform evolves toward a **modern analytics architecture**:

```
Raw Data → Staging → Data Warehouse → Dimensional Models (Kimball / Star Schema)
         → Semantic Layer → Power BI → Machine Learning (only where appropriate)
```

Principles to honor in future work:
- **Kimball methodology**, star schemas, fact/dimension tables, business & surrogate keys, SCDs.
- **Semantic models** sit between the warehouse and consumption (BI / apps).
- **ML is a consumer of prepared data**, not the starting point.

**Current state (honest):** the active implementation is a Python/Jupyter analytics platform
(`domains/*`) plus demonstration web apps (§8). Cloud configs (Render/Vercel) are production-ready but
**not yet live-published**.

**Re-activated note:** the **Power BI / semantic-model** workstream is **re-activated** as the **Olist
Phase 07 Enterprise BI rebuild** (roadmap 07.0–07.7, see `docs/roadmaps/PHASE_07_ROADMAP.md`).
Earlier planning material in `archive/power_bi/` is historical — do **not** assume existing BI assets
are authoritative. The **cross-domain integration** workstream remains de-scoped; its material is
preserved in `archive/integration/`.

References: `PROJECT_CHARTER.md` §23 (Platform Architecture), `docs/roadmaps/PHASE_07_ROADMAP.md`,
`docs/references/future_scalability.md`, `docs/references/repository_strategy.md` (branch & repo strategy).

---

## 6. Domains & ML Appropriateness

ML is **not** mandatory for every project. Apply it only where it serves the business question.

| Domain | Primary analytical focus | ML where appropriate |
|--------|--------------------------|----------------------|
| Olist Marketplace | Churn / customer value (BI) | Classification (churn) — implemented in Phase 06 |
| Olist Marketing Funnel | Lead→deal conversion | Marketing / funnel analytics |
| Amazon Reviews | Sentiment & themes | NLP + ML |
| Instacart | Customer behavior, reorder & merchandising (Phase 01–04 rebuild) | Recommendation systems + ML (where it fits the business question) |

- Domains **share standards, not objectives**. Keep each domain's business questions, KPIs, and data separate.
- Do **not** introduce ML where it does not belong; a well-structured SQL/pandas analysis often beats a model.

References: `PROJECT_CHARTER.md` §26 (Platform Modules), `README.md` (Domains & Analyses),
`docs/methodology/kpi_definitions.md`.

---

## 7. Machine Learning Governance

When ML *is* appropriate, it is governed:

- **Baseline first** (dummy/heuristic) before any model.
- **Validation:** stratified k-fold CV (k≥5); guard against data leakage.
- **Metrics:** business-aligned (precision@k, F1, MAE, ROC/PR-AUC) — not vanity accuracy.
- **Explainability:** feature importance (SHAP / permutation); document drivers.
- **Model card required:** purpose, data, metrics, limitations, intended use
  (see `domains/olist_marketplace/06_machine_learning/artifacts/model_card.json`).
- **Ethics & bias:** review `docs/governance/data_governance.md` (responsible AI, fairness, privacy).

Reference: `PROJECT_CHARTER.md` §32 (ML Standards), `docs/governance/data_governance.md`,
`docs/methodology/quality_framework.md` (ML quality standards).

---

## 8. Deployment (kept separate from analytics)

Deployment is an **independent concern** and must **not** redefine the enterprise analytics architecture.

- **V1 — Streamlit** (`domains/olist_marketplace/06_machine_learning/deployment/`) and
  **V2 — React 19 + FastAPI** (`.../deployment_v2/`) are **demonstration apps** for the Olist churn model.
- **V2 core principle:** ML logic lives **only** in the backend; the frontend renders API responses and
  **never predicts**. It reuses the Phase 06 `churn_pipeline.joblib`, its 12 features, the 0.45 threshold,
  and SHAP **unchanged** (no retraining, no Phase 06 changes).
- **Cloud configs** (`render.yaml`, `runtime.txt`, `vercel.json`) are ready but **not live**.
- **Artifacts are tracked** (see `.gitignore` exceptions); **datasets are git-ignored** — download via
  `datasets/README.md`.

References: `domains/olist_marketplace/06_machine_learning/deployment_v2/README.md`,
`.../deployment/README.md` (V1).

---

## 9. Documentation Hierarchy & Decision Authority

### Decision hierarchy (higher wins on conflict)

1. **`PROJECT_CHARTER.md`** — scope, governance, architecture, standards (authoritative).
2. **`PROJECT_CONTEXT.md`** — current operational state.
3. **`AGENTS.md`** — this operating manual.
4. **Standards & Governance** — `docs/governance/*` (esp. `enterprise_standards.md`), `docs/methodology/quality_framework.md`.
5. **Architecture & Strategy** — `docs/references/*` (`repository_strategy.md`, `future_scalability.md`).
6. **Methodology** — `docs/methodology/*` (CRISP-DM, KPIs, RACI, roadmap).
7. **Domain / phase documentation** — Jupyter notebook (`.ipynb`) + exported PDF (primary technical & stakeholder artifacts).
8. **Notebook cell content** — lowest level; implements the above.

> If two docs conflict, the **higher** item decides. If the conflict is within architecture/standards,
> surface it (don't silently override) — see §13.

### Documentation map (where to look)

| Topic | Primary document(s) |
|-------|---------------------|
| Scope, vision, governance, tech stack | `PROJECT_CHARTER.md` |
| Current status / architecture state | `PROJECT_CONTEXT.md` |
| AI operating rules | `AGENTS.md` (this file) |
| CRISP-DM method | `docs/methodology/crisp_dm_guide.md` |
| Business objectives / questions | `docs/methodology/business_objectives.md`, `business_questions.md` |
| KPIs | `docs/methodology/kpi_definitions.md` |
| Coding / naming / notebook / viz standards | `docs/governance/enterprise_standards.md` |
| Data privacy / ethics / bias / licenses | `docs/governance/data_governance.md` |
| Risks / assumptions | `docs/governance/risk_register.md`, `assumptions_log.md` |
| Quality gates / DoD | `PROJECT_CHARTER.md` §36, `docs/methodology/quality_framework.md` |
| Roles / RACI / decisions | `docs/methodology/raci_matrix.md`, `PROJECT_CHARTER.md` §20–21 |
| Repo / branch strategy | `docs/references/repository_strategy.md` |
| Future architecture | `docs/references/future_scalability.md` |
| Olist Phase 07 (BI) roadmap | `docs/roadmaps/PHASE_07_ROADMAP.md` |
| Power BI (re-activated, historical planning) | `archive/power_bi/README.md` |
| Integration (de-scoped) | `archive/integration/README.md` |

### Notebook-First Documentation Strategy (default standard)

This repository uses a **Notebook-First Documentation Strategy** as the default for all current and
future domains. It keeps the repo clean, professional, maintainable, and enterprise-ready.

**Documentation rules**
1. **Jupyter notebooks (`.ipynb`) are the primary technical documentation** for every CRISP-DM phase.
2. Every completed notebook must be **exportable to a professional PDF report**.
3. The exported **PDF is the primary stakeholder-facing deliverable**.
4. **Do NOT create Markdown (`.md`) files for every CRISP-DM phase.**
5. **Markdown is reserved for long-term repository value** — e.g. `PROJECT_CHARTER.md`,
   `PROJECT_CONTEXT.md`, `AGENTS.md`, `README.md`, architecture / database / data-warehouse / semantic-model
   / API / deployment docs, enterprise & coding standards, governance docs, and ADRs if adopted.
6. **Never duplicate notebook content into Markdown.** The notebook is the technical document; the PDF is
   the business report; Markdown is for governance and long-term documentation.

**Notebook standard (per phase)**
- Normally produce **one notebook (`.ipynb`) + one PDF report (`.pdf`)**.
- Notebook must contain: Business Context · Objectives · Methodology · Technical Implementation · Code ·
  Data Analysis · Visualizations · Business Interpretation · Conclusions · Recommendations (when applicable).
- The PDF is a polished stakeholder report generated *from* the notebook.

**Additional notebooks**
- Create extra notebooks only with a clear technical reason: experiments, model benchmarking, feature
  engineering research, performance testing, appendices, supporting analysis.
- Do **not** split work into multiple notebooks without justification.

**Single source of truth**
- Repository governance → Markdown. Analytics work → notebooks. Business reports → PDFs. Avoid duplicated
  documentation; keep one authoritative artifact per concern.

> Pre-existing per-phase Markdown READMEs in the repo are treated as **legacy**; new phases follow the
> notebook-first rule above (no per-phase Markdown is created going forward).

### Where new documentation belongs

- **Per CRISP-DM phase:** a Jupyter notebook (`.ipynb`) **plus its exported PDF** — **not** a per-phase
  Markdown README. The notebook is the technical record; the PDF is the stakeholder deliverable.
- **Long-term / governance / architecture docs:** Markdown under the correct `docs/` subfolder
  (`governance/`, `methodology/`, `references/`, `reports/`, `proposal/`) and linked from `docs/README.md`.
  Examples: Architecture, Coding Standards, API Standards, Database, Power BI, Data Warehouse, Deployment,
  Model Governance, Testing, Security, Operations, Performance, ADRs.
- **Never fork knowledge** into multiple files — extend the canonical doc and reference it; never copy
  notebook findings into Markdown.

---

## 10. Skills (OpenCode)

Detect the task, select the proper **installed skill**, and use it *before* implementation. Recommend
additional skills when beneficial.

| Task pattern | Use skill |
|--------------|-----------|
| Data pipeline / ETL / warehouse / architecture diagrams | `data-analytics` |
| ML, statistics, modeling, evaluation, visualization | `data-science-expert` |
| KPI / dashboard design & monitoring | `kpi-dashboard-design` |
| Power BI modeling / DAX / performance / report design | `power-bi-*` (BI workstream re-activated via Olist Phase 07 rebuild) |
| Discovering a needed capability | `find-skills` |
| OpenCode agent/skill/plugin configuration (**not project code**) | `customize-opencode` |

> Power BI skills apply to the **re-activated** Olist Phase 07 Enterprise BI rebuild.

---

## 11. Quality & Definition of Done

Before considering work complete, satisfy the quality gates (`PROJECT_CHARTER.md` §36):

- **G1 Completeness** — required deliverables present.
- **G2 Standards compliance** — Black/Flake8 (code), notebook structure, viz palette/labels, doc templates.
- **G3 Peer review** — reviewer sign-off (for AI agents: self-verify against standards + flag for human review).
- **G4 Reproducibility** — notebook runs clean in a fresh environment.
- **G5 Integration Lead acceptance** — quality-framework checklist complete.
- **G6 Visual Quality Gate (mandatory for diagrams)** — before requesting approval on any diagram /
  architecture deliverable, perform a final *visual* review of the **rendered PNG/PDF outputs** (not just
  the generation code). Simulate a Senior Enterprise Data Architect reviewing client-facing work:
  validate layout (balance, symmetry, equal margins, alignment, white space, no clutter/overlap),
  readability (fonts, header hierarchy, attribute/relationship-label/legend/title-block clarity),
  relationship quality (crow's-foot visibility, cardinality, optionality, names, routing, minimal
  crossings), and modern UI (color harmony, contrast, table proportions, rounded corners, borders,
  header styling, visual hierarchy). Score every diagram 0–100 across Layout, Typography, Readability,
  White Space, Relationship Clarity, Color Harmony, Visual Hierarchy, Professional Appearance, Executive
  Presentation Quality, and Portfolio Quality. **Passing bar: overall ≥ 90 and no individual category
  < 85.** If any diagram fails, improve presentation only (never business logic / warehouse design),
  regenerate, and revalidate. Confirm executive-, portfolio-, and enterprise-readiness before approval.
  See `docs/methodology/quality_framework.md` for the G6 checklist.

**Notebook-first deliverable:** per §9, each phase's deliverable is the notebook (`.ipynb`) plus its
exported PDF (the stakeholder report). Per-phase Markdown READMEs are not created; the notebook itself
carries Business Context → Conclusions → Recommendations.

Notebook / model / visualization DoD tables: `PROJECT_CHARTER.md` §36; detailed checklists in
`docs/methodology/quality_framework.md`.

**Git & commits:** follow `docs/governance/enterprise_standards.md` §Git (conventional commits,
branch naming). Verify `.gitignore` coverage before committing (no secrets, no large data,
model artifacts tracked).

---

## 12. Guardrails (non-negotiable)

- **Never mix datasets or business questions across domains.**
- **No PII.** All sources are anonymized/public; respect licenses
  (`docs/governance/data_governance.md` §License Compliance). Do not attempt re-identification.
- **No secrets** in code or notebooks (`.env`, `secrets/`, `*.pem`, `*.key` are git-ignored).
- **Preserve architecture & decision hierarchy.** Do not silently override higher-priority docs.
- **Minimize unrelated edits.** One task, one scope.
- **Model artifacts are tracked; datasets are not** (download via `datasets/README.md`).
- **Deployment apps must not redefine analytics architecture** (§8).

---

## 13. When in Doubt / Escalation

- **Architecture / standards / cross-domain** decisions → owned by the *Integration Lead* role
  (`PROJECT_CHARTER.md` §20). For an AI agent, this maps to the **governance/architecture documents**
  plus the human reviewer — **surface the conflict and recommend**, do not unilaterally redefine.
- **Domain implementation** decisions → owned by the *Domain Lead* (the domain's docs + human reviewer).
- **Change control:** scope/timeline changes require team consensus (`PROJECT_CHARTER.md` §21). As an AI
  agent, propose via a clear recommendation and let the human owner decide.
- **Doc conflict:** apply the [Decision Hierarchy](#9-documentation-hierarchy--decision-authority) §9;
  if still ambiguous, note the ambiguity in your output and continue with the safest, standards-compliant path.

---

## 14. Quick File Reference

| Need | File |
|------|------|
| Project overview | `README.md` |
| Scope / governance | `docs/PROJECT_CHARTER.md` |
| Live context | `docs/PROJECT_CONTEXT.md` |
| AI rules | `AGENTS.md` |
| Standards | `docs/governance/enterprise_standards.md` |
| Method | `docs/methodology/crisp_dm_guide.md` |
| Quality | `docs/methodology/quality_framework.md`, `PROJECT_CHARTER.md` §36 |
| Churn model (reference impl) | `domains/olist_marketplace/06_machine_learning/` (+ `artifacts/`) |
| Web demo (V2) | `domains/olist_marketplace/06_machine_learning/deployment_v2/README.md` |
| Olist Phase 07 (BI) roadmap | `docs/roadmaps/PHASE_07_ROADMAP.md` |
| Archived / de-scoped | `archive/README.md` |

*AGENTS.md is a living operating manual. Update it only through the change-control process when the
way agents should work here changes — not to hold project-specific findings (those belong in domain docs).*

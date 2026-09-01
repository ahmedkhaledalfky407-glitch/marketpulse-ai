# PROJECT_CONTEXT.md

---

## 1. Document Information

| Field | Value |
|-------|-------|
| **Version** | 1.1 |
| **Last Updated** | August 2026 |
| **Maintainer** | Project Lead |
| **Review Date** | After every completed sprint / CRISP-DM phase / major architectural decision / before important project reviews |
| **Approval Status** | Active |
| **Change Authority** | Project Lead + Domain Leads consensus |

### Change Summary

| Version | Date | Sprint/Phase | Author | Description |
|---------|------|--------------|--------|-------------|
| 1.0 | July 2026 | Phase 00–06 | Project Lead | Initial context document reflecting actual repository state |
| 1.1 | August 2026 | MarketPulse rebrand | Project Lead | Rebranded to **MarketPulse**; Olist Phase 07 Enterprise BI rebuild (07.0–07.7); Instacart Phase 01–04 official rebuild; active work = Instacart Phase 01 |

---

## 2. Project Overview

| Field | Value |
|-------|-------|
| **Project Name** | MarketPulse |
| **Official Title** | MarketPulse: Turning E-Commerce Data into Smarter Business Decisions |
| **Purpose** | Enterprise analytics and intelligence ecosystem demonstrating how modern e-commerce businesses transform data into insights and smarter business decisions — across four independent business domains as a graduation capstone and professional portfolio project |
| **Vision** | Demonstrate the full enterprise analytics lifecycle — DATA → ANALYTICS → AI → BUSINESS INTELLIGENCE → INSIGHT → DECISION → BUSINESS VALUE — with professional portfolio quality, suitable for academic submission, technical interviews, and professional portfolio presentation |
| **Platform Description** | Four independent business domains (Olist Marketplace, Olist Marketing Funnel, Amazon Reviews, Instacart), each executing an independent CRISP-DM cycle, governed by unified enterprise standards. **Olist Marketplace is the primary enterprise BI implementation.** Domains are never physically integrated and datasets are never mixed. |

### Repository Overview

```
marketpulse/
├── README.md                          # Project overview
├── PROJECT_CHARTER.md                 # Governance SSOT (immutable)
├── PROJECT_CONTEXT.md                 # THIS DOCUMENT — living operational context
├── LICENSE                            # MIT
├── requirements.txt                   # Python dependencies
├── docs/                              # Governance & methodology (authoritative)
│   ├── methodology/                   # CRISP-DM, Quality, RACI, KPIs, Roadmap
│   ├── governance/                    # Risk, Data Governance, Standards, Assumptions
│   └── references/                    # GitHub Portfolio Standards
├── domains/                           # Domain implementations (4 × CRISP-DM cycles)
│   ├── olist_marketplace/             # Phase 01–06 ✅ · Phase 07 🔄 rebuild
│   ├── olist_marketing_funnel/        # Phase 01–05 ✅
│   ├── amazon_reviews_analytics/      # Phase 01–04 ✅
│   └── instacart/                     # Phase 01–04 🔄 official rebuild
├── archive/                           # Superseded work (integration) — see archive/README.md
└── shared/                            # Reusable templates & utilities
```

---

> **Scope note:** The `integration/` (cross-domain) workstream from the original charter remains
> de-scoped and preserved in [`archive/`](../archive/README.md). The **Power BI / enterprise BI
> workstream is re-activated** as the **Olist Phase 07 rebuild** (roadmap 07.0–07.7, see
> [`docs/roadmaps/PHASE_07_ROADMAP.md`](roadmaps/PHASE_07_ROADMAP.md)); its earlier planning material
> in `archive/power_bi/` remains historical.

## 3. Current Project Status

| Metric | Value |
|--------|-------|
| **Current Version** | 1.1 |
| **Current Sprint** | Instacart Phase 01 (Business Understanding) |
| **Active Module** | Instacart Customer & Merchandising Analytics |
| **Active CRISP-DM Phase** | Phase 01 — Business Understanding (Instacart) |
| **Overall Progress** | 3 of 4 domains complete through their planned phases; Olist Phase 07 (BI) rebuild in progress; Instacart Phase 01–04 rebuild in progress |
| **Last Completed Milestone** | Olist Phases 01–06 complete; Phase 07 sprint 07.0 (BI Blueprint) approved baseline |
| **Current Objective** | Instacart Phase 01 (Business Understanding) deliverables complete — notebook + executive PDF ready for review |
| **Next Milestone** | Instacart Phase 01 approved; then Phase 02 (Data Understanding) |

### Active Workstreams

| Workstream | Status | Owner | Next Deliverable |
|------------|--------|-------|------------------|
| Instacart Phase 01 (Business Understanding) | ✅ Deliverable complete — pending review | Member 4 | Phase 02 (Data Understanding) after Phase 01 approval |
| Olist Phase 07 (Enterprise BI rebuild) | 🔄 In Progress (sprint 07.0 baseline approved) | Member 5 | Next sprint (07.1 Business Analysis & KPI Engineering) — pending explicit instruction |
| Marketing Funnel (01–05) | ✅ Frozen | Member 2 | No active work — do not modify completed phases |
| Amazon Reviews (01–04) | ✅ Frozen | Member 3 | No active work — do not modify completed phases |

---

## 4. Platform Module Status

### 4.1 Olist Marketplace Intelligence (Primary Enterprise BI Implementation)

| Aspect | Status |
|--------|--------|
| **Objective** | Marketplace operations & executive intelligence (100K+ orders, 2016–2018) — sales drivers, customer segments, seller performance, delivery reliability, churn |
| **Current Status** | Phases 01–06 complete; **Phase 07 (Enterprise BI) is being completely rebuilt** (roadmap 07.0–07.7) |
| **Completed Phases** | 01 (Business Understanding) ✅<br>02 (Data Understanding) ✅<br>03 (Data Preparation) ✅<br>04 (EDA) ✅<br>05 (Statistical Analysis) ✅<br>06 (Machine Learning) ✅ |
| **Remaining Phases** | 07 (Enterprise BI) 🔄 rebuild<br>08 (Insights) ⏳ |
| **Next Deliverable** | Phase 07 sprint 07.0 (BI Blueprint) approved baseline; next: sprint 07.1 (Business Analysis & KPI Engineering) on explicit instruction |
| **Key Artifacts** | `03_data_preparation/03_data_preparation.ipynb`<br>`04_exploratory_data_analysis/olist_marketplace_04_exploratory_data_analysis.ipynb`<br>`05_statistical_analysis/05_statistical_analysis.ipynb`<br>`06_machine_learning/` (churn pipeline + deployments) |

### 4.2 Olist Marketing Funnel Analytics

| Aspect | Status |
|--------|--------|
| **Objective** | Marketing & customer acquisition — lead quality, conversion bottlenecks, CAC, channel ROI |
| **Current Status** | Phases 01–05 complete — frozen (do not modify completed work) |
| **Completed Phases** | 01 (Business Understanding) ✅<br>02 (Data Understanding) ✅<br>03 (Data Preparation) ✅<br>04 (EDA) ✅<br>05 (Statistical Analysis) ✅ |
| **Remaining Phases** | 06 (ML) ⏳<br>08 (Insights) ⏳ |
| **Next Deliverable** | None active — future phases only on explicit instruction |

### 4.3 Amazon Reviews Analytics

| Aspect | Status |
|--------|--------|
| **Objective** | Customer & product intelligence — sentiment analysis, NLP on 568K reviews (1999–2012), rating predictors, helpfulness |
| **Current Status** | Phases 01–04 complete — frozen (do not modify completed work) |
| **Completed Phases** | 01 (Business Understanding) ✅<br>02 (Data Understanding) ✅<br>03 (Data Preparation) ✅<br>04 (EDA) ✅ |
| **Remaining Phases** | 05 (Stats) ⏳<br>06 (ML) ⏳<br>08 (Insights) ⏳ |
| **Next Deliverable** | None active — future phases only on explicit instruction |

### 4.4 Instacart Customer & Merchandising Analytics

| Aspect | Status |
|--------|--------|
| **Objective** | Customer purchasing behavior, product popularity, reorder behavior, basket composition, product relationships, departments, aisles, purchase timing, cross-selling and merchandising insights |
| **Current Status** | **Official rebuild in progress** — Phases 01–04, worked strictly in order |
| **Completed Phases** | 01 (Business Understanding) ✅ deliverable complete (notebook + executive PDF) — pending review |
| **Remaining Phases** | 02 (Data Understanding) ⏳<br>03 (Data Preparation) ⏳<br>04 (EDA) ⏳<br>05 (Stats) ⏳<br>06 (ML) ⏳<br>08 (Insights) ⏳ |
| **Next Deliverable** | Phase 01 (Business Understanding) notebook + executive PDF |

> **Scope guardrail:** Instacart analysis covers customer purchasing behavior, product popularity,
> reorder behavior, basket composition, product relationships, departments, aisles, purchase timing,
> cross-selling and merchandising. **Unsupported metrics** (revenue, prices, profit, delivery
> performance, substitution rates, satisfaction, review sentiment, demographics) must not be claimed
> unless verified additional data exists.

---

## 5. CRISP-DM Progress Matrix

| Phase | Name | Olist Marketplace | Marketing Funnel | Amazon Reviews | Instacart | Platform |
|-------|------|-------------------|------------------|----------------|-----------|----------|
| **00** | Project Planning | ✅ | ✅ | ✅ | ✅ | ✅ |
| **01** | Business Understanding | ✅ | ✅ | ✅ | 🔄 | 90% |
| **02** | Data Understanding | ✅ | ✅ | ✅ | ⏳ | 75% |
| **03** | Data Preparation | ✅ | ✅ | ✅ | ⏳ | 75% |
| **04** | Exploratory Data Analysis | ✅ | ✅ | ✅ | ⏳ | 75% |
| **05** | Statistical Analysis | ✅ | ✅ | ⏳ | ⏳ | 50% |
| **06** | Machine Learning | ✅ | ⏳ | ⏳ | ⏳ | 25% |
| **07** | Business Intelligence | 🔄 rebuild | ⏳ | ⏳ | ⏳ | — |
| **08** | Business Insights | ⏳ | ⏳ | ⏳ | ⏳ | 0% |
| **09** | Final Integration | ⏳ (de-scoped) | ⏳ | ⏳ | ⏳ | 0% |

**Legend:** ✅ Complete | 🔄 In Progress / Rebuild | ⏳ Not Started / Queued

**Overall Platform Progress:** 3 of 4 domains complete through their planned phases; Olist Phase 07
(Enterprise BI) rebuild in progress; Instacart Phase 01–04 rebuild in progress.

---

## 6. Current Sprint

### Sprint Goal
Complete **Instacart Phase 01 — Business Understanding**, the first phase of the official Instacart
rebuild (Phases 01–04, worked strictly in order). Deliver the business-context notebook and its
executive PDF report, positioning the Instacart engagement around customer purchasing behavior,
product popularity, reorder behavior, basket composition, product relationships, departments,
aisles, purchase timing, cross-selling and merchandising.

### Deliverables

| Deliverable | Format | Location | Status |
|-------------|--------|----------|--------|
| Business Understanding Notebook | Jupyter | `domains/instacart/01_business_understanding/` | ✅ Complete — executes end-to-end |
| Executive Business Report (PDF) | PDF | `domains/instacart/01_business_understanding/` | ✅ Complete — standalone consulting report |
| Diagrams (data relationships) | PNG/PlantUML | `domains/instacart/01_business_understanding/` | ✅ Complete — G6 visual gate passed |

### Active Tasks

- [x] Document business context, objectives, and success criteria for Instacart
- [x] Define business questions, KPIs, and success metrics (supported by the dataset only)
- [x] Map data sources to business questions; document scope guardrails (no revenue/prices/profit claims)
- [x] Produce the Phase 01 notebook (Business Context → Objectives → Methodology → Implementation → Conclusions → Recommendations)
- [x] Export the executive business PDF (standalone consulting report — not a raw notebook export)
- [ ] Await review and approval before starting Phase 02

### Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Claiming unsupported metrics (revenue, prices, delivery, sentiment, demographics) | High | Scope guardrails enforced; only dataset-supported measures are used |
| Reusing the previous incomplete implementation as authoritative | Medium | Previous Instacart implementation is not authoritative; rebuild strictly phase-by-phase |
| Phase ordering not respected | Medium | No Phase 02–04 work before Phase 01 is reviewed and approved |

### Dependencies

- Olist Phase 07 sprint 07.0 (BI Blueprint) approved baseline ✅
- Instacart dataset available via `datasets/README.md` ✅
- Existing historical Instacart charts preserved (do not delete) ✅

### Expected Outcomes

- Instacart Phase 01 notebook + executive PDF reviewed and approved
- Business questions/KPIs fully traceable to dataset-supported analysis
- Green light to proceed to Instacart Phase 02 (Data Understanding) on explicit instruction

---

## 7. Repository Architecture

### Folder Organization

| Layer | Path | Purpose |
|-------|------|---------|
| **Governance** | `docs/methodology/` | CRISP-DM guide, Quality Framework, RACI, KPIs, Roadmap, Stakeholder Analysis |
| **Governance** | `docs/governance/` | Risk Register, Data Governance, Enterprise Standards, Assumptions Log |
| **Reference** | `docs/references/` | GitHub Portfolio Standards |
| **Roadmap** | `docs/roadmaps/` | Phase-level roadmaps (e.g., `PHASE_07_ROADMAP.md` — 07.0–07.7) |
| **Domains** | `domains/*/` | 4 independent CRISP-DM implementations (Olist: full ML + Phase 07 BI rebuild + 2 deployments; others: analysis phases) |
| **Integration** *(de-scoped)* | `archive/integration/` | Cross-domain analysis & executive reporting — archived |
| **BI** *(historical)* | `archive/power_bi/` | Earlier Power BI planning — historical; re-activated via Olist Phase 07 rebuild |
| **Shared** | `shared/` | Notebook templates, shared utilities |

### Notebook Organization

- **One notebook per CRISP-DM phase per domain** (enterprise standard)
- Naming: `##_phase_name.ipynb` (e.g., `06_machine_learning.ipynb`)
- Location: `domains/<domain>/##_phase_name/`
- Follows enterprise notebook template (§28 in Charter)

### SQL Layer

- Core analytics today: pandas in-memory processing (no persistent database yet)
- **Olist Phase 07 rebuild** introduces an **Enterprise Data Warehouse on SQL Server** (Kimball
  methodology, star schema) per `docs/roadmaps/PHASE_07_ROADMAP.md`

### Power BI Layer *(re-activated via Olist Phase 07 rebuild)*

- The Power BI / semantic-model workstream is **re-activated** as part of the Olist Phase 07 rebuild
  (sprints 07.4–07.7). Earlier planning material remains historical in
  [`archive/power_bi/`](../archive/power_bi/README.md) and is **not** authoritative for the rebuild.

### Models

- ML models saved as pickle/ONNX in domain Phase 06 folders
- No model registry — portfolio project scope

### Reports

- Phase reports: `domains/*/reports/`
- Executive report: `docs/reports/Enterprise_Analytics_Phases_01_04_Report_v2.pdf`

### Documentation

- **Authoritative**: `docs/` (Charter-governed)
- **Operational**: `PROJECT_CONTEXT.md` (this document)
- **Per-domain**: `domains/*/README.md` (domain overview — a long-term doc) **and one Jupyter notebook + exported PDF per CRISP-DM phase** (Notebook-First strategy, `AGENTS.md` §9). Per-phase Markdown READMEs are not created.
- **No implementation details in Markdown** — they belong in notebooks

---

## 8. Current Technology Stack

| Category | Technologies | Version |
|----------|--------------|---------|
| **Languages** | Python | 3.12+ |
| **Environment** | venv / conda | — |
| **IDE** | VS Code | Latest |
| **Version Control** | Git + GitHub | — |
| **Data Manipulation** | pandas, numpy | ≥2.0, ≥1.24 |
| **Visualization** | matplotlib, seaborn, plotly | ≥3.7, ≥0.12, ≥5.15 |
| **Statistics** | scipy, statsmodels | ≥1.11, ≥0.14 |
| **Machine Learning** | scikit-learn | ≥1.3 |
| **NLP** | nltk, spacy, textblob | ≥3.8, ≥3.6, ≥0.17 |
| **Notebook** | jupyter, jupyterlab, ipykernel | ≥1.0, ≥4.0, ≥6.25 |
| **Code Quality** | black, flake8, isort, pylint, pytest | Latest |
| **Documentation** | nbconvert, papermill, pyyaml | Latest |
| **Data Formats** | openpyxl, pyarrow, h5py | Latest |
| **Configuration** | python-dotenv, pyyaml, toml | Latest |
| **BI** | Power BI Desktop + DAX | Latest |
| **Data Warehouse** | SQL Server (Enterprise Data Warehouse, Kimball / star schema) | Olist Phase 07 |
| **Diagrams** | PlantUML | — |

> **Reference:** [requirements.txt](../requirements.txt) — Pinned dependencies with optional advanced packages commented.

---

## 9. Active Enterprise Standards

*Reference [PROJECT_CHARTER.md](PROJECT_CHARTER.md) §29–§35 for full standards. Summary of active standards:*

| Standard | Key Rule | Reference |
|----------|----------|-----------|
| **Python** | PEP 8 via Black (88-char), Google docstrings, type hints, isort imports | Charter §29 |
| **Notebook** | 1 notebook/phase; markdown between all cells; exec summary → context → implementation → findings → recommendations | Charter §28 |
| **SQL/DAX** | UPPERCASE keywords, snake_case identifiers, CTEs, documented measures | Charter §31 |
| **ML** | Baseline first; k-fold CV (k=5); business metrics; SHAP/permutation importance; model cards | Charter §32 |
| **Power BI** | Star schema; conformed dims; DAX documented; <3s load; corporate palette | Charter §33 |
| **Visualization** | Unified MarketPulse visual identity (Olist-inspired, Light + Dark themes); titles/labels/units/source on every chart; accessible | Charter §35 |
| **Documentation** | H1→H2→H3 hierarchy; tables for data; fenced code blocks; relative links to `docs/`; Notebook-First (notebook + executive PDF) | Charter §34 |
| **Git** | Feature branches `domain/phase-task`; conventional commits; PR required for `main` | Charter §29 |

---

## 10. AI Collaboration Guide

### Standard Workflow (Before Every Major Task)

1. **Review Requirements** — Understand the task scope and acceptance criteria
2. **Review Project Status** — Read this `PROJECT_CONTEXT.md` for current state
3. **Review Charter** — Check `PROJECT_CHARTER.md` for governance, standards, methodology
4. **Recommend OpenCode Skills** — Identify applicable installed skills:
   - `data-analytics` — For pipeline/architecture diagrams
   - `data-science-expert` — For statistical/ML guidance
   - `kpi-dashboard-design` — For BI/dashboard work
   - `powerbi-modeling` / `power-bi-dax-optimization` / `power-bi-model-design-review` / `power-bi-report-design-consultation` / `power-bi-performance-troubleshooting` — For Power BI tasks
5. **Identify Assumptions** — Document any assumptions made
6. **Identify Risks** — Note technical, timeline, or quality risks
7. **Produce Implementation Plan** — Step-by-step with deliverables
8. **Wait for Approval** — When task involves scope/standards/architecture changes

### Consistency Rules

- Follow existing patterns in the repository (notebook structure, naming, folder layout)
- Reference authoritative docs in `docs/` rather than duplicating
- Use `TODO` for unknowns — never fabricate facts
- Maintain `PROJECT_CONTEXT.md` after each phase/sprint completion

---

## 11. Working Rules

| Rule | Description |
|------|-------------|
| **One notebook per CRISP-DM phase** | Each domain produces exactly 1 professional notebook per phase (10 total) |
| **Enterprise notebook template** | Every notebook follows §28 structure: Exec Summary → Business Context → Stakeholders → Objectives → KPIs → Business Questions → Methodology → Implementation → Findings → Impact → Recommendations → Phase Summary → Validation Checklist |
| **Every analysis answers a business question** | No exploratory work without documented business question traceability |
| **Every visualization supports a business decision** | No charts without purpose; all follow palette/accessibility standards |
| **No fabricated metrics** | All numbers trace to data; limitations explicitly documented |
| **Evidence-based recommendations** | Every recommendation links to a finding with statistical/business evidence |
| **Enterprise-quality documentation** | Publication-ready: professional formatting, executive summaries, business storytelling |
| **Modular code** | Reusable functions in `shared/utilities/`; no copy-paste across domains |
| **Reproducible workflows** | Fixed seeds, pinned deps, fresh env test, documented data sources |
| **Phase gate approval required** | No advancing to next CRISP-DM phase without Integration Lead sign-off (5 gates) |

---

## 12. Major Architectural Decisions

| Decision | Rationale | Status |
|----------|-----------|--------|
| **Repository structure: `docs/` authoritative, `domains/` implement** | Single source of truth for standards; domains stay focused on analytics | Active |
| **4 independent CRISP-DM cycles (domains never mixed)** | Mirrors enterprise consulting model; portfolio demonstrates breadth | Active |
| **Phase 00 explicit governance setup** | Ensures standards, RACI, risk register exist before analytics work | Complete |
| **Olist = primary enterprise BI implementation (Phase 07 rebuild)** | Enterprise Data Warehouse (SQL Server) + semantic model + Power BI; rebuilt along roadmap 07.0–07.7 | 🔄 In progress |
| **Unified MarketPulse visual identity (Light/Dark themes)** | One enterprise visual language across BI, PDFs, notebooks, diagrams, and docs | Active |
| **Local development only (no cloud)** | Zero budget; simplifies reproducibility; datasets fit in memory | Active |
| **One notebook + executive PDF per phase per domain** | Notebook-First documentation; PDF is a standalone consulting report | Active |
| **Cross-domain integration de-scoped (archive)** | Preserved in `archive/`; not part of the active roadmap | Active |
| **Shared utilities folder** | DRY principle; common functions for data loading, viz, stats across domains | Active |
| **Decision log for governance changes** | Audit trail for standards/architecture changes (TODO: create `decision_log.md`) | Pending |

---

## 13. Current Priorities

| Priority | Item | Owner | Target |
|----------|------|-------|--------|
| **P1** | Complete Instacart Phase 01 (Business Understanding) | Member 4 | Current sprint |
| **P2** | Olist Phase 07 Enterprise BI rebuild — execute sprint 07.1+ on instruction | Member 5 | Awaiting approval |
| **P3** | Review/approve Instacart Phase 01 → proceed to Phase 02 | Member 4 | On approval |
| **P4** | Marketing Funnel Phase 06 ML (future — on instruction) | Member 2 | Not active |
| **P5** | Amazon Reviews Phase 05 Statistical Analysis (future — on instruction) | Member 3 | Not active |

### Known Issues

| Issue | Impact | Status |
|-------|--------|--------|
| Previous Instacart implementation was incomplete | Not authoritative — official Phase 01–04 rebuild in progress | Rebuild strictly phase-by-phase |
| Olist Phase 07 previous artifacts historical | Not authoritative — rebuild follows approved roadmap 07.0–07.7 | Sprint 07.0 baseline approved |
| Decision log not created | No audit trail for governance changes | Create `docs/governance/decision_log.md` |

### Risks (from Charter Risk Register)

| Risk | Current Exposure | Mitigation Active |
|------|------------------|-------------------|
| PR-1: Scope creep | Medium | Phase gate enforcement active |
| PR-2: Timeline delays | Medium | 20% buffer; parallel where possible |
| POR-1: GitHub polish | Medium | Portfolio standards checklist defined |
| AR-1: ML underperformance | Medium | Baseline-first; multiple algos |
| Instacart unsupported-metric claims | High | Scope guardrails; dataset-supported measures only |

---

## 14. Future Roadmap

### Short-term (Current Sprint)

- [ ] **Instacart Phase 01** (Business Understanding) — active
- [ ] **Olist Phase 07** sprint 07.1 (Business Analysis & KPI Engineering) — on explicit instruction

### Medium-term (Next Workstreams)

- [ ] Instacart Phase 02–04 rebuild (sequentially, after approval of each phase)
- [ ] Olist Phase 07 sprints 07.2–07.7 (EDW → Semantic Model → Dashboards → Validation)
- [ ] Marketing Funnel Phase 06 (ML) — on instruction
- [ ] Amazon Reviews Phase 05 (Stats) — on instruction

### Long-term (Post-Capstone)

- [ ] Power BI Service publishing with embed tokens
- [ ] GitHub Actions CI (Black, Flake8, pytest, nbconvert)
- [ ] Sphinx/MkDocs documentation site
- [ ] Additional domains (Shopify, Walmart, etc.)
- [ ] Model deployment (FastAPI + Docker)
- [ ] Automated data freshness monitoring

---

## 15. Open TODO Items

| Category | Item | Owner | Target |
|----------|------|-------|--------|
| **Repository** | Create `docs/governance/decision_log.md` | Integration Lead | Week 2 |
| **Documentation** | Add graduation program name & supervisor to Charter | Project Lead | Week 1 |
| **Documentation** | Set target academic submission date | Project Lead | Week 1 |
| **Documentation** | Finalize GitHub repository URL | Project Lead | Week 1 |
| **Standards** | Create business question traceability matrix (per domain) | Domain Leads | Phase 01 each |
| **Automation** | GitHub Actions CI (lint, test, nbconvert) | Integration Lead | Post-capstone |
| **Automation** | Fresh environment validation script | Integration Lead | Pre-submission |
| **Portfolio** | Professional README with badges/screenshots | Integration Lead | Week 13 |
| **Portfolio** | Executive presentation deck | Integration Lead | Week 14 |

---

*End of PROJECT_CONTEXT.md — Version 1.1*

*This document is the living operational handbook. Update after every sprint, phase completion, major decision, or before important reviews.*
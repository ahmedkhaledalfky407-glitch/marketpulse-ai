# PROJECT_CHARTER.md

---

## 1. Cover Page

| Field | Value |
|-------|-------|
| **Project Name** | MarketPulse |
| **Official Title** | MarketPulse: Turning E-Commerce Data into Smarter Business Decisions |
| **Document Title** | Project Charter |
| **Version** | 1.1 |
| **Classification** | Internal — Portfolio & Academic Use |
| **Status** | Approved |
| **Date** | August 2026 |
| **Owner** | Data Team |
| **Primary Maintainer** | Project Lead |
| **Repository** | `https://github.com/[TODO: GitHub username]/marketpulse` |

---

## 2. Document Control

| Field | Value |
|-------|-------|
| **Document Version** | 1.1 |
| **Approval Status** | Approved |
| **Last Updated** | August 2026 |
| **Maintainer** | Project Lead |
| **Review Date** | After major architecture changes, governance changes, repository restructuring, or significant scope changes |
| **Change Authority** | Project Lead + Domain Leads consensus |

### Change Summary

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | July 2026 | Project Lead | Initial charter for capstone governance |
| 1.1 | August 2026 | Project Lead | Rebranded to **MarketPulse**; synchronized domain statuses (Olist Phase 07 Enterprise BI rebuild; Instacart Phase 01–04 official rebuild) |

---

## 3. Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | July 2026 | Project Lead | Initial release — consolidated governance, methodology, and standards into single SSOT |
| 1.1 | August 2026 | Project Lead | MarketPulse rebrand; Olist Phase 07 rebuild (07.0–07.7); Instacart Phase 01–04 rebuild; unified visual identity (Light/Dark themes) |

---

## 4. Executive Summary

The **MarketPulse** project is an enterprise analytics and intelligence ecosystem demonstrating how modern e-commerce businesses can transform data into insights and smarter business decisions. Built as a graduation capstone and professional portfolio project, it delivers end-to-end business intelligence across **four independent business domains** — from business understanding through statistical validation, machine learning, and executive BI delivery — following the CRISP-DM methodology.

Each domain operates as an independent consulting engagement with its own CRISP-DM cycle, governed by unified enterprise standards. **Olist Marketplace is the primary enterprise BI implementation.**

**Current Progress (as of August 2026):**
- **Olist Marketplace**: Phases 01–06 complete; **Phase 07 (Enterprise BI) is being completely rebuilt** (roadmap 07.0–07.7)
- **Marketing Funnel**: Phases 01–05 complete (Business Understanding → Statistical Analysis)
- **Amazon Reviews**: Phases 01–04 complete (Business Understanding → EDA)
- **Instacart Basket**: **Phases 01–04 official rebuild in progress** — Phase 01 (Business Understanding) is the current active work

**Key Metrics:**
- 4 independent business domains
- 10 CRISP-DM phases per domain (40 total)
- 25+ business questions defined
- 4+ ML models planned
- 4+ Power BI dashboards planned per domain
- 100% PEP8 compliance target
- 10–14 week delivery timeline

---

## 5. Document Purpose

This charter establishes the **governance foundation** for the MarketPulse project. It defines the platform's vision, scope, methodology, quality standards, and decision-making framework — serving as the single authoritative entry point for all stakeholders.

**This document does not contain** implementation procedures, code standards, SQL scripts, DAX measures, notebook outputs, charts, or model metrics. Those belong in implementation artifacts (notebooks, domain READMEs, `docs/methodology/`, `docs/governance/`).

**Scope of authority:** All project decisions, quality assessments, scope changes, and deliverable acceptance criteria trace back to this charter.

---

## 6. How to Use This Charter

| Audience | Start Here | Key Sections |
|----------|------------|--------------|
| **Recruiters / Interviewers** | Executive Summary (§4) → Vision/Mission (§9–10) → Roadmap (§40) | 4, 9, 10, 11, 12, 22, 26, 40 |
| **Academic Supervisors** | Document Purpose (§5) → Background/Problem (§7–8) → Success Criteria (§18) | 5, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18, 27 |
| **Project Contributors** | Governance Model (§20) → Decision Framework (§21) → Quality Gates (§36) → DoD (§37) | 13, 14, 19, 20, 21, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 |
| **New AI Assistants** | Document Purpose (§5) → Platform Architecture (§23) → Modules (§26) → Standards (§28–35) | 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35 |

**Navigation rule:** Each section summarizes its domain and links to the authoritative source document. When in doubt, the referenced document governs.

---

## 7. Project Background

Digital marketplaces in emerging markets generate vast behavioral, transactional, and textual data but lack unified, methodology-driven intelligence platforms. Analyses remain siloed by domain (sales, marketing, reviews, operations), limiting strategic insight. This project constructs that platform as a capstone-grade, portfolio-ready asset — proving the ability to:

- Apply CRISP-DM rigor across heterogeneous domains
- Deliver statistical analysis, machine learning, and BI from raw public datasets
- Govern a multi-domain initiative with defined roles, quality gates, and documentation standards
- Communicate insights at both technical and executive levels

---

## 8. Business Problem

> **No unified, methodology-driven analytics platform exists that integrates marketplace operations, marketing effectiveness, customer sentiment, and purchase behavior into a single governed framework suitable for executive decision-making and professional demonstration.**

Existing portfolio projects typically cover single domains, lack governance frameworks, and omit the BI delivery layer. This platform closes that gap by delivering four independent CRISP-DM cycles under unified enterprise standards, culminating in an integrated executive report.

---

## 9. Vision

> **Build a reference-grade enterprise analytics platform that demonstrates end-to-end data science competence across the full CRISP-DM lifecycle — suitable for academic submission, technical interviews, and professional portfolio presentation.**

---

## 10. Mission

> **Execute four independent domain analyses to completion (Phase 09), integrate findings into a unified executive report, and publish a GitHub repository meeting enterprise portfolio standards.**

---

## 11. Business Objectives

| ID | Objective | Target | Measure |
|----|-----------|--------|---------|
| O1 | Complete all 10 CRISP-DM phases for Olist Marketplace (reference domain) | Week 5 | Phase 09 sign-off; Quality Gate pass |
| O2 | Replicate reference architecture for Marketing Funnel, Amazon Reviews, Instacart | Weeks 6–11 | 3 domains × Phase 09 complete |
| O3 | Deliver cross-domain executive analysis & unified Power BI reporting | Week 12 | Phase 09 Integration deliverables |
| O4 | Achieve GitHub portfolio standards across all artifacts | Week 13 | [Portfolio Standards](docs/references/github_portfolio_standards.md) checklist: 100% |
| O5 | Prepare academic submission & technical interview portfolio | Week 14 | Supervisor sign-off; interview-ready narratives |
| O6 | Establish reusable enterprise templates & governance artifacts | Ongoing | All `docs/methodology/` and `docs/governance/` documents versioned |

> **Reference:** [Business Objectives](docs/methodology/business_objectives.md) — Detailed objective decomposition and success metrics.

---

## 12. Expected Business Value

| Value Stream | Description | Portfolio Evidence |
|--------------|-------------|-------------------|
| **Differentiation** | Multi-domain CRISP-DM execution exceeds typical single-domain portfolio projects | 4 complete domain folders + integration layer |
| **Methodology Proof** | Disciplined, repeatable analytics process with phase gates | Phase-gated deliverables; quality gates; RACI governance |
| **Technical Breadth** | Python analytics, statistical testing, NLP, ML, Power BI, Git workflow | Notebooks, dashboards, models, repository |
| **Communication** | Executive summaries, stakeholder-ready dashboards, technical deep-dives | Presentation deck; executive report; notebook storytelling |
| **Reusability** | Templates, standards, governance artifacts transfer to future roles | `shared/`, `docs/methodology/`, `docs/governance/` |
| **Academic Rigor** | Hypothesis testing, assumption validation, limitation documentation | Statistical analysis phases; data governance framework |

---

## 13. Project Scope

### In Scope

| Category | Included |
|----------|----------|
| **Domains** | Olist Marketplace, Marketing Funnel, Amazon Reviews, Instacart Basket |
| **Methodology** | Full 10-phase CRISP-DM per domain (Phase 00–09) |
| **Analytics** | Descriptive, diagnostic, predictive (ML), prescriptive (recommendations) |
| **BI Delivery** | Power BI Desktop dashboards per domain + executive integration |
| **Documentation** | Phase reports, notebooks, data dictionaries, executive summaries |
| **Governance** | RACI, risk register, quality framework, data governance, standards |
| **Publication** | GitHub repository (portfolio-ready), presentation deck, final report |
| **Academic** | Capstone submission per program requirements |

### Out of Scope

| Category | Excluded | Rationale |
|----------|----------|-----------|
| **Production Deployment** | CI/CD, containerization, scheduling, monitoring | Portfolio focus; no operational SLA |
| **Real-Time / Streaming** | Kafka, Flink, real-time dashboards | Batch analytics scope; datasets are historical |
| **Custom ML Ops** | Model registry, A/B testing, feature store | scikit-learn baseline models sufficient |
| **Vendor Procurement** | Cloud credits, licensed tools, external data | Zero-budget constraint; public datasets only |
| **Organizational Change** | Stakeholder training, adoption programs | No live business users |
| **Advanced NLP** | Fine-tuned transformers, custom embeddings | spaCy/TextBlob baseline sufficient for portfolio |
| **Mobile / Embedded BI** | Power BI Mobile, embedded analytics | Desktop publishing meets portfolio need |

> **Reference:** Domain folders under `domains/*/README.md` for per-domain scope detail.

---

## 14. Out of Scope (Explicit)

Unless explicitly requested, the following will **not** be introduced:

- Apache Spark / Kafka / Airflow / Docker / Kubernetes
- Cloud ETL pipelines or data engineering infrastructure
- Production ML serving infrastructure (model registry, feature store, A/B testing)
- Cloud data warehouses (Snowflake, BigQuery, Redshift)
- Real-time streaming analytics

---

## 15. Assumptions

| ID | Assumption | Validation |
|----|------------|------------|
| A1 | All datasets publicly available on Kaggle/Stanford SNAP with stable access | Verified at project start |
| A2 | Datasets fully anonymized; no PII processing required | Confirmed via [Data Governance](docs/governance/data_governance.md) |
| A3 | Academic use of CC BY-NC-SA datasets is compliant | License review completed |
| A4 | 5-person team capacity sufficient for 10–14 week timeline | Baseline velocity established in Phase 00 |
| A5 | Power BI Desktop (free) meets all visualization requirements | Confirmed; Service publishing optional |
| A6 | VS Code + venv provides adequate development environment | Team consensus |
| A7 | GitHub public repository satisfies portfolio visibility needs | Aligned with [Portfolio Standards](docs/references/github_portfolio_standards.md) |

> **Reference:** [Assumptions Log](docs/governance/assumptions_log.md) — Full 25-assumption register with validation status.

---

## 16. Constraints

| ID | Constraint | Impact |
|----|------------|--------|
| C1 | **Timeline**: 10–14 weeks fixed (academic calendar) | Drives phase durations; no extension |
| C2 | **Team**: 5 members fixed; no additional resources | Workload balanced via RACI; Integration Lead absorbs overflow |
| C3 | **Budget**: $0 — only free/open-source tools | Tool selection limited to Python ecosystem + Power BI Desktop |
| C4 | **Data**: Historical only (2016–2018 for Olist); no live feeds | Analysis is retrospective; no forecasting validation |
| C5 | **Environment**: Local development only; no cloud compute | Limits dataset size handling; sampling strategies documented |
| C6 | **Academic Requirements**: Must satisfy capstone rubric | Deliverable format partially prescribed |

> **Reference:** [Risk Register](docs/governance/risk_register.md) — Constraints mapped to risk mitigations (PR-2, TR-3, TR-5).

---

## 17. Risks & Mitigations

Top 10 risks by score (Impact × Probability) from the 20-risk register:

| Risk ID | Risk | Score | Level | Mitigation Summary | Owner |
|---------|------|-------|-------|-------------------|-------|
| PR-1 | Scope creep during analysis phases | 9 | High | Strict business-question traceability; phase gate enforcement | Integration Lead |
| PR-2 | Phase delays cascade to timeline | 9 | High | 20% buffer in roadmap; parallel domain work where possible | Integration Lead |
| DR-1 | Missing values require extensive imputation | 8 | Medium | Documented imputation strategies per domain; sensitivity analysis | Domain Leads |
| DR-3 | Limited time period (2016–2018) restricts trend validity | 8 | Medium | Explicit limitation statements; focus on patterns not extrapolation | Domain Leads |
| AR-4 | Insights not actionable for business stakeholders | 6 | Medium | Business question framework in Phase 01; validation checkpoints | Domain Leads |
| POR-1 | GitHub presentation lacks professional polish | 6 | Medium | Portfolio standards checklist; peer review; external feedback | Integration Lead |
| TR-4 | Git merge conflicts during parallel development | 6 | Medium | Branch strategy (domain branches); daily sync; PR reviews | All |
| PR-4 | Inconsistent quality across domain leads | 6 | Medium | Quality Framework templates; peer review mandate; Integration Lead QA | Integration Lead |
| DR-2 | Data quality issues (inconsistent formats, typos) | 6 | Medium | Phase 02 data quality reports; standardized cleaning functions | Domain Leads |
| AR-1 | ML models underperform naive baselines | 6 | Medium | Baseline-first approach; multiple algorithms; business plausibility check | Domain Leads |

> **Reference:** [Risk Register](docs/governance/risk_register.md) — Full 20-risk register with mitigation plans, owners, and status tracking.

---

## 18. Success Criteria

| Criterion | Definition | Measurement |
|-----------|------------|-------------|
| **SC-1: Methodology Completion** | All 4 domains reach Phase 09 with signed-off deliverables | Phase gate checklist: 100% pass per domain |
| **SC-2: Quality Gates** | Every phase passes peer review + Integration Lead sign-off | Review records in `domains/*/reports/` |
| **SC-3: Portfolio Standards** | Repository meets [GitHub Portfolio Standards](docs/references/github_portfolio_standards.md) | Automated + manual checklist: 100% |
| **SC-4: Cross-Domain Integration** | Phase 09 delivers executive report + unified dashboard insights | Integration artifacts in `integration/` |
| **SC-5: Academic Submission** | Capstone package accepted by supervisor | Formal sign-off |
| **SC-6: Interview Readiness** | Any domain discussable end-to-end in 30-min technical interview | Self-assessment + mock interview |
| **SC-7: Reproducibility** | All notebooks execute cleanly in fresh environment | `requirements.txt` + `environment.yml` validation |
| **SC-8: Documentation Completeness** | No missing phase notebooks (`.ipynb`) or their exported PDF reports; data dictionaries and executive summaries present (as notebook sections / PDF deliverables) | Audit against [Quality Framework](docs/methodology/quality_framework.md) + Notebook-First strategy (`AGENTS.md` §9) |

---

## 19. Stakeholders

| Stakeholder | Interest | Influence | Engagement |
|-------------|----------|-----------|------------|
| **Team Members (5)** | Delivery, learning, portfolio | High | Daily/weekly |
| **Academic Supervisor** | Capstone compliance, rigor | High | Phase gate reviews |
| **Recruiters / Hiring Managers** | Portfolio evidence of competence | Medium | Repository + presentation |
| **Technical Interviewers** | Depth validation | Medium | Interview artifacts |
| **Open Source Community** | Reusable templates, standards | Low | Public repository |

> **Reference:** [Stakeholder Analysis](docs/methodology/stakeholder_analysis.md) — Detailed profiles, interest matrix, communication plan, and engagement strategy.

---

## 20. Governance Model

### Team Roles

| Role | Member | Accountability |
|------|--------|----------------|
| **Domain Lead — Olist** | Member 1 | Phases 01–08 execution for Olist Marketplace |
| **Domain Lead — Marketing** | Member 2 | Phases 01–08 execution for Marketing Funnel |
| **Domain Lead — Amazon** | Member 3 | Phases 01–08 execution for Amazon Reviews |
| **Domain Lead — Instacart** | Member 4 | Phases 01–08 execution for Instacart Basket |
| **Integration Lead** | Member 5 | **Governance, QA, BI, Documentation, Cross-domain Integration, Phase 00 & 09** |

### Decision Authority

| Decision Type | Authority | Escalation |
|---------------|-----------|------------|
| Technical implementation (code, models, viz) | Domain Lead | Integration Lead |
| Architecture, standards, cross-domain | Integration Lead | Full Team |
| Quality standards, definitions of done | Integration Lead | Full Team |
| Timeline changes, scope changes | Full Team Consensus | Academic Supervisor |
| Resource allocation (within team) | Integration Lead | Full Team |

### Escalation Path (4 Levels)

```mermaid
flowchart TD
    A[Team Member] --> B[Domain Lead]
    B --> C[Integration Lead]
    C --> D[Full Team Discussion]
    D --> E[Academic Supervisor\nif required]
```

### Communication Cadence

| Forum | Frequency | Participants | Purpose |
|-------|-----------|--------------|---------|
| Daily Standup (async) | Daily | All | Progress, blockers, sync |
| Weekly Progress Review | Weekly | All | Phase status, risk review, decisions |
| Phase Gate Review | End of phase | All + Supervisor (invited) | Deliverable acceptance, quality gate |
| Code Review | Per PR | Author + 1 reviewer | Quality, standards, knowledge share |

> **Reference:** [RACI Matrix](docs/methodology/raci_matrix.md) — Full 35-task RACI with Responsible/Accountable/Consulted/Informed per phase.

---

## 21. Decision Framework

### Change Control (Lightweight)

1. **Propose** — GitHub Issue with impact assessment (scope, timeline, quality)
2. **Assess** — Integration Lead evaluates; Domain Lead(s) consulted
3. **Decide** — Full Team consensus for scope/timeline; Integration Lead for standards
4. **Record** — Decision logged in `docs/governance/decision_log.md` (TODO: create)
5. **Communicate** — Update affected artifacts; notify stakeholders

### Change Control Principles

- Changes to `docs/` (standards, governance) require Integration Lead approval + team consensus
- Changes to domain implementations follow domain-specific Phase Gate process
- No changes to approved Phase deliverables without Phase Gate re-review

---

## 22. High-Level Solution Overview

End-to-end flow from raw data to executive intelligence:

```mermaid
flowchart LR
    subgraph Data["Data Layer"]
        D1[(Kaggle / SNAP\nRaw Datasets)]
    end
    subgraph Processing["Processing Layer\n(Phases 02–03)"]
        P1[Data Understanding\nQuality Assessment]
        P2[Data Preparation\nCleaning / Feature Eng.]
    end
    subgraph Analysis["Analysis Layer\n(Phases 04–06)"]
        A1[Exploratory Analysis\nUni/Bi/Multi-variate]
        A2[Statistical Analysis\nHypothesis Testing]
        A3[Machine Learning\nModeling / Evaluation]
    end
    subgraph Intelligence["Intelligence Layer\n(Phases 07–08)"]
        I1[Power BI Dashboards\nKPIs / Visualizations]
        I2[Business Insights\nFindings / Recommendations]
    end
    subgraph Integration["Integration Layer\n(Phase 09)"]
        X1[Cross-Domain Analysis]
        X2[Executive Reporting]
        X3[Portfolio Publication]
    end

    D1 --> P1 --> P2 --> A1 --> A2 --> A3 --> I1 --> I2 --> X1 --> X2 --> X3
```

> **Reference:** [README.md](../README.md) — Project architecture diagram and technology stack.

---

## 23. Platform Architecture

```mermaid
flowchart TB
    subgraph Sources["Data Sources"]
        S1[Olist E-Commerce\n9 tables, 100K+ orders]
        S2[Marketing Funnel\nLeads, conversions]
        S3[Amazon Reviews\n568K reviews, NLP]
        S4[Instacart Baskets\n3M orders, association]
    end

    subgraph Platform["Analytics Platform\n(Python / Jupyter)"]
        direction TB
        PL1[Data Understanding\nProfiling, Quality]
        PL2[Data Preparation\nCleaning, Features]
        PL3[EDA & Statistics\nViz, Hypothesis Tests]
        PL4[Machine Learning\nModels, Evaluation]
    end

    subgraph BI["Business Intelligence\n(Power BI Desktop)"]
        BI1[Semantic Models\nStar Schema, DAX]
        BI2[Domain Dashboards\n4 × Interactive]
        BI3[Executive Dashboard\nCross-Domain KPIs]
    end

    subgraph Outputs["Governed Outputs"]
        O1[Phase Reports\nNotebooks, Markdown]
        O2[Data Dictionaries\nLineage, Quality]
        O3[Executive Report\nIntegrated Insights]
        O4[GitHub Repository\nPortfolio Publication]
        O5[Presentation Deck\nDefense/Interview]
    end

    Sources --> Platform --> BI --> Outputs
    Platform --> Outputs
```

**Layers:**
1. **Data Sources** — Public, anonymized, static snapshots
2. **Analytics Platform** — Python/Jupyter; all CRISP-DM Phases 01–06
3. **Business Intelligence** — Enterprise Data Warehouse (SQL Server) + Power BI; semantic modeling, dashboards (Phase 07 — Olist rebuild in progress)
4. **Governed Outputs** — Phase deliverables, executive artifacts, portfolio publication (Phases 08–09)

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) — Folder structure and naming conventions implementing this architecture.

---

## 24. Technology Stack

| Category | Technologies | Version | Purpose |
|----------|--------------|---------|---------|
| **Core Language** | Python | 3.12+ | Primary analytics runtime |
| **Environment** | venv / conda | — | Reproducible isolation |
| **IDE** | VS Code | Latest | Development, debugging, Git |
| **Version Control** | Git + GitHub | — | Collaboration, portfolio |
| **Data Manipulation** | pandas, numpy | ≥2.0, ≥1.24 | Core data structures |
| **Visualization** | matplotlib, seaborn, plotly | ≥3.7, ≥0.12, ≥5.15 | Static & interactive charts |
| **Statistics** | scipy, statsmodels | ≥1.11, ≥0.14 | Hypothesis tests, modeling |
| **Machine Learning** | scikit-learn | ≥1.3 | Supervised/unsupervised ML |
| **NLP** | nltk, spacy, textblob | ≥3.8, ≥3.6, ≥0.17 | Sentiment, text processing |
| **Notebook** | jupyter, jupyterlab, ipykernel | ≥1.0, ≥4.0, ≥6.25 | Analysis environment |
| **Code Quality** | black, flake8, isort, pylint, pytest | Latest | Formatting, linting, testing |
| **Documentation** | nbconvert, papermill, pyyaml | Latest | Notebook automation, config |
| **Data Formats** | openpyxl, pyarrow, h5py | Latest | Excel, Parquet, HDF5 I/O |
| **Configuration** | python-dotenv, pyyaml, toml | Latest | Environment, config |
| **BI** | Power BI Desktop | Latest | Dashboard development |

> **Reference:** [requirements.txt](../requirements.txt) — Pinned dependencies with optional advanced analytics packages (xgboost, lightgbm, mlxtend) commented for future use.

---

## 25. Repository Architecture

```text
marketpulse/
├── README.md                          # Project overview (this charter = governance entry point)
├── PROJECT_CHARTER.md                 # <-- THIS DOCUMENT
├── PROJECT_CONTEXT.md                 # AI assistant context
├── LICENSE                            # MIT
├── requirements.txt                   # Python dependencies
├── environment.yml                    # Conda environment (optional)
├── docs/                              # Governance & methodology (authoritative)
│   ├── methodology/
│   │   ├── crisp_dm_guide.md          # CRISP-DM adaptation details
│   │   ├── quality_framework.md       # Quality standards, gates, checklists
│   │   ├── raci_matrix.md             # Full RACI (35 tasks)
│   │   ├── business_objectives.md     # Objective decomposition
│   │   ├── business_questions.md      # 25+ documented questions
│   │   ├── kpi_definitions.md         # 20+ KPIs with calculations
│   │   ├── project_roadmap.md         # Weekly plan, buffers, critical path
│   │   └── stakeholder_analysis.md    # Profiles, matrix, comms plan
│   ├── governance/
│   │   ├── risk_register.md           # 20 risks, scores, mitigations, owners
│   │   ├── data_governance.md         # Privacy, ethics, bias, licenses, reproducibility
│   │   ├── enterprise_standards.md    # Naming, code, notebook, folder, viz conventions
│   │   ├── assumptions_log.md         # 25 assumptions, validation status
│   │   └── decision_log.md            # Change decisions (TODO)
│   ├── references/
│   │   └── github_portfolio_standards.md
│   └── ... (proposal, methodology, governance, reports, references)
├── domains/                           # Domain implementations (4 × CRISP-DM cycles)
│   ├── olist_marketplace/
│   ├── olist_marketing_funnel/
│   ├── amazon_reviews_analytics/
│   └── instacart/
├── archive/                           # Superseded work (integration, power_bi) — see archive/README.md
└── shared/                            # Reusable templates & utilities
    ├── notebook_templates/
    └── utilities/
```

**Governance Rule:** `docs/` contains **authoritative standards**; domain folders **implement** them. Changes to standards require Integration Lead approval + team consensus.

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) — Complete folder/file naming conventions and structure rationale.

---

## 26. Platform Modules

| Module | Dataset | Records | Period | Key Questions | Current Phase | Phases Complete |
|--------|---------|---------|--------|---------------|---------------|-----------------|
| **Olist Marketplace** | Brazilian E-Commerce (Kaggle) | 100K+ orders | 2016–2018 | Sales drivers, customer segments, seller performance, delivery reliability | **Phase 07 (Enterprise BI)** — rebuild in progress (07.0–07.7) | 01–06 ✅ |
| **Marketing Funnel** | Olist Marketing Funnel (Kaggle) | Leads → Conversions | 2017–2018 | Lead quality, conversion bottlenecks, CAC, channel ROI | **Phase 05 (Stats)** — complete | 01–05 ✅ |
| **Amazon Reviews** | Fine Food Reviews (SNAP/Kaggle) | 568K reviews | 1999–2012 | Sentiment drivers, rating predictors, review helpfulness, temporal trends | **Phase 04 (EDA)** — complete | 01–04 ✅ |
| **Instacart Basket** | Market Basket Analysis (Kaggle) | 3M orders, 200K users | 2017 | Purchase frequency, product affinity, reorder prediction, customer cohorts | **Phase 01 (Business Understanding)** — official rebuild in progress | 01–04 🔄 rebuild |

**Domain Independence:** Each domain executes Phases 01–08 autonomously per the RACI. Integration Lead owns Phase 00 (this charter) and Phase 09 (cross-domain). Datasets are never mixed across domains.

**Progress Summary:**
- Olist Marketplace is the **primary enterprise BI implementation** — Phases 01–06 complete; Phase 07 (Enterprise BI) is being completely rebuilt along roadmap 07.0–07.7
- Marketing Funnel has completed through Statistical Analysis (Phase 05)
- Amazon Reviews has completed through EDA (Phase 04)
- Instacart is undergoing its **official Phase 01–04 rebuild**; Phase 01 (Business Understanding) is the current active work

> **Reference:** `domains/*/README.md` — Per-domain scope, data dictionary, and phase status.

---

## 27. CRISP-DM Methodology

### Why CRISP-DM

- Industry-standard, non-proprietary, lifecycle-complete
- Maps naturally to academic capstone phases
- Provides credible methodology narrative for interviews
- Supports both exploratory and confirmatory analytics

### 10-Phase Mapping (Standard CRISP-DM 6 Phases → Project 10 Phases)

| Project Phase | CRISP-DM Phase | Focus | Key Deliverable |
|---------------|----------------|-------|-----------------|
| **00** | *(Pre-phase)* | Project Planning | Charter, RACI, Standards, Repo |
| **01** | Business Understanding | Objectives, Success Criteria | Business Objectives Doc |
| **02** | Data Understanding | Collection, Profiling, Quality | Data Quality Report |
| **03** | Data Preparation | Selection, Cleaning, Features | Cleaned Datasets + Data Dictionary |
| **04** | Exploratory Data Analysis | Uni/Bi/Multi-variate, Temporal | EDA Notebook + Visualizations |
| **05** | Statistical Analysis | Descriptive, Inferential, Hypothesis | Statistical Analysis Report |
| **06** | Modeling (ML) | Selection, Training, Evaluation | ML Models + Evaluation Artifacts |
| **07** | Business Intelligence | EDW, Semantic Model, Dashboards | Enterprise BI Solution (Olist Phase 07 rebuild) |
| **08** | Business Understanding (Insights) | Findings, Recommendations | Executive Summary + Action Items |
| **09** | *(Post-phase)* | Cross-Domain Integration | Executive Report + Portfolio |

### Adaptations from Standard CRISP-DM

| Adaptation | Rationale |
|------------|-----------|
| Phase 00 added | Explicit governance setup for team project |
| Phase 07 = Enterprise BI (EDW + Power BI) | Olist is the primary enterprise BI implementation; rebuilt along roadmap 07.0–07.7 |
| Phase 08 = Insights synthesis | Separates insight generation from BI implementation |
| Phase 09 = Integration | Multi-domain value unique to this project |
| No iterative cycling in charter | Time-boxed academic delivery; iterations within phases via peer review |

> **Reference:** [CRISP-DM Guide](docs/methodology/crisp_dm_guide.md) — Detailed phase activities, templates, and tailoring guidelines.

---

## 28. Notebook Standard

**Rule:** Each CRISP-DM phase produces exactly **ONE professional notebook** per domain.

### Required Notebook Structure

| Section | Required | Description |
|---------|----------|-------------|
| **Executive Summary** | ✅ | 2–3 sentence overview of purpose and findings |
| **Business Context** | ✅ | Why this analysis matters |
| **Stakeholders** | ✅ | Who cares about the results |
| **Business Objectives** | ✅ | What we're trying to achieve |
| **KPIs** | ✅ | Measurable success indicators |
| **Business Questions** | ✅ | Specific questions this phase answers |
| **Methodology** | ✅ | Approach and rationale |
| **Technical Implementation** | ✅ | Main analysis work |
| **Business Findings** | ✅ | Business-focused findings |
| **Business Impact** | ✅ | What the findings mean for the business |
| **Recommendations** | ✅ | Actionable next steps |
| **Phase Summary** | ✅ | Summary and implications |
| **Validation Checklist** | ✅ | Quality gate verification |

### Quality Requirements

- Markdown cells between **every** code cell
- Explain **what** the next code block does and **why** (business context)
- Professional visualizations (titles, labels, legends, source, palette-compliant)
- Insights trace to business questions
- Limitations explicitly acknowledged

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) §6–7 (Notebook structure, markdown conventions); [Quality Framework](docs/methodology/quality_framework.md) §2–3 (Notebook quality standards, checklists).

---

## 29. Enterprise Standards

| Standard | Requirement | Tool/Enforcement |
|----------|-------------|------------------|
| **Style** | PEP 8 (Black formatter, 88-char line) | `black .` + `flake8` pre-commit |
| **Naming** | snake_case (vars, funcs, files); PascalCase (classes); UPPER_SNAKE (constants) | `enterprise_standards.md` §2–3 |
| **Type Hints** | Function signatures; public APIs | `mypy` (strict optional) |
| **Docstrings** | Google style — all public functions/classes | Lint check |
| **Imports** | Stdlib → Third-party → Local; grouped, alphabetized | `isort` |
| **Git** | Feature branches (`domain/phase-task`); conventional commits; PR required for `main` | Branch protection (TODO) |
| **Notebooks** | Executed top-to-bottom; outputs cleared for commit; markdown between code cells | `nbconvert --ClearOutputPreprocessor.enabled=True` |
| **Reproducibility** | Random seeds set; `requirements.txt` pinned; environment documented | `environment.yml` + `requirements.txt` |

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) — Complete naming conventions, folder structure, code standards, markdown conventions, visualization palette, Git conventions.

---

## 30. Development Standards

| Practice | Standard |
|----------|----------|
| **Modularity** | Reusable functions in `shared/utilities/`; no copy-paste across domains |
| **Configuration** | No hardcoded values — use constants, config files, environment variables |
| **Error Handling** | Appropriate try/except; logging over print; fail fast on data integrity |
| **Testing** | Unit tests for utilities (`pytest` in `shared/utilities/tests/`); coverage >80% target |
| **Documentation** | Every function has docstring; every notebook follows §28 structure; every phase delivers one notebook (`.ipynb`) + one exported PDF report (Notebook-First strategy, `AGENTS.md` §9) |

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) §1–3, §8; [Quality Framework](docs/methodology/quality_framework.md) §1–2.

---

## 31. SQL Standards

*Applicable when SQL is used for data preparation or Power BI semantic model DAX.*

| Rule | Standard |
|------|----------|
| **Formatting** | Keywords UPPERCASE; identifiers snake_case; 4-space indent |
| **Naming** | Tables: `fact_*`, `dim_*`; Columns: snake_case; Measures: `[Measure Name]` |
| **CTEs** | Prefer CTEs over nested subqueries; one CTE per logical step |
| **Performance** | Avoid `SELECT *`; explicit columns; leverage query folding in Power BI |
| **Documentation** | Header comment: purpose, author, date, data sources, assumptions |

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) — Extend as needed for DAX measures in `power_bi/semantic_model/MEASURES.md` (TODO).

---

## 32. Machine Learning Standards

| Principle | Practice |
|-----------|----------|
| **Baseline First** | Dummy/heuristic baseline before any ML |
| **Validation** | Stratified k-fold CV (k=5 minimum); no data leakage |
| **Metrics** | Business-aligned (precision@k, MAE, F1) not just accuracy |
| **Explainability** | Feature importance (permutation/SHAP); partial dependence for key models |
| **Documentation** | Model card: purpose, data, metrics, limitations, intended use |

> **Reference:** [Quality Framework](docs/methodology/quality_framework.md) §4 (ML quality standards, checklists); [Enterprise Standards](docs/governance/enterprise_standards.md) §4–5.

---

## 33. Power BI Standards

| Area | Standard |
|------|----------|
| **Modeling** | Star schema; conformed dimensions across domains where possible |
| **DAX** | Measures documented in `power_bi/semantic_model/MEASURES.md` (TODO) |
| **Performance** | Aggregations for large tables; query folding; <3s visual load |
| **Design** | Consistent layout grid; corporate palette (§35); accessibility (contrast, color-blind safe) |
| **Governance** | Integration Lead owns semantic model; Domain Leads provide requirements |

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) §5 (Visualization standards, color palettes); [Quality Framework](docs/methodology/quality_framework.md) §5 (BI checklist).

---

## 34. Documentation Standards

| Artifact | Standard | Template Location |
|----------|----------|-------------------|
| **Phase Notebook** | Business Context → Objectives → Methodology → Implementation → Code → Analysis → Viz → Business Interpretation → Conclusions → Recommendations (when applicable); exportable to a professional PDF | `shared/notebook_templates/phase_template.ipynb` |
| **Phase Deliverable (PDF)** | Exported professional PDF from the phase notebook — primary stakeholder-facing deliverable (per-phase Markdown READMEs are not created) | Export from `shared/notebook_templates/phase_template.ipynb` |
| **Data Dictionary** | Table, Column, Type, Description, Source, Quality Notes | `domains/*/02_data_understanding/data_documentation/` |
| **Executive Summary** | Section within the phase notebook; rendered into the exported PDF (Context → Approach → Key Findings → Recommendations → Next Steps) | notebook + PDF (`shared/notebook_templates/phase_template.ipynb`) |
| **Markdown** | H1→H2→H3 hierarchy; tables for structured data; fenced code blocks; badges in root README only | `enterprise_standards.md` §6 |

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) — Notebook structure, markdown conventions, and the Notebook-First (notebook + PDF) documentation requirements.

---

## 35. Visualization Standards

| Element | Requirement |
|---------|-------------|
| **Palette** | Business palette: primary `#2E86AB`, secondary `#A23B72`, accent `#F18F01`, semantic green/amber/red |
| **Chart Selection** | Bar/line (trends); scatter (relationships); heatmap (correlation); treemap (composition) |
| **Standards** | Title, axis labels, units, source, last-updated on every chart |
| **Accessibility** | No red/green together; patterns + color; alt-text for portfolio exports |
| **Resolution** | ≥100 DPI for reports; consistent figure sizing (12×6 standard, 10×10 heatmaps) |

> **Reference:** [Enterprise Standards](docs/governance/enterprise_standards.md) §4–5 (Visualization standards, color palettes, chart types by use case); [Quality Framework](docs/methodology/quality_framework.md) §3 (Visualization quality standards).

---

## 36. Quality Gates & Definition of Done

### Phase Quality Gates (All Phases 01–09)

| Gate | Criteria |
|------|----------|
| **G1: Completeness** | All required deliverables present per §18 |
| **G2: Standards Compliance** | Code (Black/Flake8), Notebook (structure), Viz (palette/labels), Docs (template) |
| **G3: Peer Review Passed** | Reviewer sign-off in PR or review record |
| **G4: Integration Lead Acceptance** | Quality Framework checklist complete |
| **G5: Reproducibility Verified** | Notebook runs clean in fresh env (spot-check) |

### Definition of Done (Per Artifact Type)

| Artifact | DoD |
|----------|-----|
| **Notebook** | Executes top-to-bottom; no errors; markdown explains every step; outputs cleared; follows template |
| **Visualization** | Title, labels, legend, source, palette-compliant, accessible, insight-annotated |
| **Model** | Baseline comparison; CV metrics; feature importance; limitations documented; pickle/ONNX saved |
| **Dashboard** | Data model valid; measures documented; filters work; mobile layout acceptable; published to `.pbix` |
| **Report** | Exec summary; methodology traceable; findings evidence-based; limitations explicit; actionable recs |
| **Repository** | All phases committed; `README.md` current; no large binaries in Git; `.gitignore` correct |

> **Reference:** [Quality Assurance Framework](docs/methodology/quality_framework.md) — Full gate procedures, review timelines (24h code, 48h docs), and quantitative metrics (coverage >80%, PEP8 100%).

---

## 37. Validation Strategy

| Validation Dimension | Approach | Evidence |
|----------------------|----------|----------|
| **Technical Correctness** | Peer code review; unit tests for utilities (`pytest` in `shared/utilities/tests/`) | PR reviews; test reports |
| **Statistical Rigor** | Assumption testing (normality, homoscedasticity, independence); non-parametric alternatives; effect sizes + CIs | Phase 05 reports |
| **ML Validity** | Temporal splits where applicable; leakage checks; calibration plots; baseline comparison | Phase 06 model cards |
| **Business Relevance** | Phase 01 business questions traced to Phase 08 recommendations; stakeholder (supervisor) validation | Traceability matrix (TODO) |
| **Reproducibility** | `requirements.txt` + `environment.yml`; fresh env test; seeds fixed; data download scripted | CI validation (TODO) |
| **Ethical Compliance** | Bias checklist (selection, survivorship, temporal, geographic); privacy audit; license compliance | [Data Governance](docs/governance/data_governance.md) §3–4 |
| **Portfolio Quality** | [GitHub Portfolio Standards](docs/references/github_portfolio_standards.md) checklist | Pre-submission audit |

> **Reference:** [Data Governance](docs/governance/data_governance.md) — Ethics, bias, reproducibility, license compliance frameworks.

---

## 38. Enterprise Reporting Strategy

### Principle

Each analytics module is developed **independently** with its own CRISP-DM cycle and validated deliverables. After all modules complete, **one Enterprise Executive Report** consolidates validated KPIs, insights, visualizations, and recommendations.

### Reuse Rules

- Previously validated analyses are **reused** whenever possible (no re-analysis)
- Cross-domain insights reference original domain Phase 08 deliverables
- Executive dashboards consume domain semantic models via conformed dimensions

### Deliverables

| Artifact | Location | Owner |
|----------|----------|-------|
| Domain Phase 08 Reports | `domains/*/08_business_insights/` | Domain Leads |
| Cross-Domain Analysis | `integration/cross_domain_analysis/` | Integration Lead |
| Executive Report | `integration/executive_reporting/` | Integration Lead |
| Final Business Report | `integration/final_business_report/` | Integration Lead |
| Executive Presentation | `docs/presentation/` | Integration Lead |

---

## 39. Long-Term Roadmap

### Capstone Timeline (10–14 Weeks)

```mermaid
gantt
    title MarketPulse — Capstone Roadmap (Actual Progress)
    dateFormat  YYYY-MM-DD
    axisFormat  %W

    section Phase 00
    Project Planning       :done, p00, 2026-07-01, 3d
    
    section Olist (Reference)
    Phase 01-06 Complete   :done, p01_olist_done, after p00, 28d
    Phase 07 BI (Rebuild)  :active, p07_olist, after p01_olist_done, 21d
    Phase 08 Insights      :p08_olist, after p07_olist, 7d

    section Marketing Funnel
    Phase 01-05 Complete   :done, p01_mkt_done, after p01_olist_done, 14d
    Phase 06 ML            :p06_mkt, after p01_mkt_done, 7d
    Phase 08 Insights      :p08_mkt, after p06_mkt, 7d

    section Amazon Reviews
    Phase 01-04 Complete   :done, p01_amz_done, after p01_mkt_done, 10d
    Phase 05 Stats         :p05_amz, after p01_amz_done, 7d
    Phase 06 ML            :p06_amz, after p05_amz, 7d
    Phase 08 Insights      :p08_amz, after p06_amz, 7d

    section Instacart
    Phase 01 (Active)      :active, p01_ins, after p01_amz_done, 7d
    Phase 02-04 Rebuild    :p02_ins, after p01_ins, 14d
    Phase 05 Stats         :p05_ins, after p02_ins, 7d
    Phase 06 ML            :p06_ins, after p05_ins, 7d
    Phase 08 Insights      :p08_ins, after p06_ins, 7d
    
    section Integration
    Phase 09 Cross-Domain  :p09, after p08_olist, 10d
    Portfolio Finalization :portfolio, after p09, 7d
    Academic Submission    :submit, after portfolio, 0d
```

### Milestones

| Milestone | Target | Criteria | Status |
|-----------|--------|----------|--------|
| **M1** | Week 1 | Charter + Standards + Repo approved | ✅ Complete |
| **M2** | Week 4–5 | Olist Phases 01–06 complete (reference domain) | ✅ Complete |
| **M3** | Week 6–8 | Olist Phase 07 Enterprise BI rebuild (07.0–07.7) | 🔄 Rebuild in progress |
| **M4** | Week 7–8 | Marketing Funnel complete | ⏳ Phase 05 done |
| **M5** | Week 10–11 | Amazon Reviews complete | ⏳ Phase 04 done |
| **M6** | Week 12–14 | Instacart Phase 01–04 rebuild complete | 🔄 Phase 01 active |
| **M7** | Week 14–15 | Integration + Portfolio + Submission | ⏳ Pending |

### Post-Capstone Enhancements (Future)

| Enhancement | Value | Effort |
|-------------|-------|--------|
| Power BI Service publishing + embed tokens | Live portfolio dashboards | Low |
| GitHub Actions CI (lint, test, nbconvert) | Automated quality | Medium |
| Sphinx/MkDocs documentation site | Professional docs portal | Medium |
| Additional domains (Shopify, Walmart, etc.) | Breadth demonstration | High |
| Model deployment (FastAPI + Docker) | MLOps showcase | High |
| Automated data freshness monitoring | Data ops maturity | Medium |

> **Reference:** [Project Roadmap](docs/methodology/project_roadmap.md) — Detailed weekly plan with buffer allocations.

---

## 40. References

| Document | Path | Purpose |
|----------|------|---------|
| **Quality Assurance Framework** | `docs/methodology/quality_framework.md` | Standards, checklists, review process, metrics |
| **RACI Matrix** | `docs/methodology/raci_matrix.md` | Full responsibility assignment (35 tasks) |
| **Risk Register** | `docs/governance/risk_register.md` | 20 risks, scores, mitigations, owners |
| **Data Governance** | `docs/governance/data_governance.md` | Privacy, ethics, bias, licenses, reproducibility |
| **Enterprise Standards** | `docs/governance/enterprise_standards.md` | Naming, code, notebook, folder, viz conventions |
| **CRISP-DM Guide** | `docs/methodology/crisp_dm_guide.md` | Phase activities, templates, tailoring |
| **Business Objectives** | `docs/methodology/business_objectives.md` | Objective decomposition, success metrics |
| **GitHub Portfolio Standards** | `docs/references/github_portfolio_standards.md` | Repository readiness checklist |
| **Project Roadmap** | `docs/methodology/project_roadmap.md` | Weekly plan, buffers, resource allocation |
| **Stakeholder Analysis** | `docs/methodology/stakeholder_analysis.md` | Profiles, matrix, communication plan |
| **Business Questions** | `docs/methodology/business_questions.md` | 25+ documented questions |
| **KPI Definitions** | `docs/methodology/kpi_definitions.md` | 20+ KPIs with calculations |
| **Assumptions Log** | `docs/governance/assumptions_log.md` | 25 assumptions, validation status |

---

## 41. Glossary

| Term | Definition |
|------|------------|
| **CRISP-DM** | Cross-Industry Standard Process for Data Mining — 6-phase methodology adapted to 10 phases here |
| **Domain Lead** | Team member accountable for one business domain's full CRISP-DM execution |
| **Integration Lead** | Team member accountable for governance, QA, BI, cross-domain integration, documentation |
| **Phase Gate** | Formal exit review requiring 5 criteria (completeness, standards, peer review, lead acceptance, reproducibility) |
| **Quality Framework** | Documented standards, metrics, and processes ensuring portfolio-grade deliverables |
| **RACI** | Responsible / Accountable / Consulted / Informed — responsibility assignment matrix |
| **Semantic Model** | Power BI data model (star schema, relationships, DAX measures) serving dashboards |
| **Definition of Done (DoD)** | Explicit acceptance criteria per artifact type; must be met for phase gate passage |
| **Traceability** | Ability to link business question → data → analysis → insight → recommendation |
| **Portfolio Standards** | Checklist ensuring GitHub repository meets professional presentation criteria |

---

## 42. Appendix A — Project Charter Review

### Structural Improvements vs. Original 43-Section Template

| Original Part | Original Sections | Optimized Sections | Change |
|---------------|-------------------|-------------------|--------|
| I. Document Info | 3 | 3 (Cover, Control, History) | Version History added |
| II. Foundation | 6 | 6 (Purpose, How to Use, Background, Problem, Vision, Mission) | "How to Use" added for audience navigation |
| III. Objectives & Value | 2 | 2 (Objectives, Value) | Merged Vision/Mission/Objectives logically |
| IV. Scope & Governance | 4 | 6 (Scope, Out of Scope, Assumptions, Constraints, Risks, Success Criteria) | Split for clarity; explicit Out of Scope |
| V. Stakeholders | 2 | 1 (Stakeholders) | Condensed; detail in referenced doc |
| VI. Governance | 2 | 2 (Governance Model, Decision Framework) | Kept distinct for authority clarity |
| VII. Technical | 4 | 4 (Solution Overview, Architecture, Tech Stack, Repo Architecture) | All retained — core charter value |
| VIII. Modules | 1 | 1 (Platform Modules) | Retained |
| IX. Methodology | 2 | 2 (CRISP-DM, Notebook Standard) | Notebook Standard elevated to top-level |
| X. Standards | 7 | 7 (Enterprise, Dev, SQL, ML, Power BI, Doc, Viz) | All retained; summarized with cross-refs |
| XI. Quality | 3 | 3 (Quality Gates/DoD, Validation, Enterprise Reporting) | Enterprise Reporting added |
| XII. Roadmap | 1 | 1 (Long-Term Roadmap) | Retained |
| XIII. References | 3 | 2 (References, Glossary) | Merged Glossary; Appendix = Review |
| **Total** | **43** | **43** | **Zero governance loss; improved navigation** |

### Assumptions Used

- Team size fixed at 5; no hiring/contractors
- Academic calendar drives 10–14 week hard deadline
- Power BI Desktop only (Service publishing optional post-capstone)
- Public datasets only; no primary data collection
- GitHub public repository is primary portfolio vehicle
- All team members have Python/Jupyter/Power BI competency

### Remaining TODO Items (Governance-Relevant)

| Item | Section | Owner | Target |
|------|---------|-------|--------|
| Graduation program name & supervisor | §1, §18 | Integration Lead | Week 1 |
| Target academic submission date | §11, §39 | Integration Lead | Week 1 |
| GitHub repository URL | §1, §4, §25, §40 | Integration Lead | Week 1 |
| Decision log document creation | §21 | Integration Lead | Week 2 |
| Business question traceability matrix | §37 | Domain Leads | Phase 01 per domain |
| CI/CD pipeline (GitHub Actions) | §39 | Integration Lead | Post-capstone |

### Recommendations for Future Revisions

1. **Add Decision Log** — Create `docs/governance/decision_log.md` after first scope/timeline change
2. **Automate Quality Gates** — GitHub Actions for Black, Flake8, pytest, nbconvert validation
3. **Expand Traceability** — Formal requirement-to-deliverable matrix in Phase 01
4. **Stakeholder Feedback Loop** — Schedule supervisor review at M2, M4, M6
5. **Post-Project Retrospective** — Capture lessons learned for future cohorts

### Overall Readiness Assessment

| Dimension | Status | Notes |
|-----------|--------|-------|
| **Governance Completeness** | ✅ Complete | Charter + 8 supporting docs cover all decisions |
| **Methodology Alignment** | ✅ Complete | CRISP-DM 10-phase mapped; gates defined |
| **Quality Framework** | ✅ Complete | Standards, gates, DoD, validation all documented |
| **Risk Management** | ✅ Complete | 20 risks registered; top 10 in charter |
| **Portfolio Readiness** | 🟡 In Progress | Standards defined; execution pending |
| **Academic Compliance** | 🟡 Pending | Supervisor validation needed Week 1 |
| **Maintainability** | ✅ High | Cross-references to living docs; no duplication |

**Verdict:** Charter is **governance-complete** and ready to govern execution. Remaining TODOs are administrative (names, dates, URLs) and do not block Phase 01 commencement.

---

*End of Project Charter — Version 1.0*
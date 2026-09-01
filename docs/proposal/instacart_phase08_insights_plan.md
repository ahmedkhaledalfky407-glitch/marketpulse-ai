# Instacart Phase 08 — Business Insights & Recommendations: Execution Plan

> **Status:** Draft — Awaiting Approval (Do NOT implement until approved)
> **Domain:** Instacart Customer & Basket Analytics
> **Predecessors:** 05 (B1 0.46/B2 0.85/B3 0.185, 377 rules) → 06 (HGB 0.99, LR 0.90) → 07 Hybrid (HR@10 0.985, discovery 0.785 vs B3 0.090)
> **Date:** 2026-08-22

Per `AGENTS.md:3` / `crisp_dm_guide.md`, Phase 08 translates validated analytics into **actionable business insights** — no new models.

---

## 1. Business Problem

Phases 05–07 proved *what* predicts reorder and *how* to rank, but not *what to do*. Business need: prioritize **reorder assistance, discovery, and merchandising** actions that are grounded in 05/06/07 evidence, with language constraints (no revenue/profit).

---

## 2. Objectives

1. Synthesize 05 statistical (12 hypotheses), 06/07 ranking, and loyalty/affinity evidence into **5–7 prioritized insights**.
2. Map each insight to a **recommendation + KPI + owner** (per `raci_matrix.md`).
3. Keep domain-isolated (no Olist mixing, `PROJECT_CHARTER.md:9`).

---

## 3. Scope

**In:** Insight synthesis, segment-level implications (habitual vs exploratory via `u_reorder_rate`), cross-sell from 377 rules + Product2Vec neighbours, discovery vs reorder trade-off, limitations.

**Out:** New model training, new data, price/revenue modeling, deployment, Olist BI.

---

## 4. CRISP-DM 08 Activities

| 08 Step | Artifact |
|---------|----------|
| 08.1 Evidence synthesis (05/06/07 tables) | Insight evidence matrix in notebook §2 |
| 08.2 Segment / basket implications | Segment table + basket examples |
| 08.3 Recommendations (RACI) | Recommendation catalog (5–7 items) |
| 08.4 Limitations & next steps | Risks table |

---

## 5. Deliverables

| Deliverable | Path | Tracked |
|-------------|------|---------|
| Notebook `08_instacart_business_insights.ipynb` | `domains/instacart/08_business_insights/` | Yes |
| PDF `Executive_Report_Instacart_Phase08.pdf` (12 sections, consulting style) | same | Yes |
| No models/charts beyond evidence tables (reuse 05/06/07 charts) | — | — |

Notebook outline (7 sections): 1 Exec Summary → 2 Evidence → 3 Insights (5–7) → 4 Segments → 5 Recommendations (RACI) → 6 Limitations → 7 Quality Review (G1–G6).

---

## 6. Quality Gates

G1 Completeness · G2 Standards · G3 Self-review · G4 Reproducibility (no code, just synthesis) · G5 Integration (no 05/06/07 modification) · G6 Visual (PDF audit).

---

## 7. Approval Gate

Reply `Approve 08` to proceed to §4 execution. No 09 integration (de-scoped) will start without separate approval.

*Refs: `AGENTS.md:4`, `kpi_definitions.md`, `raci_matrix.md`.*

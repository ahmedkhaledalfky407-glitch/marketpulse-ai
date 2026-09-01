# Instacart Phase 07 — Hybrid Recommendation System: Execution Plan

> **Status:** Approved — Hybrid (T1+T2+T3) — Clarifications incorporated 2026-08-21 (Proceed to §4 execution)
> **Domain:** Instacart Customer & Basket Analytics (independent CRISP-DM engagement)
> **Predecessors:** 05 Advanced Analytics (12 hypotheses, 377 rules, B1/B2/B3) → 06 ML (HGB HR@10 0.99, LR 0.90)
> **Author:** MarketPulse Data Science Team
> **Date:** 2026-08-21

This plan defines **what will be built, how it will be validated, and what will be delivered** for the next Instacart phase. It does not contain implementation. Per `AGENTS.md:3` and `PHASE_07_ROADMAP.md:11`, implementation requires explicit approval.

---

## 1. Business Problem

Phase 06 is a **reorder-ranker** (candidate = history ∪ top-100 ∪ train positives). It excels when the next-order product was bought before (HGB HR@10 0.99) but fails on **discovery** — products never bought before (B3 Discovery HR@10 0.10). The business need is: *recommend unseen products a customer will actually reorder, without regressing on known-item performance.*

Business question: *For a given customer history (`prior`), which K unseen products should we surface to maximize next-order hit-rate, under the same temporal `prior→train` validation?*

Language constraint: report *recommendation / discovery / merchandising opportunity* only — no revenue/price/profit (`docs/governance/enterprise_standards.md`).

---

## 2. Objectives

1. Add a true discovery layer that beats B3 Discovery (0.10) and 06-HGB on unseen-only slice.
2. Maintain overall HR@10 **≥ 0.97** (reconciled — not regress vs 06-HGB 0.99; 06-HGB = 0.988, 06-LR = 0.903).
3. Demonstrate enterprise recsys pattern: **candidate generation → ranking** with latent + content signals.
4. Keep temporal, leakage-free design (features from `prior` only, `prior ∩ train = 0`).

---

## 3. Scope

### In Scope
* Implicit ALS on user×product confidence matrix (T1)
* Product2Vec embeddings from basket sequences ordered by `add_to_cart_order` (T2)
* Hybrid ranker combining 06-HGB 16 feats + ALS score + embedding similarity (T3)
* Evaluation on same 52,483 held-out users, same K=5/10/20, plus Coverage/Diversity
* Notebook-first docs: one `.ipynb` + one executive PDF + model artifacts + 6 charts

### Out of Scope
* New data sources or cross-domain mixing (`AGENTS.md:12`)
* Price/revenue/delivery modeling (no monetary fields by design)
* Real-time serving / API (reuses 06 `churn_pipeline` pattern only if approved via `deployment_v2`)
* Olist Phase 07 BI sprints (`PHASE_07_ROADMAP.md` — separate domain, no conflict)

---

## 4. CRISP-DM Plan (00–09, adapted)

| Phase | Instacart 07 Activity | Key Artifact |
|-------|----------------------|--------------|
| 00 Planning | Approve this plan, lock metrics | This document |
| 01 Business Understanding | Validate discovery question vs `business_questions.md` | Updated `01_business_understanding/` |
| 02 Data Understanding | Profile `prepared_*` parquets (32M rows, 49K products) | Data quality report in notebook §2 |
| 03 Data Preparation | Build `user×product` interaction matrix + basket sequences (read-only, leverage `03_data_preparation/data/`) | ALS input + sequence corpus |
| 04 EDA | Sparsity, power-law, cold-start distribution | EDA charts |
| 05 Statistical | Test discovery rate vs history length | Hypothesis table |
| 06 ML | T1: ALS (implicit, 32 factors, α=40, 20 iter); T2: Word2Vec (32-dim, window 5); T3: HGB hybrid | Trained models |
| 07 BI | Not built (domain-local recsys, not enterprise BI) | — |
| 08 Insights | Merchandising: unseen staples per segment | Business recommendations |
| 09 Integration | Compare vs B1/B2/B3/06-HGB on identical candidate universe | Model comparison table |

Skill to use on approval: `data-science-expert` (ML/modeling/eval) + `data-analytics` for pipeline diagram.

---

## 5. Approach — Three Tracks (build in order, stop if earlier track satisfies)

### 5.1 Phase 06 Feature Base (16 leakage-safe features from `prior` only — reused verbatim in T3)

| # | Feature | Family | Definition (from `prior`) | 06 role |
|---|---------|--------|---------------------------|---------|
| 1 | `u_n_orders` | Customer | # prior orders | Habit depth |
| 2 | `u_n_items` | Customer | Total prior line items | Volume |
| 3 | `u_reorder_rate` | Customer | Mean `reordered` rate | Habitual vs exploratory |
| 4 | `u_n_unique_prods` | Customer | # distinct products in prior | Breadth |
| 5 | `u_avg_basket` | Customer | Mean basket size | Basket profile |
| 6 | `p_n_orders` | Product | # times product ordered globally | Popularity — **06 #1 importance (0.537)** |
| 7 | `p_n_users` | Product | # distinct customers buying product | Reach — LR coef -1.47 |
| 8 | `p_reorder_rate` | Product | Global reorder rate | Staple propensity |
| 9 | `p_n_items` | Product | Product line-item count | Scale alias of `p_n_orders` |
| 10 | `up_n_purchases` | Customer×Product | Times customer bought product | **06 #2 importance (0.357)** |
| 11 | `up_n_reorders` | Customer×Product | Times reordered | Repeat depth |
| 12 | `up_reorder_rate` | Customer×Product | `up_n_reorders` / `up_n_purchases` | Personal repeat rate — LR +0.46 |
| 13 | `up_days_since` | Customer×Product | Days since last purchase | Recency — LR -0.41 |
| 14 | `up_orders_since` | Customer×Product | Orders since last purchase | Due-signal — LR -0.60 |
| 15 | `up_freq` | Customer×Product | `up_n_purchases` / `u_n_orders` | Purchase cadence |
| 16 | `up_in_history` | Customer×Product | 1 if ever bought before | History flag (B2 gate) |

Source: `domains/instacart/06_machine_learning/p06_results.json` + `model_lr.pkl`/`model_hgb.pkl` (16 feats, scaler preserved). All from `prior`; `prior ∩ train = 0`.

**Track T1 — Implicit ALS (discovery baseline):** `implicit` library not yet installed — requires `pip install implicit`. Confidence = 1 + α·freq (α=40). Evaluated on unseen-only HitRate@10. Adds **2 derived features for T3:** `als_score` (user-product dot product) + `als_rank_unseen`.

**Track T2 — Product2Vec:** Gensim Word2Vec on baskets sorted by `add_to_cart_order` (32-dim, window 5). Item-item cosine = complementary signal (pairs with 377 rules from 05). Adds **1 derived feature for T3:** `max_embed_sim_to_history` (max cosine to any history product).

**Track T3 — Hybrid Ranker:** Feature vector = **19 feats** = 06 16 + `als_score` + `als_rank_unseen` + `max_embed_sim_to_history` (plus `p_reorder_rate` already in 16, not duplicated). Same HGB class `HistGradientBoostingClassifier(class_weight='balanced')`, same candidate universe extended with T1 top-50 unseen per user (keeps ~220 candidates/user, tractable).

All tracks share: fixed seed 42, sorted-ID sampling, leakage guard.

---

## 6. Evaluation Framework

* **Primary:** `Precision@K / Recall@K / HitRate@K / NDCG@K` (K=5,10,20) on 52,483 held-out users — overall **and** on unseen-only slice (`up_in_history=0`).
* **Secondary:** Coverage@100, Intra-list diversity, Popularity bias.
* **Benchmarks:** B1 0.46, B2 0.85, B3 0.10, LR 0.90, HGB 0.99 (from `p06_results.json`). Targets: overall HR@10 **≥ 0.97** (reconciled) and unseen-only HR@10 > B3 0.10 + > 06-HGB unseen slice.
* **Interpretability:** ALS factor inspection + permutation importance (same `n_repeats=3` pattern as 06).

---

## 7. Deliverables

| Deliverable | Path | Tracked? |
|-------------|------|----------|
| Notebook `07_instacart_recommendation_system.ipynb` | `domains/instacart/07_recommendation_system/` | Yes |
| PDF `Executive_Report_Instacart_Phase07.pdf` (15 sections) | same | Yes |
| Charts 6 PNG (MarketPulse light/dark) | `07_recommendation_system/charts/` | Yes |
| Models `als_model.pkl`, `item_embeddings.npy`, `hybrid_ranker.pkl` + `p07_results.json`, `model_card.json` | `07_recommendation_system/` + `artifacts/` | Add `!` exceptions in `.gitignore:103` |
| Derived caches `cache_*` | same | Ignored (`cache_*.parquet/.npy`) |

Notebook runs end-to-end in fresh env (`G4`), ~5-8 min (ALS 20 iter dominant).

### 7.1 Notebook Structure Outline (1 notebook + 1 PDF — notebook-first, `AGENTS.md:9`)

| § | Title | Content | Code? |
|---|-------|---------|-------|
| 1 | Executive Summary | Headline: hybrid vs B1/B2/B3/06-HGB on overall + unseen slice | No |
| 2 | Phase 07 Objective | Discovery question + what we build (targets, features, models, metrics) | No |
| 3 | Analytical Foundation (01–06) | Phase table + B1 0.46 / B2 0.85 / HGB 0.99 benchmark | No |
| 4 | Data & Temporal Validation | `prior→train` (78,726 fit / 52,483 eval), candidate  history ∪ top-100 ∪ T1-50 ∪ train positives | Code |
| 5 | Candidate Generation | History + top-100 + T1 top-50 unseen + positives → ~220/user | Code |
| 6 | ALS — Implicit Matrix Factorization (T1) | 32 factors, α=40, 20 iter; confidence matrix; factor inspection | Code |
| 7 | Product2Vec Embeddings (T2) | Word2Vec 32-dim/window 5 on basket sequences; nearest neighbours | Code |
| 8 | Hybrid Feature Engineering (T3) | 16 base feats (§5.1) + 3 derived (als_score, als_rank, max_embed_sim) = 19 | Code |
| 9 | Baselines (B1/B2/B3+06-HGB) | Recomputed on T3 candidate universe | Code |
| 10 | Hybrid Ranker (HGB) | Fit `HistGradientBoostingClassifier(class_weight='balanced')` | Code |
| 11 | Evaluation — Overall | ROC/PR + HR/P/R/NDCG @5/10/20 overall, vs all benchmarks | Code |
| 12 | Evaluation — Discovery Slice | Metrics on `up_in_history=0` only (primary discovery test) | Code |
| 13 | Model Comparison | Table: B1/B2/B3/LR/HGB/ALS/Product2Vec/Hybrid + 6-criteria selection | Code |
| 14 | Explainability | Permutation importance (19 feats) + ALS factor plot + embedding neighbours | Code |
| 15 | Example Recommendations | Top-5 per sample unseen user (HGB vs Hybrid) | Code |
| 16 | Business Interpretation | Discovery opportunity, placement, cold-start handling | No |
| 17 | Risks & Limitations | Leakage, sparsity, candidate cap, no revenue claims | No |
| 18 | Conclusion & Next Steps | Selection + STOP, await approval | No |
| 19 | Quality Review (G1–G6) | Checklist | No |
| 20 | Charts (MarketPulse theme) | 6 charts: HitRate@K, NDCG, importance, ALS factors, embedding, PR/ROC | Code |

---

## 8. Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| ALS requires `implicit` dep | Pre-approval to add to `requirements.txt`; fallback to pure embedding if denied |
| Sparsity (49K products) | Top-200 for rules, full matrix for ALS (implicit handles sparse) |
| Candidate universe blow-up | Cap T1 unseen to top-50/user (history ∪ top-100 ∪ T1-50 ∪ train positives) |
| Permutation stochasticity (`n_jobs=2`) | Report mean±std, fixed seed |
| Confusion with Olist Phase 07 BI | Domains are independent (`PROJECT_CHARTER.md:9`); this is Instacart 07, Olist 07 BI unchanged |

---

## 9. Quality Gates (must pass before approval request)

G1 Completeness · G2 Standards (Black/Flake8, viz palette) · G3 Self-review (leakage 0) · G4 Reproducibility (seed 42) · G5 Integration (no 05/06 modification) · G6 Visual (rendered PNG audit) — per `docs/methodology/quality_framework.md`.

---

## 10. Approval Gate

**Approved — Hybrid (T1+T2+T3) — 2026-08-21.** Conditions cleared: §5.1 feature table added (16 feats), overall HR@10 reconciled to ≥0.97, notebook outline added in §7.1. Proceed to §4 execution. No Phase 08 cross-domain work (remains de-scoped in `archive/`).

---

*References: `AGENTS.md:3-6`, `PROJECT_CHARTER.md:32`, `docs/methodology/crisp_dm_guide.md`, `docs/methodology/kpi_definitions.md`, `PHASE_07_ROADMAP.md:11`.*

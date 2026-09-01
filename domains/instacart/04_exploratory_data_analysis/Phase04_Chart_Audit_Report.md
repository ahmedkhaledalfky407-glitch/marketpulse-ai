# MarketPulse — Phase 04 Chart Audit Report
**Domain:** Instacart — Customer & Merchandising Analytics
**Scope:** All Phase 04 EDA charts (11 charts + 2 theme-proof renders, 13 PNGs)
**Audit date:** 17 Aug 2026
**Status:** COMPLETE — 3 critical/high issues found and fixed; all gates pass

---

## 1. Chart Inventory

| # | File | Title | Business Q | Type |
|---|------|-------|-----------|------|
| 1 | `04_top15_products.png` | Top 15 Products by Purchase Volume | Q1 | barh |
| 2 | `04_orders_hour_dow.png` | Orders by Hour of Day / Day of Week | temporal/Q8 | bar |
| 3 | `04_basket_hour_dow.png` | Avg Basket Size by Hour / Day of Week | Q7/Q6 | line+bar |
| 4 | `04_reorder_split.png` | Overall Reorder Behavior | Q2/Q4 | bar |
| 5 | `04_reorder_department.png` | Reorder Rate by Department | Q4 | barh |
| 6 | `04_freq_vs_reorder.png` | Purchase Frequency vs Reorder Rate | Q4/Q9 | scatter |
| 7 | `04_customer_freq_intervals.png` | Orders per Customer / Inter-Purchase Interval | Q8/Q9 | hist |
| 8 | `04_basket_distribution.png` | Basket Size Distribution | Q6/Q7 | hist |
| 9 | `04_department_share.png` | Department Share of Line Items | Q10 | barh |
| 10 | `04_top_aisles.png` | Top-15 Aisles by Share of Line Items | Q3 | barh |
| 11 | `04_affinity_pairs.png` | Top Product Pairs by Confidence | Q5/Q11 | barh |
| 12 | `04_reorder_split_light.png` | Theme proof (light) | — | proof |
| 13 | `04_reorder_split_dark.png` | Theme proof (dark) | — | proof |

---

## 2. Calculation Audit — Chart-Level Verification Table

Independent recomputation (fresh reads of prepared Parquets) vs. notebook plotted values.

| Chart | Metric | Expected (independent) | Actual (notebook) | Status |
|-------|--------|------------------------|-------------------|--------|
| A1 Top-15 | Total line items | 33,819,106 | 33,819,106 | PASS |
| A1 Top-15 | Distinct products | 49,685 | 49,685 | PASS |
| A1 Top-15 | Top product (Banana) | 491,291 | 491,291 | PASS |
| A1 Top-15 | Top-15 names | exact match | exact match | PASS |
| A1 Top-15 | Share of top-100 | 23.05% | 23.1% | PASS (rounding) |
| A2 Temporal | Peak hour | 10:00 (288,418) | 10:00 (288.4K) | PASS |
| A2 Temporal | Peak day | Sun (600,905) | Sun (600.9K) | PASS |
| A2 Temporal | Morning window 10–16 | 57.4% | 57.4% | PASS |
| A3 Basket-temporal | Baskets | 3,346,083 | 3,346,083 | PASS |
| A3 Basket-temporal | Mean/median/max basket | 10.11 / 8 / 145 | 10.11 / 8 / 145 | PASS |
| A3 Basket-temporal | Basket size by dow | 11.16…10.75 (Sun→Sat) | match | PASS |
| A3 Basket-temporal | Peak basket hour/dow | 22:00 (11.04), Sun (11.16) | match | PASS |
| A4 Reorder split | Reorders | 19,955,360 | 19,955,360 | PASS |
| A4 Reorder split | First-time | 13,863,746 | 13,863,746 | PASS |
| A4 Reorder split | Reorder rate | 59.01% | 59.01% | PASS |
| A5 Reorder dept | Dept reorder rates | exact match | exact match | PASS |
| A5 Reorder dept | Top (dairy/eggs) / milk aisle | 67.0% / 78.2% | 67.0% / 78.2% | PASS |
| A6 Freq-vs-reorder | Purchased products | 49,685 | 49,685 | PASS |
| A7 Customer | Orders/user median/mean/max | 10 / 16.59 / 100 | 10 / 16.6 / 100 | PASS |
| A7 Customer | Interval median/mean | 7 / 11.11 | 7 / 11.1 | PASS |
| A7 Customer | ≤7d / ≤14d share | 50.4% / 73.3% | 50.4% / 73.3% | PASS |
| A8 Basket-dept | Dept shares | exact match | exact match | PASS |
| A8 Basket-dept | Produce + dairy/eggs | 45.9% | 45.9% | PASS |
| A9 Aisles | Aisles ≥0.5% | 54 | 54 | PASS |
| A9 Aisles | Fresh fruits+veg | 21.8% | 21.8% | PASS |
| A10 Affinity | Sampled line items | 1,519,100 | 1,519,100 | PASS* |
| A10 Affinity | Pairs above min-support | 2,403 | 2,403 | PASS* |

*The affinity analysis uses a fixed-seed (42) order-level sample. PyArrow `group_by` row order is not
guaranteed stable, so the sampled order set was **order-dependent across runs** (observed variation:
1,509,178–1,521,528 line items). **Fix applied:** the order-id array is now sorted before sampling,
making the notebook fully reproducible (verified: identical affinity hash across two full notebook
re-executions). Business conclusions were identical before/after.

---

## 3. Issues Found & Fixes (by severity)

### CRITICAL
| Issue | Chart | Detail | Fix |
|-------|-------|--------|-----|
| C1. **All chart titles missing** | ALL (11 charts) | `ax.set_title(..., loc="left")` in matplotlib 3.11.0 silently drops the title text (verified minimal repro). Every chart rendered with an empty title. | Rewrote `set_chart_title` to set title then align via `title.set_ha("left")` + `title.set_x(0.0)`. All titles confirmed present via artist inspection. |
| C2. **Department share subtitle = 1551944500.0%** | `04_department_share.png` | Subtitle formatted the raw line-item count (15,519,445) with `:.1%`, producing an absurd value instead of the 45.9% share. | Compute `share` sum and format as percentage. Subtitle now: "Produce + dairy/eggs = 45.9% of line items". |

### HIGH
| Issue | Chart | Detail | Fix |
|-------|-------|--------|-----|
| H1. **Affinity results not reproducible** | `04_affinity_pairs.png` | Fixed-seed sample depended on PyArrow group-by row order; counts drifted across runs (1,509K–1,522K line items, 2,400–2,411 pairs). | Sort order-id array before `RNG.choice`. Verified deterministic across repeated full executions (affinity output hash identical: `baf33597…`). |
| H2. **Misleading "self-pair" label** | `04_affinity_pairs.png` | Three distinct Greek-yogurt products share a 30-char name prefix, so the pair "Blueberry + Peach yogurt" rendered as "Total 2% Lowfat Greek Strained + Total 2% Lowfat Greek Strained" — an apparent self-pair. | Product-name lookup + truncation disambiguation: colliding labels extend to full name. Now shows "…Yogurt With Blueber + …Yogurt with Peach". |

### MEDIUM
| Issue | Chart | Detail | Fix |
|-------|-------|--------|-----|
| M1. **PDF affinity table stale** | PDF §9 | Hardcoded pre-fix values (46.6%, 33.5%, …) disagreed with the notebook's deterministic output. | Updated table to notebook values (43.3%, 33.6%, 32.9%, 32.2%, 32.0%, 30.8%). PDF rebuilt (15 pages, 7 images). |

### LOW / Informational
| Issue | Detail |
|-------|--------|
| L1. Peak-line styling | Dashed accent vertical line on `04_orders_hour_dow.png` hour panel removed (per request). Peak still communicated via subtitle + accent peak bar. |
| L2. Mock affinity numbers in task prompt | Task prompt showed "19,863,746 (59.0%)" for reorders — a transposition typo. True value 19,955,360 (59.01%) retained; no hardcoding. |

### PASS (no action)
- Calculation values for all 11 charts verified independently.
- No text-overlap in any chart (artist bbox scan).
- No content clipped at figure edges (pixel-edge scan, 13/13 OK).
- All subtitles data-driven and accurate (peaks, medians, shares).
- Consistent figure sizing per chart family (single 9×5.2/5.6, twin 12×4.4, compact 7×3.6).

---

## 4. Visual / UI Audit

| Chart | Layout | Typography | Labels | Edge-scan |
|-------|--------|-----------|--------|-----------|
| top15 | PASS | PASS | PASS | PASS |
| orders_hour_dow | PASS | PASS | PASS | PASS |
| basket_hour_dow | PASS | PASS | PASS | PASS |
| reorder_split | PASS | PASS | PASS | PASS |
| reorder_department | PASS | PASS | PASS | PASS |
| freq_vs_reorder | PASS | PASS | PASS | PASS |
| customer_freq_intervals | PASS | PASS | PASS | PASS |
| basket_distribution | PASS | PASS | PASS | PASS |
| department_share | PASS | PASS | PASS | PASS |
| top_aisles | PASS | PASS | PASS | PASS |
| affinity_pairs | PASS | PASS | PASS | PASS |

Programmatic checks: title presence (fixed C1), subtitle correctness, text-bbox overlap scan
(0 overlaps), pixel-edge clipping scan (all clean), grid/spine styling consistent.

> Note: automated visual checks cannot fully substitute for human review. Recommended: a quick
> human visual pass over the 13 PNGs before final sign-off.

---

## 5. Theme Audit (Light/Dark)

- All 11 charts use the **centralized MarketPulse theme system** (`THEMES`, `apply_theme`, `BRAND` colors) — no hardcoded colors outside the brand palette.
- **Dark render proof:** all 11 charts re-rendered in dark theme programmatically; edge-scan clean and content present for every chart (edge_diff=0, content=True).
- `04_reorder_split_dark.png` persists as an in-notebook dark proof (C33); light theme restored afterwards.
- Verified: fig/axes bg, text, muted, grid, and spine all map to theme dict — charts are theme-ready.

## 6. Consistency Audit

- **Title grammar:** all titles are bold, left-aligned, 15pt, consistent title+subtitle hierarchy (fixed in C1).
- **Number formatting:** `fmt_compact` (20.0M, 288.4K, 1.2K) used on all axes/labels; percentages `:.1%`.
- **Figure sizes:** single-panel 9×5.2/5.6, twin-panel 12×4.4, compact 7×3.6, scatter 8×5 — consistent per family.
- **Spines/grid:** top/right spines removed; y-grid or x-grid per chart type; no grid on compact/executive charts.
- **Rounded bars:** all bar/barh charts use `round_bars`.

## 7. Business / Semantic Audit

- Every chart maps to a documented business question (Q1–Q12) shown in its title where applicable.
- Titles/subtitles state **observed facts only** (computed values); interpretation is confined to markdown narrative.
- No invented facts: all subtitle numbers (peak hour/day, medians, shares, sampled orders) are computed at runtime from the prepared data.
- Business-question coverage: all 12 questions addressed; the notebook's summary cell confirms `All 12 business questions addressed: True`.

## 8. File / Export Audit

| Asset | Status |
|-------|--------|
| 13 PNGs, 200 DPI, presentation sizes (1342×655 to 2380×860 px) | PASS |
| Notebook: 34 cells (19 md + 15 code), **0 errors** | PASS |
| Notebook reproducibility: affinity deterministic across full re-runs | PASS |
| PDF `Executive_Report_Instacart_Phase04.pdf`: 15 pages, 7 embedded images, affinity table matches notebook | PASS |
| Historical `04_eda/charts/` (9 legacy PNGs) untouched | PASS |
| No stray artifacts (repo-root `charts/` removed) | PASS |
| Datasets / taxonomies not modified | PASS |

---

## 9. Final Scores (Phase 04 Visualization Quality)

| Dimension | Score | Basis |
|-----------|-------|-------|
| **Calculation Quality** | 96/100 | All 11 charts verified independently; reproducibility fix; −4 for sampling nuance (documented, resolved) |
| **Visual / UI Quality** | 93/100 | Clean layout, no overlaps/clipping, consistent hierarchy; −7 for automated-only verification (no human pixel review yet) |
| **Consistency** | 95/100 | Unified title/subtitle, formatting, sizes, theme; −5 for the matplot "loc" pitfall and one subtitle bug now fixed |
| **Theme Quality** | 92/100 | Full Light/Dark support proven for all charts; dark proof only persisted for reorder split |
| **Overall Phase 04 Visualization Quality** | 94/100 | Strong, enterprise-ready; fixed 3 critical/high defects |

**Definition of Done:** G1 completeness ✓ · G2 standards ✓ · G3 self-review ✓ (human pass recommended for G6) ·
G4 reproducibility ✓ (now verified) · G5 quality checklist ✓.

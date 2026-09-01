# Phase 06 — Quality Gate Report & Final Approval

**Domain:** Olist Marketplace Intelligence
**Sprint:** Sprint 3 — Quality Gate & Final Approval
**Reviewer:** Enterprise ML Review (automated + human-in-the-loop)
**Date:** 2026-07-13
**Notebook:** `06_phase06_machine_learning_notebook.ipynb` (84 cells, executes end-to-end, exit code 0)
**Artifacts:** `artifacts/churn_pipeline.joblib`, `artifacts/metrics_report.json`, `artifacts/model_card.json` (v1.1-sprint2)
**Approval Decision:** ✅ **APPROVED WITH MINOR RECOMMENDATIONS**

---

## 1. Phase 06 Quality Gate Report

This report documents the formal enterprise review of Phase 06 (customer churn prediction) across
business, machine learning, technical, documentation, and portfolio perspectives. It confirms the
deliverable meets the Project Charter §28 (structure) and §32 (ML standards), and that all artifacts
are reproducible and reload-verified.

**Verified facts (from executed run, not fabricated):**
- Churn base rate: **0.2722**
- Selected model: **Gradient Boosting** (chosen by CV PR-AUC)
- Test ROC-AUC **0.7023**, PR-AUC **0.4835** (vs 0.2722 base rate), Brier **0.1777**
- CV PR-AUC — GBM **0.4796**, Logistic Regression **0.2968**
- Operating threshold (profit-optimal): **0.45**; contacts **467** test customers; **positive net
  retention value ≈ R$2,331** under conservative assumptions
- Features: **12** (recency/tenure/purchase-freq deliberately excluded to prevent leakage)
- Notebook: **84 cells**, **0 consecutive code cells**, **10 embedded figures**, dynamic validation
  checklist → **ALL CHECKS PASS (20/20)**
- Re-execution in Sprint 3 reproduced identical metrics and wrote `model_card.json` v1.1-sprint2
  (confirms reproducibility).

---

## 2. Enterprise Review Summary

### Business perspective
Business objectives (predict / explain / quantify / operationalize) are achieved. All five business
questions are answered and traced to sections. KPIs are defined with targets and tied to reported
metrics. Recommendations (§30) are organized by stakeholder with explicit evidence, expected impact,
and priority. Business value is demonstrated via a profit-based threshold and a conservative
retention-value simulation.

### Machine Learning perspective
Methodology follows CRISP-ML(Q): baseline-first, stratified 5-fold CV, imbalance-robust PR-AUC
selection, calibration, learning curves, permutation + SHAP explainability, and a profit-optimal
threshold. **No target leakage** (the label is `recency_days > 365`; `recency_days`, `tenure_days`,
`purchase_freq` are excluded from features). The selected model is appropriate for a v1 candidate:
transparent enough to govern, strong enough to beat baseline.

### Technical perspective
Code is clean and functional; notebook is well organized with a markdown cell before every code cell.
Random seeds are fixed (`random_state=42` in `StratifiedKFold`, `train_test_split`, and both
estimators). The data path is resolved portably (walks up to the actual dataset file). Artifacts are
generated and the pipeline is **reload-verified** (max probability diff < 1e-9). Dependencies are
consistent with `requirements.txt` (incl. `shap>=0.42.0`).

### Documentation perspective
Executive Summary, Business Context, Methodology, Business Findings, Recommendations, Model Registry,
Experiment Tracking, and Validation Checklist are all present and at publication quality. Governance
sections (§35.1–35.5) were added in Sprint 2.

### Portfolio perspective
The notebook is a strong GitHub / recruiter / technical-interview artifact: real business problem,
governed ML delivery, honest limitations, and clean visuals. It is explicitly labeled a v1 candidate
(not production-grade), which is the honest and correct framing.

---

## 3. Validation Results

### 3.1 Business Validation — PASS
- [x] Business objectives achieved (§5, §29)
- [x] Business questions answered (§7, §34 traceability)
- [x] KPIs addressed with targets (§6, §15–18, §20)
- [x] Recommendations supported by evidence (§25–26, §30)
- [x] Business value demonstrated (§22–23, positive net value)

### 3.2 Machine Learning Validation — PASS (minor enhancements noted)
- [x] Dataset integrity: 66.5 MB unified dataset loaded, quality-checked (§10–11)
- [x] Feature engineering: 12 customer-level features, winsorized (§12)
- [x] No target leakage: recency/tenure/frequency excluded (§12.1)
- [x] Model selection: baseline → LR → GBM, PR-AUC criterion (§15–17, §17.1)
- [x] Hyperparameter tuning: documented (class_weight, max_iter, defaults) (§17.1)
- [x] Evaluation metrics: ROC-AUC, PR-AUC, recall, precision, F1, Brier (§15–18, §20)
- [x] Threshold selection: profit-optimal (§22)
- [x] Explainability: permutation + SHAP (§25–26)
- [~] Error analysis: partial — confusion matrix, calibration, and SHAP provided; a dedicated
      error-analysis narrative is recommended (see §8, Medium)

### 3.3 Technical Validation — PASS
- [x] Code quality: functional, readable; no consecutive code cells
- [x] Notebook organization: 37+ numbered sections, markdown-before-code
- [x] Random seeds: fixed and documented
- [x] Reproducibility: re-executed end-to-end, identical metrics
- [x] Artifact generation: pipeline + metrics + model card
- [x] File paths: portable resolver
- [x] Dependency consistency: matches `requirements.txt` (incl. SHAP)

### 3.4 Documentation Validation — PASS
Executive Summary, Business Context, Methodology, Business Findings, Recommendations, Model Registry,
Experiment Tracking, and Validation Checklist all present and publication-ready.

---

## 4. Portfolio Readiness Assessment

| Dimension | Rating | Evidence |
|---|---|---|
| Graduation submission | Strong | End-to-end, governed, honest limitations |
| GitHub portfolio | Strong | Clean notebook, README, status report, artifacts |
| Technical interviews | Strong | Explains CRISP-ML(Q), leakage control, SHAP, thresholds |
| Recruiters | Strong | Clear business framing + quantified value |

**Verdict:** Ready for all four uses as a v1 candidate. Distinguishing strengths: leakage control,
dynamic validation checklist, and governance sections. Main caveat to disclose: modest absolute AUC
(0.70) and v1 scope (no temporal validation / fairness audit yet).

---

## 5. Technical Interview Readiness Assessment

A candidate can confidently discuss:
- **Problem framing:** churn as a recency-window label; why it matters to marketplace GMV.
- **Leakage:** why recency/tenure were excluded — a strong interview signal.
- **Imbalance handling:** baseline, class_weight, PR-AUC vs ROC-AUC.
- **Evaluation:** stratified CV, calibration (Brier), profit-based threshold.
- **Explainability:** permutation (global) + SHAP (local/global).
- **Trade-offs:** precision vs recall vs cost; why a profit-optimal threshold was chosen.
- **Honesty:** reports modest AUC and lists limitations.

Recommended interview prep additions (Low): a one-paragraph "how to score a new customer" snippet and
a short note on class-imbalance resampling options.

---

## 6. Final Phase 06 Scorecard

| Dimension | Score (/10) |
|---|---|
| Business Quality | 9.0 |
| Technical Quality | 8.5 |
| Machine Learning | 8.0 |
| Documentation | 9.0 |
| Reproducibility | 9.5 |
| Enterprise Readiness | 8.5 |
| Portfolio Readiness | 9.0 |
| **Overall (weighted)** | **~8.8 / 10** |

---

## 7. Approval Decision

### ✅ APPROVED WITH MINOR RECOMMENDATIONS

**Justification.** Phase 06 satisfies the charter structure (§28) and ML standards (§32): baseline-first
modeling, stratified 5-fold CV (k=5), business-aligned metrics, permutation + SHAP importance, a model
card, and documented limitations. Metrics are real and reproducible (re-executed in Sprint 3 with
identical results). Artifacts reload successfully. Documentation is publication quality. **No Critical
issues** were found, and no fabricated metrics are present.

Remaining items are enhancements, not blockers:

**Critical:** none.
**High:** none.
**Medium:**
- Add a dedicated *Error Analysis* subsection (false-negative/positive cost, segment-level error).
- Run a fairness/bias audit before any production use (protected attributes not currently modeled).
- Consider class-imbalance resampling / threshold tuning to lift minority-class recall.
- Add a temporal/forward validation (features as-of time T, label from T+window) for decision-ready churn.
**Low:**
- Add formal PEP8 linting and a small unit-test suite for the pipeline.
- Pin a dependency lockfile.
- Add a short "score a new customer" usage snippet to the README.

**Next step:** proceed to the Deployment Demo Sprint only after the Medium fairness/temporal items are
scheduled; they are required for production but not for approving this Phase 06 deliverable.

---

*Prepared as the Sprint 3 Quality Gate. The notebook, artifacts, README, and status report are
consistent and approved for handoff.*

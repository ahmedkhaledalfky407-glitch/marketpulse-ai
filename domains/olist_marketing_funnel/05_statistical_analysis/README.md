# Phase 05: Statistical Analysis

**Domain**: Olist Marketing Funnel  
**Status**: ✅ Complete  
**Owner**: Member 1  
**Last Updated**: July 2026

---

## Overview

This phase validates the statistical significance of marketing funnel performance, conversion behavior, lead quality, and sales effectiveness. Every analysis supports a business decision regarding marketing investment or sales optimization.

---

## Objectives

- ✅ Marketing channel conversion differences validated
- ✅ SDR performance comparison completed
- ✅ Day-of-week and month effects tested
- ✅ Weekend vs. weekday conversion analyzed
- ✅ Effect sizes quantified for all findings
- ✅ Executive recommendations delivered

---

## Deliverables

| Deliverable | Description | Location | Status |
|-------------|-------------|----------|--------|
| **Statistical Analysis** | **Complete hypothesis validation** | **`05_statistical_analysis.ipynb`** | ✅ **Complete** |

---

## Hypotheses Tested

| ID | Hypothesis | Test | Result | Effect Size |
|----|-----------|------|--------|-------------|
| MH-1 | Channel influences conversion | Chi-square | p < 0.001 ✅ | Cramér's V = 0.147 |
| MH-2 | SDR affects closure rate | Chi-square | p < 0.001 ✅ | Cramér's V = 0.187 |
| MH-3 | Day of week affects conversion | Chi-square | p = 0.027 ✅ | Cramér's V = 0.042 |
| MH-4 | Month affects conversion | Chi-square | p = 0.014 ✅ | Cramér's V = 0.052 |
| Additional | Weekend vs. Weekday | z-test | p = 0.032 ✅ | Δp = 1.2 pp |

---

## Key Findings

1. **Channel Variation 5×:** Conversion rates range from 2.7% (Other) to 16.7% (Unknown)
2. **SDR Performance Gap:** Top SDRs convert at 23.9% vs. 4.2% for bottom performers
3. **Weekday Advantage:** 10.7% conversion vs. 9.5% for weekend leads
4. **Attribution Gap:** 13.7% of leads have unknown channel — critical blind spot

---

## Executive Recommendations

1. **Channel Budget Reallocation** — Shift 25% from Email/Social to Paid/Organic Search
2. **SDR Best Practices Program** — Standardize top performer workflows
3. **Weekday Campaign Scheduling** — Concentrate outbound on Tuesday–Friday
4. **Channel Attribution System** — Resolve 13.7% unknown channel gap
5. **SDR Performance Dashboard** — Real-time metrics for team optimization

---

## Candidate Predictive Features for Phase 06

| Feature | Type | Predictive Power |
|---------|------|------------------|
| channel_name | Categorical | High |
| sdr_id | Categorical | High |
| contact_dayofweek | Categorical | Medium |
| contact_weekend | Binary | Medium |
| contact_month | Categorical | Low-Medium |

---

*Phase 05: Statistical validation complete. Ready for Phase 06 machine learning.*

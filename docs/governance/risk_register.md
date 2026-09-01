# Risk Register

## MarketPulse

**Document Type**: Risk Register  
**Domain**: Olist Marketplace Intelligence  
**Version**: 1.0  
**Date**: July 2026  
**Author**: Enterprise Analytics Consulting Team

---

## Purpose

This document identifies, assesses, and plans mitigation for all project risks. Proactive risk management ensures project success and demonstrates professional project management practices.

---

## Risk Assessment Matrix

### Impact Scale

| Level | Score | Description |
|-------|-------|-------------|
| Low | 1 | Minimal impact on timeline or quality |
| Medium | 2 | Moderate impact, manageable with adjustments |
| High | 3 | Significant impact, requires active mitigation |
| Critical | 4 | Severe impact, threatens project success |

### Probability Scale

| Level | Score | Description |
|-------|-------|-------------|
| Low | 1 | Unlikely to occur (<25%) |
| Medium | 2 | Possible occurrence (25-50%) |
| High | 3 | Likely to occur (50-75%) |
| Very High | 4 | Almost certain (>75%) |

### Risk Score

**Risk Score = Impact × Probability**

| Score Range | Risk Level | Action Required |
|-------------|------------|-----------------|
| 1-4 | Low | Monitor |
| 5-8 | Medium | Active monitoring |
| 9-12 | High | Mitigation plan required |
| 13-16 | Critical | Immediate action required |

---

## Identified Risks

### Data Risks

| ID | Risk | Impact | Probability | Score | Mitigation Strategy | Owner | Status |
|----|------|--------|-------------|-------|---------------------|-------|--------|
| DR-1 | Dataset contains missing values requiring imputation | 2 | 4 | 8 | Document missing values, apply appropriate imputation strategies | Member 1 | Open |
| DR-2 | Dataset has data quality issues (inconsistent formats, typos) | 2 | 3 | 6 | Perform thorough data understanding phase, create data quality report | Member 1 | Open |
| DR-3 | Dataset time period limited (2016-2018) limits trend analysis | 2 | 4 | 8 | Acknowledge limitations, focus on available time period, document constraints | Member 1 | Open |
| DR-4 | Geographic data limited to Brazil only | 1 | 4 | 4 | Document scope, focus on Brazilian market analysis | Member 1 | Open |
| DR-5 | Product categories in Portuguese require translation | 1 | 4 | 4 | Use provided translation table, document mapping | Member 1 | Open |

---

### Technical Risks

| ID | Risk | Impact | Probability | Score | Mitigation Strategy | Owner | Status |
|----|------|--------|-------------|-------|---------------------|-------|--------|
| TR-1 | Python library compatibility issues | 2 | 2 | 4 | Use requirements.txt, test environment setup early | Member 1 | Open |
| TR-2 | Jupyter notebook performance with large datasets | 2 | 2 | 4 | Optimize data types, use sampling for exploration | Member 1 | Open |
| TR-3 | Power BI file size limitations | 2 | 2 | 4 | Optimize data model, use aggregations | Member 5 | Open |
| TR-4 | Git merge conflicts during team collaboration | 2 | 3 | 6 | Clear branch strategy, frequent commits, code reviews | All | Open |
| TR-5 | Reproducibility issues across different environments | 2 | 2 | 4 | Document environment, use virtual environments | Member 1 | Open |

---

### Process Risks

| ID | Risk | Impact | Probability | Score | Mitigation Strategy | Owner | Status |
|----|------|--------|-------------|-------|---------------------|-------|--------|
| PR-1 | Scope creep during analysis phase | 3 | 3 | 9 | Strict adherence to business questions, scope control | Member 5 | Open |
| PR-2 | Phase delays impacting overall timeline | 3 | 3 | 9 | Buffer time in roadmap, parallel work where possible | Member 5 | Open |
| PR-3 | Team coordination challenges | 2 | 3 | 6 | Regular standups, clear RACI, documented decisions | Member 5 | Open |
| PR-4 | Inconsistent quality across team members | 2 | 3 | 6 | Peer reviews, quality framework, templates | Member 5 | Open |
| PR-5 | Requirements changes during project | 2 | 2 | 4 | Baseline requirements, change control process | Member 5 | Open |

---

### Analysis Risks

| ID | Risk | Impact | Probability | Score | Mitigation Strategy | Owner | Status |
|----|------|--------|-------------|-------|---------------------|-------|--------|
| AR-1 | ML models underperform expectations | 2 | 3 | 6 | Set realistic expectations, compare to baselines | Member 1 | Open |
| AR-2 | Statistical assumptions violated | 2 | 3 | 6 | Test assumptions, use non-parametric alternatives | Member 1 | Open |
| AR-3 | Correlation misinterpreted as causation | 3 | 2 | 6 | Document limitations, use causal inference methods | Member 1 | Open |
| AR-4 | Insights not actionable for business | 3 | 2 | 6 | Focus on business questions, validate with stakeholders | Member 1 | Open |
| AR-5 | Visualization misrepresents data | 2 | 2 | 4 | Follow visualization best practices, peer review | Member 5 | Open |

---

### Portfolio Risks

| ID | Risk | Impact | Probability | Score | Mitigation Strategy | Owner | Status |
|----|------|--------|-------------|-------|---------------------|-------|--------|
| POR-1 | GitHub presentation not professional enough | 3 | 2 | 6 | Follow GitHub portfolio standards, get feedback | Member 5 | Open |
| POR-2 | Notebooks not suitable for interview discussion | 3 | 2 | 6 | Executive summaries, business storytelling | Member 1 | Open |
| POR-3 | Code quality concerns from reviewers | 2 | 2 | 4 | PEP8 compliance, documentation, code reviews | All | Open |
| POR-4 | Project too similar to existing Kaggle notebooks | 2 | 3 | 6 | Enterprise focus, consulting approach, unique insights | All | Open |

---

## Risk Response Strategies

### Avoid
- Eliminate the risk by changing project approach
- Example: Avoid scope creep by strictly following business questions

### Mitigate
- Reduce probability or impact
- Example: Mitigate quality issues through peer reviews

### Transfer
- Shift risk to another party
- Example: Use well-tested libraries instead of custom implementations

### Accept
- Acknowledge and monitor the risk
- Example: Accept dataset limitations and document constraints

---

## Risk Monitoring

### Review Frequency

| Risk Level | Review Frequency |
|------------|------------------|
| Critical | Daily |
| High | Weekly |
| Medium | Bi-weekly |
| Low | Monthly |

### Escalation Path

1. **Team Member** → Domain Lead
2. **Domain Lead** → Integration Lead
3. **Integration Lead** → Academic Supervisor (if applicable)

---

## Risk Summary

| Risk Level | Count | Action |
|------------|-------|--------|
| Critical (13-16) | 0 | Immediate action |
| High (9-12) | 2 | Mitigation plan required |
| Medium (5-8) | 8 | Active monitoring |
| Low (1-4) | 10 | Monitor |
| **Total** | **20** | |

---

## Top Risks Requiring Attention

1. **PR-1: Scope Creep** (Score: 9) - Strict scope control required
2. **PR-2: Timeline Delays** (Score: 9) - Buffer time and parallel work
3. **DR-1: Missing Values** (Score: 8) - Thorough data preparation
4. **DR-3: Limited Time Period** (Score: 8) - Acknowledge and document
5. **DR-2: Data Quality Issues** (Score: 6) - Comprehensive data understanding

---

*Document Version: 1.0*  
*Last Updated: July 2026*  
*Owner: Member 5 (Integration Lead)*

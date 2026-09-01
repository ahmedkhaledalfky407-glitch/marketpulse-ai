# Assumptions Log

## MarketPulse

**Document Type**: Assumptions Log  
**Domain**: Olist Marketplace Intelligence  
**Version**: 1.0  
**Date**: July 2026  
**Author**: Enterprise Analytics Consulting Team

---

## Purpose

This document tracks all assumptions made during the project. Assumptions are factors considered to be true without verification. Each assumption is validated during the project, and findings are documented.

---

## Assumption Categories

### Data Assumptions

| ID | Assumption | Category | Status | Validation Method | Finding | Impact if Invalid |
|----|------------|----------|--------|-------------------|---------|-------------------|
| DA-1 | The Olist dataset is representative of typical e-commerce operations | Data | Pending | Domain knowledge review | - | Medium |
| DA-2 | Missing values in the dataset are random (MCAR/MAR) | Data | Pending | Analysis in Phase 02 | - | High |
| DA-3 | The data accurately reflects actual business transactions | Data | Pending | Cross-table validation | - | High |
| DA-4 | Product categories in Portuguese can be accurately translated | Data | Pending | Translation table verification | - | Low |
| DA-5 | Geographic coordinates are accurate for spatial analysis | Data | Pending | Coordinate validation | - | Medium |
| DA-6 | Customer IDs uniquely identify individual customers | Data | Pending | Uniqueness check | - | High |
| DA-7 | Order timestamps are in consistent timezone (Brazilian) | Data | Pending | Timestamp analysis | - | Low |

---

### Technical Assumptions

| ID | Assumption | Category | Status | Validation Method | Finding | Impact if Invalid |
|----|------------|----------|--------|-------------------|---------|-------------------|
| TA-1 | Python 3.12+ is available on all team machines | Technical | Pending | Environment check | - | Medium |
| TA-2 | All required Python libraries can be installed via pip | Technical | Pending | requirements.txt testing | - | Low |
| TA-3 | Power BI Desktop is available for dashboard development | Technical | Pending | Tool verification | - | Medium |
| TA-4 | Jupyter Notebook can handle dataset sizes (100K+ rows) | Technical | Pending | Performance testing | - | Low |
| TA-5 | Git is available for version control | Technical | Pending | Installation check | - | Medium |
| TA-6 | Dataset files are in valid CSV format | Technical | Pending | File format check | - | Low |

---

### Business Assumptions

| ID | Assumption | Category | Status | Validation Method | Finding | Impact if Invalid |
|----|------------|----------|--------|-------------------|---------|-------------------|
| BA-1 | The business questions defined are relevant to stakeholders | Business | Pending | Stakeholder review | - | High |
| BA-2 | KPIs defined align with business priorities | Business | Pending | Stakeholder validation | - | High |
| BA-3 | The dataset period (2016-2018) is sufficient for analysis | Business | Pending | Data exploration | - | Medium |
| BA-4 | Brazilian e-commerce patterns are relevant for portfolio展示 | Business | Pending | Market research | - | Low |
| BA-5 | Olist is representative of marketplace business models | Business | Pending | Domain knowledge | - | Medium |

---

### Methodology Assumptions

| ID | Assumption | Category | Status | Validation Method | Finding | Impact if Invalid |
|----|------------|----------|--------|-------------------|---------|-------------------|
| MA-1 | CRISP-DM is appropriate for this type of analytics project | Methodology | Validated | Literature review | Validated | High |
| MA-2 | The 10-phase structure is suitable for the project scope | Methodology | Validated | Project planning review | Validated | Medium |
| MA-3 | Sequential phase completion is the best approach | Methodology | Validated | Best practices review | Validated | Medium |
| MA-4 | Peer review improves quality of deliverables | Methodology | Validated | Industry standards | Validated | Medium |

---

### Resource Assumptions

| ID | Assumption | Category | Status | Validation Method | Finding | Impact if Invalid |
|----|------------|----------|--------|-------------------|---------|-------------------|
| RA-1 | All 5 team members will be available throughout the project | Resource | Pending | Team availability check | - | High |
| RA-2 | Team members have basic Python proficiency | Resource | Pending | Skills assessment | - | High |
| RA-3 | Team members have access to required software | Resource | Pending | Tool availability check | - | Medium |
| RA-4 | Sufficient time is available for project completion | Resource | Pending | Timeline review | - | High |
| RA-5 | Academic supervisor will be available for guidance | Resource | Pending | Availability confirmation | - | Medium |

---

## Assumption Validation Status

| Status | Count | Description |
|--------|-------|-------------|
| Validated | 4 | Assumption confirmed true |
| Pending | 21 | Awaiting validation |
| Invalid | 0 | Assumption proven false |
| Deprecated | 0 | Assumption no longer relevant |

---

## Assumption Impact Analysis

### High Impact Assumptions (If Invalid)

| ID | Assumption | Potential Impact | Contingency Plan |
|----|------------|------------------|------------------|
| DA-2 | Missing values are random | Analysis bias, incorrect imputation | Use multiple imputation methods, document limitations |
| DA-3 | Data accurately reflects transactions | All analysis results unreliable | Cross-validate with multiple tables |
| DA-6 | Customer IDs are unique | Customer analysis incorrect | Validate before customer analytics |
| BA-1 | Business questions are relevant | Analysis doesn't meet needs | Revisit with stakeholders |
| BA-2 | KPIs align with priorities | Dashboards not useful | Validate with stakeholders |
| RA-1 | Team availability | Project delays | Cross-training, documentation |
| RA-2 | Team Python proficiency | Code quality issues | Training, peer review |
| RA-4 | Sufficient time available | Incomplete project | Prioritize, scope control |

---

## Assumption Tracking Process

1. **Document**: Record assumption with ID and description
2. **Categorize**: Assign category (Data, Technical, Business, Methodology, Resource)
3. **Assess**: Determine impact if invalid
4. **Validate**: Plan validation method
5. **Track**: Update status as validation occurs
6. **Document**: Record findings

---

## Recent Updates

| Date | Assumption | Status Change | Notes |
|------|------------|---------------|-------|
| July 2026 | MA-1 | Pending → Validated | CRISP-DM is industry standard |
| July 2026 | MA-2 | Pending → Validated | 10-phase structure appropriate |
| July 2026 | MA-3 | Pending → Validated | Sequential approach recommended |
| July 2026 | MA-4 | Pending → Validated | Peer review is best practice |

---

*Document Version: 1.0*  
*Last Updated: July 2026*  
*Owner: Member 5 (Integration Lead)*

# Project Roadmap

## MarketPulse

**Document Type**: Project Roadmap  
**Domain**: Multi-domain (Olist Marketplace primary; Instacart Phase 01–04 rebuild active)  
**Version**: 1.1  
**Date**: August 2026  
**Author**: Enterprise Analytics Consulting Team

---

## Purpose

This document provides a detailed roadmap for all CRISP-DM phases, including objectives, inputs, outputs, deliverables, dependencies, validation criteria, and exit criteria for each phase.

---

## Roadmap Overview

```
Phase 00: Project Planning (Week 1)
    ↓
Phase 01: Business Understanding (Week 2)
    ↓
Phase 02: Data Understanding (Week 3)
    ↓
Phase 03: Data Preparation (Week 3-4)
    ↓
Phase 04: Exploratory Data Analysis (Week 4-5)
    ↓
Phase 05: Statistical Analysis (Week 5-6)
    ↓
Phase 06: Machine Learning (Week 6-7)
    ↓
Phase 07: Business Intelligence (Week 7-8)
    ↓
Phase 08: Business Insights (Week 8)
    ↓
Phase 09: Documentation & Presentation (Week 9)
```

---

## Phase 00: Project Planning & Enterprise Foundation

**Duration**: 1-2 days  
**Owner**: Member 5 (Integration Lead)

### Objectives
- Establish project governance and structure
- Define team roles and responsibilities
- Create enterprise standards and documentation
- Set up development environment

### Inputs
- Master Project Prompt (v2.0)
- Team composition (5 members)
- Technology stack requirements
- CRISP-DM methodology guidelines

### Outputs
- Project directory structure
- Executive Project Charter
- Stakeholder Analysis
- Business Objectives
- Business Questions (30 questions)
- KPI Definitions (20 KPIs)
- Risk Register (20 risks)
- Assumptions Log
- Data Governance Framework
- Enterprise Standards
- Repository Strategy
- Project Roadmap (this document)
- Quality Assurance Framework

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Executive Charter | Markdown | docs/proposal/ |
| Stakeholder Analysis | Markdown | docs/methodology/ |
| Business Objectives | Markdown | docs/methodology/ |
| Business Questions | Markdown | docs/methodology/ |
| KPI Definitions | Markdown | docs/methodology/ |
| Risk Register | Markdown | docs/governance/ |
| Assumptions Log | Markdown | docs/governance/ |
| Data Governance | Markdown | docs/governance/ |
| Enterprise Standards | Markdown | docs/governance/ |
| Repository Strategy | Markdown | docs/references/ |
| Project Roadmap | Markdown | docs/methodology/ |
| Quality Framework | Markdown | docs/methodology/ |

### Dependencies
- Team members identified
- Project requirements documented
- Technology stack selected

### Validation Criteria
- All documents reviewed by team
- Enterprise standards approved
- Directory structure verified

### Exit Criteria
- [ ] All Phase 00 deliverables complete
- [ ] Team members have reviewed all documents
- [ ] No blocking issues identified
- [ ] Phase 01 kickoff approved

---

## Phase 01: Business Understanding

**Duration**: 1-2 days  
**Owner**: Member 1 (Olist Domain Lead)

### Objectives
- Understand business context and objectives
- Define success criteria
- Document business requirements
- Identify data sources

### Inputs
- Executive Charter
- Stakeholder Analysis
- Business Questions
- KPI Definitions

### Outputs
- Business context document
- Success criteria definition
- Business requirements specification
- Data source identification

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Business Context | Markdown | 01_business_understanding/ |
| Success Criteria | Markdown | 01_business_understanding/ |
| Requirements Spec | Markdown | 01_business_understanding/ |
| Data Sources | Markdown | 01_business_understanding/ |

### Dependencies
- Phase 00 complete
- Stakeholder Analysis available
- Business Questions documented

### Validation Criteria
- Business context understood
- Success criteria measurable
- Requirements complete and clear

### Exit Criteria
- [ ] Business objectives documented
- [ ] Success criteria defined
- [ ] Requirements approved
- [ ] Ready for data understanding

---

## Phase 02: Data Understanding

**Duration**: 1-2 days  
**Owner**: Member 1 (Olist Domain Lead)

### Objectives
- Collect and inventory all data
- Describe data structure and content
- Verify data quality
- Document data limitations

### Inputs
- Business Context (Phase 01)
- Dataset files (9 CSV files)

### Outputs
- Data inventory
- Data dictionary
- Data quality report
- Initial observations

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Data Inventory | Markdown | 02_data_understanding/ |
| Data Dictionary | Markdown | 02_data_understanding/ |
| Data Quality Report | Markdown + Notebook | 02_data_understanding/ |
| Initial Observations | Markdown | 02_data_understanding/ |

### Dependencies
- Phase 01 complete
- Datasets downloaded and available

### Validation Criteria
- All datasets inventoried
- Data quality issues documented
- Data dictionary complete

### Exit Criteria
- [ ] Data inventory complete
- [ ] Data quality assessed
- [ ] Limitations documented
- [ ] Ready for data preparation

---

## Phase 03: Data Preparation

**Duration**: 2-3 days  
**Owner**: Member 1 (Olist Domain Lead)

### Objectives
- Select relevant data
- Clean data quality issues
- Construct new features
- Integrate multiple tables
- Format for analysis

### Inputs
- Data Inventory (Phase 02)
- Data Quality Report (Phase 02)
- Business Questions

### Outputs
- Cleaned datasets
- Feature-engineered datasets
- Integrated analysis dataset
- Data preparation notebook

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Data Cleaning Notebook | Jupyter | 03_data_preparation/ |
| Feature Engineering Notebook | Jupyter | 03_data_preparation/ |
| Cleaned Dataset | CSV/Parquet | datasets/processed/ |
| Data Prep Report | Markdown | 03_data_preparation/ |

### Dependencies
- Phase 02 complete
- Data quality issues identified

### Validation Criteria
- Missing values handled
- Duplicates removed
- Data types correct
- Features engineered
- Tables integrated

### Exit Criteria
- [ ] Clean dataset created
- [ ] Feature engineering complete
- [ ] Data preparation documented
- [ ] Ready for EDA

---

## Phase 04: Exploratory Data Analysis

**Duration**: 3-4 days  
**Owner**: Member 1 (Olist Domain Lead)

### Objectives
- Discover patterns and relationships
- Identify trends and anomalies
- Create comprehensive visualizations
- Document initial insights

### Inputs
- Clean Dataset (Phase 03)
- Business Questions
- KPI Definitions

### Outputs
- EDA notebooks
- Visualization gallery
- Pattern documentation
- Initial insights

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Univariate Analysis | Jupyter | 04_eda/ |
| Bivariate Analysis | Jupyter | 04_eda/ |
| Multivariate Analysis | Jupyter | 04_eda/ |
| Temporal Analysis | Jupyter | 04_eda/ |
| EDA Summary | Markdown | 04_eda/ |

### Dependencies
- Phase 03 complete
- Clean dataset available

### Validation Criteria
- All variables analyzed
- Relationships documented
- Visualizations created
- Insights recorded

### Exit Criteria
- [ ] All EDA notebooks complete
- [ ] Key patterns identified
- [ ] Visualizations publication-ready
- [ ] Ready for statistical analysis

---

## Phase 05: Statistical Analysis

**Duration**: 2-3 days  
**Owner**: Member 1 (Olist Domain Lead)

### Objectives
- Test statistical hypotheses
- Validate findings from EDA
- Perform correlation analysis
- Document statistical significance

### Inputs
- EDA Findings (Phase 04)
- Business Questions
- Clean Dataset

### Outputs
- Statistical analysis notebooks
- Hypothesis test results
- Correlation analysis
- Statistical reports

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Descriptive Statistics | Jupyter | 05_statistics/ |
| Hypothesis Testing | Jupyter | 05_statistics/ |
| Correlation Analysis | Jupyter | 05_statistics/ |
| Statistical Report | Markdown | 05_statistics/ |

### Dependencies
- Phase 04 complete
- EDA findings available

### Validation Criteria
- Hypotheses documented
- Tests properly conducted
- Results interpreted
- Limitations acknowledged

### Exit Criteria
- [ ] Statistical tests complete
- [ ] Hypotheses validated/rejected
- [ ] Statistical report complete
- [ ] Ready for machine learning

---

## Phase 06: Machine Learning

**Duration**: 3-4 days  
**Owner**: Member 1 (Olist Domain Lead)

### Objectives
- Build predictive and descriptive models
- Evaluate model performance
- Document model findings
- Provide business interpretations

### Inputs
- Statistical Analysis (Phase 05)
- Clean Dataset
- Business Questions

### Outputs
- ML notebooks
- Trained models
- Model evaluation reports
- Model documentation

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Customer Segmentation | Jupyter | 06_ml/ |
| Sales Prediction | Jupyter | 06_ml/ |
| Churn Prediction | Jupyter | 06_ml/ |
| Model Evaluation | Jupyter | 06_ml/ |
| ML Report | Markdown | 06_ml/ |

### Dependencies
- Phase 05 complete
- Statistical findings available

### Validation Criteria
- Models trained and evaluated
- Metrics reported
- Feature importance documented
- Limitations acknowledged

### Exit Criteria
- [ ] All models complete
- [ ] Model evaluation documented
- [ ] Business interpretations provided
- [ ] Ready for BI development

---

## Phase 07: Business Intelligence (Olist — Official Rebuild)

**Duration**: Multi-sprint (07.0–07.7)  
**Owner**: Member 5 (Integration Lead)

> **Important:** Olist Phase 07 is being **completely rebuilt**. The authoritative execution roadmap,
> governance, and sprint structure are defined in
> [`docs/roadmaps/PHASE_07_ROADMAP.md`](../roadmaps/PHASE_07_ROADMAP.md). Do not skip, merge, or
> automatically continue sprints. Previous Phase 07 artifacts are historical unless explicitly
> approved.

### Objectives
- Define the enterprise BI strategy and blueprint (07.0)
- Engineer business analysis and KPIs (07.1)
- Design the enterprise data warehouse architecture — Kimball / star schema (07.2)
- Implement the SQL Server enterprise data warehouse (07.3)
- Build the enterprise semantic model and KPI framework (07.4)
- Design the dashboard experience and unified MarketPulse design system (07.5)
- Develop the Power BI enterprise solution (07.6)
- Test, validate, and deliver to executives (07.7)

### Inputs
- Approved Phases 00–06 outputs (Olist)
- KPI Definitions
- Business Questions

### Outputs
- Enterprise BI Blueprint
- Business Requirements & KPI Catalog
- Logical EDW Design
- SQL Server Warehouse
- Semantic Model
- Dashboard Design Specification
- Power BI Solution
- Validation Reports

### Deliverables (per sprint — Notebook-First)

| Deliverable | Format | Location |
|-------------|--------|----------|
| Technical Notebook | Jupyter | `07_enterprise_bi/` |
| Executive Business PDF | PDF | `07_enterprise_bi/` |
| Diagrams (PlantUML → PNG/PDF) | PNG/PDF | `07_enterprise_bi/diagrams/` |
| SQL Scripts | SQL | `07_enterprise_bi/sql/` |
| DAX / Power BI | DAX/PBIX | `07_enterprise_bi/` |

### Dependencies
- Phase 06 complete ✅
- KPIs defined
- Data prepared

### Validation Criteria
- Dashboards functional
- KPIs calculating correctly
- Visualizations professional (unified MarketPulse identity, Light/Dark themes)
- Data model optimized

### Exit Criteria
- [ ] All eight sprints (07.0–07.7) individually reviewed and approved
- [ ] Technical notebooks complete
- [ ] Executive Business PDFs complete (standalone consulting reports, not notebook exports)
- [ ] SQL Server warehouse validated
- [ ] Semantic model validated
- [ ] Power BI solution complete
- [ ] All Quality Gates (G1–G6) pass

---

## Phase 08: Business Insights & Recommendations

**Duration**: 1-2 days  
**Owner**: Member 1 (Olist Domain Lead)

### Objectives
- Synthesize all findings
- Develop actionable recommendations
- Create executive summary
- Document business value

### Inputs
- All previous phase outputs
- Business Questions
- KPI Definitions

### Outputs
- Key findings document
- Recommendations report
- Executive summary
- Action plan

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Key Findings | Markdown | 08_insights/ |
| Recommendations | Markdown | 08_insights/ |
| Executive Summary | Markdown | 08_insights/ |
| Action Plan | Markdown | 08_insights/ |

### Dependencies
- All previous phases complete
- All findings documented

### Validation Criteria
- Findings are evidence-based
- Recommendations are actionable
- Executive summary is clear
- Action plan is realistic

### Exit Criteria
- [ ] All findings documented
- [ ] Recommendations prioritized
- [ ] Executive summary complete
- [ ] Ready for documentation

---

## Phase 09: Documentation & Presentation

**Duration**: 2-3 days  
**Owner**: Member 5 (Integration Lead)

### Objectives
- Finalize all documentation
- Create final presentation
- Prepare for evaluation
- Ensure repository readiness

### Inputs
- All phase outputs
- All documentation

### Outputs
- Final documentation
- Presentation slides
- Repository finalization
- Executive presentation

### Deliverables

| Deliverable | Format | Location |
|-------------|--------|----------|
| Final Report | Markdown | docs/reports/ |
| Presentation | PowerPoint | docs/presentation/ |
| Repository README | Markdown | root |
| Executive Presentation | PowerPoint | docs/presentation/ |

### Dependencies
- All previous phases complete
- All documentation reviewed

### Validation Criteria
- All documentation complete
- Presentation professional
- Repository ready for review
- All files organized

### Exit Criteria
- [ ] Documentation finalized
- [ ] Presentation complete
- [ ] Repository ready
- [ ] Project complete

---

## Timeline Summary

| Phase | Name | Duration | Start | End |
|-------|------|----------|-------|-----|
| 00 | Project Planning | 1-2 days | Week 1 | Week 1 |
| 01 | Business Understanding | 1-2 days | Week 2 | Week 2 |
| 02 | Data Understanding | 1-2 days | Week 2-3 | Week 3 |
| 03 | Data Preparation | 2-3 days | Week 3 | Week 3-4 |
| 04 | Exploratory Data Analysis | 3-4 days | Week 4 | Week 5 |
| 05 | Statistical Analysis | 2-3 days | Week 5 | Week 6 |
| 06 | Machine Learning | 3-4 days | Week 6 | Week 7 |
| 07 | Business Intelligence | 2-3 days | Week 7 | Week 8 |
| 08 | Business Insights | 1-2 days | Week 8 | Week 8 |
| 09 | Documentation & Presentation | 2-3 days | Week 9 | Week 9 |
| **Total** | | **18-28 days** | **Week 1** | **Week 9** |

---

## Critical Path

```
Phase 00 → Phase 01 → Phase 02 → Phase 03 → Phase 04 → Phase 05 → Phase 06 → Phase 07 → Phase 08 → Phase 09
```

**Critical Path Activities**: All phases are sequential for a single domain.

**Parallel Opportunities**: 
- Phase 07 (BI) can start partial work during Phase 06
- Documentation (Phase 09) can be updated throughout

---

*Document Version: 1.1*  
*Last Updated: August 2026*  
*Owner: Member 5 (Integration Lead)*

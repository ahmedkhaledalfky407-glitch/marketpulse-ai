# CRISP-DM Methodology Guide

## MarketPulse

---

## Overview

This document provides a comprehensive guide to the CRISP-DM (Cross-Industry Standard Process for Data Mining) methodology as applied to our MarketPulse project.

---

## What is CRISP-DM?

CRISP-DM is an open-standard process model for data mining and analytics projects. It provides a structured approach to planning, executing, and evaluating analytics projects across industries.

### Key Principles

1. **Business-Driven**: Every analysis must serve business objectives
2. **Iterative**: Phases can be revisited as needed
3. **Flexible**: Adaptable to different project types
4. **Comprehensive**: Covers the entire analytics lifecycle

---

## CRISP-DM Phases

### Phase 00: Project Planning

**Purpose**: Establish project foundation and governance

**Key Activities**:
- Define project scope and objectives
- Establish team roles and responsibilities
- Create project structure
- Set up development environment
- Define quality standards

**Deliverables**:
- Project charter
- RACI matrix
- Project structure
- Technology stack documentation
- Quality framework

---

### Phase 01: Business Understanding

**Purpose**: Understand business objectives and translate them into analytics problems

**Key Activities**:
- Determine business objectives
- Assess current situation
- Determine data mining goals
- Produce project plan

**Deliverables**:
- Business objectives document
- Stakeholder analysis
- Success criteria definition
- Data mining goals
- Project plan

**Key Questions**:
- What are the business goals?
- What is the current situation?
- What are the success criteria?
- What resources are available?

---

### Phase 02: Data Understanding

**Purpose**: Understand the data available for analysis

**Key Activities**:
- Collect initial data
- Describe data
- Explore data
- Verify data quality

**Deliverables**:
- Data inventory
- Data quality report
- Initial observations
- Data dictionary

**Key Questions**:
- What data is available?
- What is the data quality?
- What are the data limitations?
- What insights are already visible?

---

### Phase 03: Data Preparation

**Purpose**: Prepare data for analysis and modeling

**Key Activities**:
- Select data
- Clean data
- Construct new features
- Integrate data
- Format data

**Deliverables**:
- Clean datasets
- Feature engineering documentation
- Data transformation code
- Integrated datasets

**Key Steps**:
1. Handle missing values
2. Remove duplicates
3. Fix data types
4. Create new features
5. Normalize/standardize data
6. Encode categorical variables

---

### Phase 04: Exploratory Data Analysis (EDA)

**Purpose**: Discover patterns, relationships, and insights in data

**Key Activities**:
- Univariate analysis
- Bivariate analysis
- Multivariate analysis
- Temporal analysis
- Geographic analysis

**Deliverables**:
- EDA notebooks
- Visualization gallery
- Statistical summaries
- Pattern documentation

**Analysis Types**:

| Type | Focus | Methods |
|------|-------|---------|
| Univariate | Single variable | Histograms, box plots, summaries |
| Bivariate | Two variables | Scatter plots, correlation, crosstabs |
| Multivariate | Multiple variables | Pair plots, heatmaps, PCA |
| Temporal | Time-based | Time series, trends, seasonality |

---

### Phase 05: Statistical Analysis

**Purpose**: Apply statistical methods to validate findings

**Key Activities**:
- Descriptive statistics
- Inferential statistics
- Hypothesis testing
- Correlation analysis
- Significance testing

**Deliverables**:
- Statistical analysis notebooks
- Hypothesis test results
- Confidence intervals
- Statistical reports

**Common Tests**:

| Test | Purpose | When to Use |
|------|---------|-------------|
| t-test | Compare means | Two groups |
| ANOVA | Compare multiple means | Three+ groups |
| Chi-square | Test independence | Categorical data |
| Pearson/Spearman | Correlation | Continuous data |

---

### Phase 06: Machine Learning

**Purpose**: Build predictive and descriptive models

**Key Activities**:
- Select modeling technique
- Design test strategy
- Build model
- Assess model
- Tune model

**Deliverables**:
- Trained models
- Model evaluation reports
- Feature importance analysis
- Model documentation

**Model Types**:

| Type | Purpose | Examples |
|------|---------|----------|
| Classification | Predict categories | Logistic Regression, Random Forest, XGBoost |
| Regression | Predict values | Linear Regression, Ridge, Lasso |
| Clustering | Group similar items | K-Means, DBSCAN, Hierarchical |
| Association | Find relationships | Apriori, FP-Growth |

**Evaluation Metrics**:

| Metric | Use Case |
|--------|----------|
| Accuracy | Balanced classification |
| Precision | Minimize false positives |
| Recall | Minimize false negatives |
| F1-Score | Balanced precision/recall |
| RMSE | Regression |
| R² | Regression fit |
| Silhouette | Clustering quality |

---

### Phase 07: Business Intelligence

**Purpose**: Create interactive dashboards and reports

**Key Activities**:
- Define KPIs
- Design data models
- Build dashboards
- Create reports
- Publish insights

**Deliverables**:
- Power BI dashboards
- KPI definitions
- Data models
- Published reports

**Dashboard Best Practices**:
1. Start with key metrics
2. Use consistent color scheme
3. Make it interactive
4. Optimize for performance
5. Tell a story

---

### Phase 08: Business Insights & Recommendations

**Purpose**: Translate analysis into actionable business recommendations

**Key Activities**:
- Summarize key findings
- Develop recommendations
- Create executive summary
- Define action items

**Deliverables**:
- Key findings document
- Recommendations report
- Executive summary
- Action plan

**Recommendation Framework**:

1. **Finding**: What did we discover?
2. **Insight**: What does it mean?
3. **Recommendation**: What should we do?
4. **Impact**: What will be the result?
5. **Effort**: What resources are needed?

---

### Phase 09: Final Integration

**Purpose**: Integrate all domains and create final deliverables

**Key Activities**:
- Cross-domain analysis
- Executive reporting
- Final documentation
- Presentation preparation

**Deliverables**:
- Integrated analysis
- Executive report
- Final presentation
- Repository finalization

---

## CRISP-DM Cycle

```
    ┌─────────────────────────────────────────────────────────┐
    │                                                         │
    │   ┌─────────────┐                                      │
    │   │  Business   │                                      │
    │   │ Understanding│                                      │
    │   └──────┬──────┘                                      │
    │          │                                              │
    │          ▼                                              │
    │   ┌─────────────┐    ┌─────────────┐                   │
    │   │    Data     │───▶│    Data     │                   │
    │   │ Understanding│    │ Preparation │                   │
    │   └─────────────┘    └──────┬──────┘                   │
    │          ▲                  │                           │
    │          │                  ▼                           │
    │   ┌──────┴──────┐    ┌─────────────┐                   │
    │   │  Evaluation │◀───│   Modeling  │                   │
    │   └──────┬──────┘    └─────────────┘                   │
    │          │                                              │
    │          ▼                                              │
    │   ┌─────────────┐                                      │
    │   │  Deployment │                                      │
    │   └─────────────┘                                      │
    │                                                         │
    └─────────────────────────────────────────────────────────┘
```

---

## Project Adaptation

### For This Project

We adapt CRISP-DM to include:

1. **Phase 00**: Project Planning (pre-CRISP-DM)
2. **Phase 04**: EDA (expanded from Data Understanding)
3. **Phase 05**: Statistical Analysis (expanded from Modeling)
4. **Phase 07**: Business Intelligence (post-Modeling)
5. **Phase 08**: Business Insights (post-Evaluation)
6. **Phase 09**: Final Integration (post-Deployment)

### Domain Independence

Each business domain is treated as an independent CRISP-DM project:

- Olist Marketplace → Full CRISP-DM cycle
- Marketing Funnel → Full CRISP-DM cycle
- Amazon Reviews → Full CRISP-DM cycle
- Instacart Basket → Full CRISP-DM cycle

### Final Integration

After all domains are complete, we perform:

1. Cross-domain analysis
2. Unified executive reporting
3. Enterprise-level insights

---

## References

1. CRISP-DM 1.0: Step-by-step data mining guide
2. IBM SPSS Modeler Documentation
3. Data Mining: Concepts and Techniques (Han & Kamber)

---

*Document Version: 1.0*  
*Last Updated: July 2026*  
*Owner: Member 5 (Integration Lead)*

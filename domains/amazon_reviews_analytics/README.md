# Amazon Reviews Analytics

[![Status](https://img.shields.io/badge/status-Complete-brightgreen.svg)]()
[![CRISP-DM](https://img.shields.io/badge/methodology-CRISP--DM-blue.svg)]()
[![Python](https://img.shields.io/badge/python-3.13-3776AB.svg)](https://www.python.org/)

> End-to-end analysis of **21,657 Amazon customer reviews** (Aug 2007 – Sep 2024) across 9 countries —
> from business understanding through statistical hypothesis testing to a deployed sentiment classifier.

---

## Domain Overview

| Attribute | Value |
|-----------|-------|
| **Dataset** | Amazon Fine Food Reviews (Trustpilot export) |
| **Rows** | 21,657 customer reviews |
| **Columns** | 9 raw → 23 engineered features |
| **Date Range** | August 2007 – September 2024 |
| **Countries** | 9 (US, GB, DE, FR, AU, CA, IN, NL, IE + others) |
| **Methodology** | CRISP-DM (7 phases) |
| **Status** | ✅ Complete |

---

## Phases

| # | Phase | Notebook / File | Status |
|---|-------|----------------|--------|
| 01 | Business Understanding | [`01_business_understanding/01_business_understanding.ipynb`](01_business_understanding/01_business_understanding.ipynb) | ✅ Complete |
| 02 | Data Understanding | [`02_data_understanding/02_data_understanding.ipynb`](02_data_understanding/02_data_understanding.ipynb) | ✅ Complete |
| 03 | Data Preparation | [`03_data_preparation/03_data_preparation.ipynb`](03_data_preparation/03_data_preparation.ipynb) | ✅ Complete |
| 04 | Exploratory Data Analysis | [`04_eda/amazon_reviews_analytics_04_eda.ipynb`](04_eda/amazon_reviews_analytics_04_eda.ipynb) | ✅ Complete |
| 05 | Statistical Analysis | [`05_statistical_analysis/05_statistical_analysis.ipynb`](05_statistical_analysis/05_statistical_analysis.ipynb) | ✅ Complete |
| 06 | Machine Learning | [`06_machine_learning/06_machine_learning.ipynb`](06_machine_learning/06_machine_learning.ipynb) | ✅ Complete |
| 07 | Business Insights | [`07_business_insights/README.md`](07_business_insights/README.md) | ✅ Complete |

---

## Key Highlights

### Business Understanding (Phase 01)
- **6 stakeholders** identified with distinct objectives
- **13 prioritised business questions** (High/Medium/Low)
- **7 KPIs** defined and mapped to business owners

### Data Understanding (Phase 02)
- 9-column schema fully documented with business purpose
- Rating embedded as text (`"Rated N out of 5 stars"`) — parsing strategy defined
- Key limitation identified: **no product or seller identifiers** in the dataset

### Data Preparation (Phase 03)
- Rating and Review Count parsed from embedded text to numeric
- Two date columns parsed to datetime (Review Date, Date of Experience)
- **14 features engineered**: rating_group, review_lag_days, temporal features, text metrics, reviewer_experience, review_age_years
- Output: `datasets/processed/amazon_reviews/amazon_reviews_cleaned.csv`

### Exploratory Data Analysis (Phase 04)
13 charts across 7 analysis dimensions:
- Rating distribution and sentiment breakdown
- Annual and monthly review volume trends
- Geographic analysis across 9 countries
- Reviewer experience profiling
- Review text length and quality analysis
- Temporal patterns and review lag
- Cross-country sentiment heatmaps

### Statistical Analysis (Phase 05)
5 formal hypotheses tested at **α = 0.05** (Bonferroni-adjusted α = 0.010):

| Hypothesis | Test | Topic |
|------------|------|-------|
| H1 | Kruskal-Wallis | Rating differs by country |
| H2 | Spearman ρ | Review length correlates with rating |
| H3 | Kruskal-Wallis | Reviewer experience affects rating |
| H4 | Mann-Whitney U | Weekend vs. weekday rating |
| H5 | Spearman ρ | Temporal rating trend (year) |

### Machine Learning (Phase 06)
- **Task:** Multi-class sentiment classification (positive / neutral / negative)
- **Features:** 10 numeric + 2 categorical (12 total structured features)
- **Models compared:** Baseline → Logistic Regression → Random Forest → Gradient Boosting
- **Selection criterion:** F1 Macro (best for imbalanced classes)
- **Artifacts:** `sentiment_pipeline.joblib`, `model_card.json`, `metrics_report.json`

### Business Insights (Phase 07)
**10 actionable recommendations** for 5 stakeholder groups:
- Customer Experience: Negative review fast-track, holiday support surge
- Product Management: ML-powered quality scoring, power-user feedback weighting
- Marketing & Growth: Regional strategy differentiation, advocate community
- Data Science: NLP extension, real-time pipeline
- Executive: Annual platform sentiment healthcheck, data enrichment

---

## Running the Notebooks

```bash
# Prerequisites
pip install -r requirements.txt

# Download dataset (see datasets/README.md for source links)
# Place Amazon_Reviews.csv in: datasets/raw/amazon_reviews/

# Run phases in order:
# 1. Open 01_business_understanding/01_business_understanding.ipynb
# 2. Open 02_data_understanding/02_data_understanding.ipynb
# 3. Open 03_data_preparation/03_data_preparation.ipynb  ← generates processed CSV
# 4. Open 04_eda/amazon_reviews_analytics_04_eda.ipynb
# 5. Open 05_statistical_analysis/05_statistical_analysis.ipynb
# 6. Open 06_machine_learning/06_machine_learning.ipynb  ← generates model artifacts
```

---

## Directory Structure

```
amazon_reviews_analytics/
├── 01_business_understanding/
│   └── 01_business_understanding.ipynb
├── 02_data_understanding/
│   └── 02_data_understanding.ipynb
├── 03_data_preparation/
│   └── 03_data_preparation.ipynb
├── 04_eda/
│   ├── amazon_reviews_analytics_04_eda.ipynb
│   └── fig_*.png  (13 chart files)
├── 05_statistical_analysis/
│   └── 05_statistical_analysis.ipynb
├── 06_machine_learning/
│   ├── 06_machine_learning.ipynb
│   └── artifacts/
│       ├── sentiment_pipeline.joblib
│       ├── model_card.json
│       └── metrics_report.json
├── 07_business_insights/
│   └── README.md
└── README.md                  ← this file
```

---

## Data

Raw data (`datasets/raw/amazon_reviews/Amazon_Reviews.csv`) is not committed to Git due to size and licensing. See [`datasets/README.md`](../../datasets/README.md) for download instructions.

The processed output (`datasets/processed/amazon_reviews/amazon_reviews_cleaned.csv`) is generated by running Phase 03.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Data / ML | Python 3.13, pandas, scikit-learn, scipy, joblib |
| Visualisation | matplotlib, seaborn |
| Notebooks | Jupyter |

---

*Domain Status: ✅ COMPLETE — All 7 phases delivered.*

*Last Updated: July 2026*

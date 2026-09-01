# Enterprise Standards

## MarketPulse

**Document Type**: Enterprise Standards Guide  
**Domain**: Olist Marketplace Intelligence  
**Version**: 1.0  
**Date**: July 2026  
**Author**: Enterprise Analytics Consulting Team

---

## Purpose

This document defines all naming conventions, coding standards, and formatting guidelines for the project. Consistent standards ensure professional quality and facilitate collaboration across 5 team members.

---

## Folder Naming Conventions

### Pattern
- **Format**: `lowercase_with_underscores`
- **Examples**: `01_business_understanding`, `exploratory_data_analysis`
- **Never**: Use spaces, special characters, or camelCase

### Domain Structure
```
domains/
├── olist_marketplace/
│   ├── 01_business_understanding/
│   ├── 02_data_understanding/
│   ├── 03_data_preparation/
│   ├── 04_exploratory_data_analysis/
│   ├── 05_statistical_analysis/
│   ├── 06_machine_learning/
│   ├── 08_business_insights/
│   └── reports/
```

---

## File Naming Conventions

### Notebooks
- **Pattern**: `snake_case.ipynb`
- **Examples**: `univariate_analysis.ipynb`, `customer_segmentation.ipynb`
- **Prefix with numbers for ordering**: `01_data_loading.ipynb`, `02_exploration.ipynb`

### Markdown Files
- **Pattern**: `snake_case.md`
- **Examples**: `business_objectives.md`, `risk_register.md`

### Python Files
- **Pattern**: `snake_case.py`
- **Examples**: `helper_functions.py`, `visualization_utils.py`

### Data Files
- **Pattern**: `snake_case.csv` or `snake_case.parquet`
- **Examples**: `cleaned_orders.csv`, `customer_features.parquet`

---

## Variable Naming Conventions

### Python Variables
```python
# Use snake_case
total_revenue = 0
customer_count = 0
average_order_value = 0.0

# Boolean variables should indicate True/False
is_delivered = True
has_review = False

# Constants should be UPPER_SNAKE_CASE
MAX_ROWS = 100000
DEFAULT_FIGURE_SIZE = (12, 6)
```

### DataFrame Columns
```python
# Use snake_case, lowercase
df['order_id']
df['customer_unique_id']
df['payment_value']
df['review_score']

# Date columns
df['order_purchase_timestamp']
df['order_delivered_customer_date']

# Calculated columns
df['delivery_days']
df['revenue']
df['profit_margin']
```

### Function Names
```python
# Use snake_case, verb first
def calculate_total_revenue():
def analyze_customer_segments():
def plot_sales_trends():
def validate_data_quality():
```

### Class Names
```python
# Use PascalCase
class CustomerSegmentation:
class SalesAnalysis:
class DataValidator:
```

---

## Python Code Standards

### PEP 8 Compliance

| Rule | Standard | Example |
|------|----------|---------|
| Indentation | 4 spaces | `def function():` |
| Line Length | ≤ 88 characters | Black default |
| Imports | At top, grouped | stdlib, third-party, local |
| Quotes | Single or double, consistent | `'string'` or `"string"` |
| Spacing | Spaces around operators | `x = 1 + 2` |

### Import Order
```python
# 1. Standard library
import os
import sys
from pathlib import Path

# 2. Third-party libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 3. Local modules
from shared.utilities import helper_functions as hf
```

### Docstring Style (Google)
```python
def calculate_revenue(df: pd.DataFrame, category: str) -> float:
    """Calculate total revenue for a specific category.
    
    Args:
        df: DataFrame containing order data
        category: Product category name
        
    Returns:
        Total revenue for the specified category
        
    Raises:
        ValueError: If category not found in data
        
    Example:
        >>> revenue = calculate_revenue(df, 'electronics')
        >>> print(f"Total revenue: ${revenue:,.2f}")
    """
    pass
```

### Type Hints
```python
def process_orders(
    orders: pd.DataFrame,
    start_date: str,
    end_date: str
) -> pd.DataFrame:
    """Process orders within date range."""
    pass
```

---

## Markdown Standards

### Heading Hierarchy
```markdown
# H1: Document Title (one per document)
## H2: Major Sections
### H3: Subsections
#### H4: Minor Sections (use sparingly)
```

### Table Format
```markdown
| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Value 1  | Value 2  | Value 3  |
| Value 4  | Value 5  | Value 6  |
```

### Code Blocks
````markdown
```python
# Always specify language
code_here()
```
````

### Badges
```markdown
![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Status](https://img.shields.io/badge/Status-Active-green.svg)
```

---

## Visualization Standards

### Color Palette

```python
# Professional Business Palette
COLORS = {
    'primary': '#2E86AB',      # Blue
    'secondary': '#A23B72',    # Purple
    'accent': '#F18F01',       # Orange
    'success': '#2ECC71',      # Green
    'warning': '#F39C12',      # Yellow
    'danger': '#E74C3C',       # Red
    'neutral': '#95A5A6',      # Gray
}

# Category Colors (up to 10)
CATEGORY_COLORS = [
    '#2E86AB', '#A23B72', '#F18F01', '#2ECC71', '#E74C3C',
    '#9B59B6', '#3498DB', '#1ABC9C', '#F39C12', '#E67E22'
]
```

### Chart Requirements

| Element | Requirement |
|---------|-------------|
| **Title** | Descriptive, centered, 12-14pt |
| **Axis Labels** | Clear, with units |
| **Legend** | When needed, upper right or outside |
| **Font** | Sans-serif, readable size |
| **Figure Size** | 12x6 for standard, 10x10 for heatmaps |
| **Resolution** | 100 DPI minimum |
| **Grid** | Light gray, subtle |

### Chart Types by Use Case

| Use Case | Recommended Chart |
|----------|-------------------|
| Trend over time | Line chart |
| Comparison | Bar chart |
| Distribution | Histogram, box plot |
| Relationship | Scatter plot |
| Composition | Pie chart (≤5 categories), treemap |
| Geographic | Choropleth map, scatter map |
| Correlation | Heatmap |

---

## Notebook Structure

### Required Sections

```markdown
# [Analysis Title]

## Executive Summary
[2-3 sentence overview]

## 1. Setup & Imports
[Environment configuration]

## 2. Data Loading
[Load and verify data]

## 3. Data Exploration
[Initial exploration]

## 4. Analysis
[Main analysis work]

## 5. Visualization
[Key visualizations]

## 6. Key Insights
[Business findings]

## 7. Recommendations
[Actionable next steps]

## 8. Conclusion
[Summary and implications]
```

### Markdown Cell Standards

- **Between every code cell**
- **Explain what the next code block does**
- **Provide business context**
- **Document assumptions**

---

## Documentation Standards

### README Structure

```markdown
# [Title]

## Overview
## Objectives
## Tasks
## Deliverables
## Key Findings
## Next Steps
## References
```

### Documentation Checklist

- [ ] Title is descriptive
- [ ] Overview explains purpose
- [ ] Objectives are measurable
- [ ] Tasks have owners and due dates
- [ ] Deliverables are listed
- [ ] Key findings are business-focused
- [ ] Next steps are actionable

---

## Git Standards

### Commit Messages
```
type(scope): brief description

- detail 1
- detail 2

Types: feat, fix, docs, style, refactor, test, chore
Examples:
- feat(analysis): add customer segmentation notebook
- docs(charter): update executive summary
- fix(visualization): correct axis labels
```

### Branch Naming
```
main                    # Production branch
develop                 # Development branch
feature/analysis-eda    # Feature branches
feature/ml-models       # Model development
docs/update-readme      # Documentation updates
```

---

## Quality Checklist

### Before Committing

- [ ] Code follows PEP 8
- [ ] Variables have descriptive names
- [ ] Functions have docstrings
- [ ] Markdown cells explain code
- [ ] Visualizations have titles/labels
- [ ] No hardcoded values
- [ ] No sensitive data exposed

### Before Merging

- [ ] Peer review completed
- [ ] All tests passing
- [ ] Documentation updated
- [ ] Branch up to date with main

---

*Document Version: 1.0*  
*Last Updated: July 2026*  
*Owner: Member 5 (Integration Lead)*

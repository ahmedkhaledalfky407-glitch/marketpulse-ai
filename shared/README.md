# Shared Resources

This directory contains shared resources, templates, and utilities used across all domains in the MarketPulse project.

---

## Directory Structure

```
shared/
├── notebook_templates/    # Jupyter notebook templates
├── utilities/             # Helper functions and utilities
├── styles/                # Visualization styles and themes
├── themes/                # Color themes and palettes
└── assets/                # Shared assets (images, logos, etc.)
```

---

## Notebook Templates

### Analysis Template
- **File**: `notebook_templates/analysis_template.ipynb`
- **Purpose**: Standard template for all analysis notebooks
- **Sections**: Executive Summary, Setup, Data Loading, Analysis, Visualization, Insights, Recommendations

### Phase README Template
- **File**: `notebook_templates/phase_readme_template.md`
- **Purpose**: Standard template for phase documentation
- **Sections**: Overview, Objectives, Tasks, Deliverables, Key Findings

---

## Utilities

### Helper Functions
- **Location**: `utilities/`
- **Purpose**: Reusable functions for common tasks
- **Usage**: Import in notebooks as needed

### Common Utilities
```python
# Example usage
from shared.utilities import data_utils
from shared.utilities import visualization_utils
from shared.utilities import statistics_utils
```

---

## Styles

### Visualization Styles
- **Location**: `styles/`
- **Purpose**: Consistent visualization styling
- **Usage**: Apply to all matplotlib/seaborn plots

### Style Guidelines
- Professional color palette
- Consistent fonts and sizes
- Publication-ready formatting

---

## Themes

### Color Themes
- **Location**: `themes/`
- **Purpose**: Consistent color schemes
- **Usage**: Apply to all visualizations

### Available Themes
- `business_theme.py` - Professional business colors
- `domain_themes.py` - Domain-specific colors

---

## Usage Guidelines

1. **Importing**: Use relative imports from project root
2. **Documentation**: All utilities must have docstrings
3. **Testing**: Test utilities before sharing
4. **Versioning**: Document changes in changelog

---

## Adding New Resources

1. Create the resource in the appropriate subdirectory
2. Add documentation (README or docstrings)
3. Update this README if adding new categories
4. Test the resource before committing

---

*Last Updated: July 2026*

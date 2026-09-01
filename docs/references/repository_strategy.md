# Repository Strategy

## MarketPulse

**Document Type**: Repository Strategy  
**Domain**: Olist Marketplace Intelligence  
**Version**: 1.0  
**Date**: July 2026  
**Author**: Enterprise Analytics Consulting Team

---

## Purpose

This document defines the Git repository strategy, including folder organization, branch strategy, versioning, and collaboration workflows.

---

## Folder Organization

### Complete Structure

```
enterprise-ecommerce-analytics/
│
├── README.md                          # Project overview
├── LICENSE                            # MIT License
├── requirements.txt                   # Python dependencies
├── environment.yml                    # Conda environment (optional)
│
├── docs/                              # Project documentation
│   ├── proposal/                      # Project proposal
│   │   └── executive_charter.md
│   ├── methodology/                   # Methodology documentation
│   │   ├── crisp_dm_guide.md
│   │   ├── raci_matrix.md
│   │   ├── stakeholder_analysis.md
│   │   ├── business_objectives.md
│   │   ├── business_questions.md
│   │   └── kpi_definitions.md
│   ├── governance/                    # Governance documentation
│   │   ├── data_governance.md
│   │   ├── risk_register.md
│   │   ├── assumptions_log.md
│   │   └── enterprise_standards.md
│   ├── reports/                       # Phase reports
│   │   └── phase_00_summary.md
│   └── references/                    # Reference materials
│
├── datasets/                          # Data storage
│   ├── raw/                           # Original datasets
│   │   ├── olist_marketplace/
│   │   ├── marketing_funnel/
│   │   ├── amazon_reviews/
│   │   └── instacart/
│   ├── processed/                     # Cleaned datasets
│   └── external/                      # External data
│
├── domains/                           # Business domains
│   ├── olist_marketplace/             # Domain 01
│   │   ├── 01_business_understanding/
│   │   ├── 02_data_understanding/
│   │   ├── 03_data_preparation/
│   │   ├── 04_exploratory_data_analysis/
│   │   ├── 05_statistical_analysis/
│   │   ├── 06_machine_learning/
│   │   ├── 08_business_insights/
│   │   └── reports/
│   ├── olist_marketing_funnel/        # Domain 02
│   ├── amazon_reviews_analytics/      # Domain 03
│   └── instacart/                     # Domain 04
│
├── archive/                           # Superseded work (integration, power_bi) — see archive/README.md
│
└── shared/                            # Shared resources
    ├── notebook_templates/
    └── utilities/
```

> **Scope note:** The `integration/` and `power_bi/` workstreams were de-scoped; their material is
> preserved in [`archive/`](../../archive/README.md).

---

## Branch Strategy

### Branch Types

| Branch | Purpose | Lifetime | Protection |
|--------|---------|----------|------------|
| `main` | Production-ready code | Permanent | Protected, no direct commits |
| `develop` | Integration branch | Permanent | Protected, PR required |
| `feature/*` | New features | Temporary | Deleted after merge |
| `docs/*` | Documentation | Temporary | Deleted after merge |
| `fix/*` | Bug fixes | Temporary | Deleted after merge |
| `release/*` | Release preparation | Temporary | Deleted after merge |

### Branch Naming Convention

```
feature/analysis-eda
feature/ml-customer-segmentation
feature/powerbi-dashboard
docs/update-readme
docs/phase-01-report
fix/visualization-legend
fix/data-cleaning
```

### Workflow

1. **Create Feature Branch**: `git checkout -b feature/analysis-eda`
2. **Make Changes**: Commit regularly with meaningful messages
3. **Push to Remote**: `git push origin feature/analysis-eda`
4. **Create Pull Request**: Against `develop` branch
5. **Code Review**: At least one reviewer required
6. **Merge**: After approval, merge to `develop`
7. **Delete Branch**: Remove feature branch after merge

---

## Versioning

### Semantic Versioning

```
MAJOR.MINOR.PATCH
```

- **MAJOR**: Breaking changes or major milestone
- **MINOR**: New features or phases completed
- **PATCH**: Bug fixes, documentation updates

### Version Examples

| Version | Description |
|---------|-------------|
| 1.0.0 | Phase 00 complete, project foundation |
| 1.1.0 | Phase 01-03 complete, data preparation |
| 1.2.0 | Phase 04-06 complete, analysis complete |
| 1.3.0 | Phase 07-08 complete, BI and insights |
| 2.0.0 | All domains complete, enterprise integration |

### Release Tags

```bash
git tag -a v1.0.0 -m "Phase 00: Project Planning Complete"
git tag -a v1.1.0 -m "Phase 01-03: Data Understanding Complete"
git tag -a v2.0.0 -m "Enterprise Integration Complete"
```

---

## Commit Message Standards

### Format

```
type(scope): brief description

Detailed explanation (optional)

Footer (optional)
```

### Types

| Type | Description | Example |
|------|-------------|---------|
| `feat` | New feature | `feat(analysis): add customer segmentation` |
| `fix` | Bug fix | `fix(visualization): correct axis labels` |
| `docs` | Documentation | `docs(charter): update executive summary` |
| `style` | Code style | `style(python): format with black` |
| `refactor` | Code refactoring | `refactor(utils): extract helper functions` |
| `test` | Tests | `test(analysis): add unit tests` |
| `chore` | Maintenance | `chore(deps): update requirements.txt` |

### Examples

```
feat(analysis): add univariate analysis notebook

- Added histogram plots for numerical variables
- Added bar charts for categorical variables
- Included summary statistics tables

Closes #12
```

```
fix(data): handle missing values in products table

- Impute missing product dimensions with median
- Document imputation strategy

Fixes #25
```

---

## Pull Request Standards

### PR Title Format

```
type(scope): brief description
```

### PR Description Template

```markdown
## Description
[What does this PR do?]

## Changes
- [ ] Change 1
- [ ] Change 2

## Testing
[How was this tested?]

## Screenshots (if applicable)
[Add screenshots of visualizations]

## Related Issues
Closes #123
```

### Review Requirements

| PR Type | Reviewers Required |
|---------|-------------------|
| Feature | 1 peer review |
| Documentation | 1 peer review |
| Fix | 1 peer review |
| Major changes | 2 peer reviews |

---

## Collaboration Workflow

### Daily Workflow

1. **Pull latest**: `git pull origin develop`
2. **Create feature branch**: `git checkout -b feature/my-feature`
3. **Work and commit**: Regular commits with messages
4. **Push**: `git push origin feature/my-feature`
5. **Create PR**: Against `develop`
6. **Review and merge**: After approval

### Conflict Resolution

1. **Pull latest from develop**: `git pull origin develop`
2. **Resolve conflicts**: In VS Code or editor
3. **Test**: Ensure code still works
4. **Commit resolution**: `git commit -m "fix: resolve merge conflicts"`
5. **Push**: `git push origin feature/my-feature`

---

## Release Process

### Pre-Release Checklist

- [ ] All features merged to `develop`
- [ ] All tests passing
- [ ] Documentation updated
- [ ] Code reviewed
- [ ] Version bumped

### Release Steps

1. **Create release branch**: `git checkout -b release/v1.1.0`
2. **Final testing**: Verify all functionality
3. **Update version**: Bump version in files
4. **Create PR to main**: `release/v1.1.0` → `main`
5. **Merge to main**: After approval
6. **Tag release**: `git tag -a v1.1.0 -m "Release v1.1.0"`
7. **Merge to develop**: Sync develop with main
8. **Delete release branch**: Clean up

---

## GitHub Repository Settings

### Recommended Settings

| Setting | Value |
|---------|-------|
| **Default branch** | `main` |
| **Branch protection** | Required PR, 1 reviewer |
| **Issues** | Enabled |
| **Projects** | Enabled for tracking |
| **Wiki** | Disabled (use docs/) |
| **Discussions** | Optional |

### Repository Description

```
MarketPulse | CRISP-DM | Python | Power BI | 4 Business Domains
```

### Topics

```
e-commerce analytics data-science machine-learning power-bi crisp-dm python jupyter-notebook portfolio graduation-project
```

---

*Document Version: 1.0*  
*Last Updated: July 2026*  
*Owner: Member 5 (Integration Lead)*

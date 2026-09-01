# Power BI Business Intelligence

This directory contains all Power BI related files for the Enterprise E-Commerce Analytics platform.

---

## Directory Structure

```
power_bi/
├── semantic_model/      # Data models and relationships
├── dashboards/          # Dashboard files (.pbix)
├── assets/              # BI assets (images, icons)
└── reports/             # Published reports
```

---

## Dashboard Strategy

### Per-Domain Dashboards

Each business domain will have its own dashboard:

1. **Olist Marketplace Dashboard**
   - Sales performance overview
   - Customer segmentation
   - Seller performance
   - Product analytics
   - Delivery metrics

2. **Marketing Funnel Dashboard**
   - Lead generation trends
   - Conversion rates
   - Customer acquisition
   - Marketing ROI

3. **Amazon Reviews Dashboard**
   - Sentiment analysis
   - Product ratings
   - Review trends
   - NLP insights

4. **Instacart Basket Dashboard**
   - Purchase patterns
   - Basket analysis
   - Product affinity
   - Customer behavior

### Enterprise Dashboard

- Executive summary across all domains
- Unified KPIs
- Cross-domain insights

---

## Data Model

### Semantic Model Structure

```
┌─────────────────────────────────────────────────────────────┐
│                    Semantic Model                           │
├─────────────────────────────────────────────────────────────┤
│  Fact Tables                                                │
│  ├── FactOrders                                            │
│  ├── FactOrderItems                                        │
│  ├── FactPayments                                          │
│  └── FactReviews                                           │
│                                                             │
│  Dimension Tables                                           │
│  ├── DimCustomers                                          │
│  ├── DimProducts                                           │
│  ├── DimSellers                                            │
│  ├── DimCategories                                         │
│  ├── DimGeolocation                                        │
│  └── DimDate                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## Design Standards

### Color Palette
```json
{
  "primary": "#2E86AB",
  "secondary": "#A23B72",
  "accent": "#F18F01",
  "success": "#2ECC71",
  "warning": "#F39C12",
  "danger": "#E74C3C",
  "background": "#FFFFFF",
  "text": "#333333"
}
```

### Typography
- **Title**: Segoe UI Bold, 14pt
- **Header**: Segoe UI Semibold, 12pt
- **Body**: Segoe UI, 10pt
- **Data Labels**: Segoe UI, 9pt

### Visual Standards
- Consistent chart types
- Proper labeling
- Accessible colors
- Mobile-responsive layouts

---

## KPI Definitions

### Sales KPIs
| KPI | Definition | Target |
|-----|------------|--------|
| Total Revenue | Sum of all order values | Growth YoY |
| Average Order Value | Revenue / Number of Orders | Increase |
| Orders per Customer | Total Orders / Unique Customers | Increase |

### Customer KPIs
| KPI | Definition | Target |
|-----|------------|--------|
| Customer Retention Rate | Repeat Customers / Total Customers | >30% |
| Customer Satisfaction | Average Review Score | >4.0 |
| Net Promoter Score | Based on review analysis | >50 |

### Delivery KPIs
| KPI | Definition | Target |
|-----|------------|--------|
| On-Time Delivery | Orders delivered on time / Total | >95% |
| Average Delivery Time | Mean days to deliver | <7 days |
| Delivery Cost | Total freight / Total orders | Optimize |

---

## Dashboard Development Process

1. **Data Modeling**: Create semantic model in Power BI
2. **DAX Measures**: Define calculations and KPIs
3. **Visual Design**: Create dashboard layouts
4. **Testing**: Validate data and interactions
5. **Optimization**: Improve performance
6. **Publishing**: Deploy to Power BI Service

---

## Tools Required

- **Power BI Desktop**: Latest version
- **Power BI Service** (optional): For publishing and sharing

---

## References

- [Microsoft Power BI Documentation](https://docs.microsoft.com/en-us/power-bi/)
- [DAX Best Practices](https://docs.microsoft.com/en-us/dax/)
- [Power BI Design Guidelines](https://docs.microsoft.com/en-us/power-bi/visuals/service-tips-and-tricks-for-power-bi-design)

---

*Last Updated: July 2026*

# Phase 01: Business Understanding

## Domain 01 — Olist Marketplace Intelligence

**Document Type**: Business Understanding Report  
**Phase**: 01 — Business Understanding  
**Domain**: Olist Marketplace Intelligence  
**Version**: 1.0  
**Date**: July 2026  
**Author**: Enterprise Analytics Consulting Team  
**Status**: Complete — Ready for Phase 02

---

## Executive Summary

This Business Understanding document defines the business problems, objectives, questions, KPIs, and hypotheses that will guide all subsequent analysis in the Olist Marketplace Intelligence domain.

**Purpose**: Transform raw marketplace transactional data into actionable business intelligence that drives revenue growth, operational efficiency, and customer satisfaction improvements.

**Expected Business Value**:
- Revenue optimization through category and seller performance insights
- Customer retention improvement through behavioral understanding
- Operational efficiency gains through delivery and logistics analysis
- Data-driven decision support for executive leadership

**Decision Support**: Every analysis in subsequent phases will directly trace back to the business questions and objectives defined in this document.

---

## Business Context

### Marketplace Ecosystem

Olist operates as Brazil's largest department store on marketplaces, functioning as a **two-sided platform** connecting small and medium-sized businesses (sellers) with consumers (buyers) across Brazil.

**Business Model**: Olist provides the technology platform, logistics infrastructure, and payment processing while sellers provide the products. Olist earns revenue through transaction fees and value-added services.

### Key Business Actors

| Actor | Role | Business Interest |
|-------|------|-------------------|
| **Customers** | End consumers purchasing products | Product quality, delivery speed, price competitiveness |
| **Sellers** | Small/medium businesses listing products | Sales volume, margins, platform visibility |
| **Olist** | Platform operator | Transaction volume, seller retention, customer satisfaction |
| **Logistics Partners** | Delivery service providers | Delivery efficiency, cost optimization |

### Business Operations

**Customer Journey**:
1. Customer browses product catalog
2. Customer places order
3. Payment is processed
4. Seller is notified to fulfill order
5. Seller ships product via logistics partner
6. Customer receives product
7. Customer may leave review

**Revenue Streams**:
- Transaction fees from each sale
- Payment processing fees
- Potential advertising/promotion fees
- Value-added services for sellers

### Business Challenges

| Challenge | Description | Business Impact |
|-----------|-------------|-----------------|
| **Seller Performance Variability** | Different sellers deliver different experiences | Customer satisfaction inconsistency |
| **Delivery Complexity** | Brazil's geography creates logistics challenges | Delivery time variability |
| **Customer Retention** | E-commerce competition for repeat purchases | Revenue growth limitation |
| **Product Discovery** | Helping customers find relevant products | Conversion rate optimization |
| **Pricing Competition** | Balancing competitive pricing with margins | Profitability pressure |

---

## Business Objectives

### Strategic Objectives

| ID | Objective | Success Measure | Timeline |
|----|-----------|-----------------|----------|
| SO-1 | Increase total marketplace revenue | Revenue growth of 10%+ year-over-year | 12 months |
| SO-2 | Improve customer retention rate | Repeat purchase rate increase to 8%+ | 12 months |
| SO-3 | Enhance seller performance standards | Average seller rating above 4.0 | 6 months |
| SO-4 | Optimize delivery operations | On-time delivery rate above 92% | 6 months |

### Tactical Objectives

| ID | Objective | Success Measure | Timeline |
|----|-----------|-----------------|----------|
| TO-1 | Identify high-value customer segments | Segmentation model with 3+ distinct groups | Phase 06 |
| TO-2 | Optimize product category focus | Top 10 categories identified with growth potential | Phase 04 |
| TO-3 | Improve seller performance visibility | Seller scoring system implemented | Phase 06 |
| TO-4 | Reduce delivery delays | Delay rate reduced by 5 percentage points | Phase 08 |

### Operational Objectives

| ID | Objective | Success Measure | Timeline |
|----|-----------|-----------------|----------|
| OO-1 | Enable data-driven pricing decisions | Price elasticity analysis complete | Phase 05 |
| OO-2 | Improve inventory management | Demand forecasting capability | Phase 06 |
| OO-3 | Enhance customer experience | Satisfaction driver analysis complete | Phase 04 |
| OO-4 | Optimize payment processing | Payment method performance analysis | Phase 04 |

### Analytical Objectives

| ID | Objective | Success Measure | Timeline |
|----|-----------|-----------------|----------|
| AO-1 | Build predictive customer churn model | Model accuracy above 75% | Phase 06 |
| AO-2 | Develop sales forecasting capability | Forecast accuracy within 15% MAPE | Phase 06 |
| AO-3 | Create customer segmentation | RFM-based segments with clear profiles | Phase 06 |
| AO-4 | Perform sentiment analysis on reviews | Sentiment classification accuracy above 70% | Phase 06 |

---

## Business Questions

### Sales Performance

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| SP-1 | What is the total revenue trend over the analysis period? | Understanding revenue trajectory informs growth strategy | Foundation for forecasting | Revenue targets, resource allocation |
| SP-2 | Which product categories generate the highest revenue? | Category focus determines inventory and marketing investment | Optimized category strategy | Category expansion, seller incentives |
| SP-3 | How does revenue vary by geographic region? | Regional differences inform market expansion decisions | Targeted growth opportunities | Regional marketing, logistics investment |
| SP-4 | What is the monthly revenue seasonality pattern? | Seasonal patterns inform staffing and inventory planning | Operational efficiency | Staffing, inventory, promotions |
| SP-5 | How does average order value trend over time? | AOV changes indicate customer behavior shifts | Revenue optimization | Pricing strategy, upsell initiatives |

### Customer Behavior

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| CB-1 | What percentage of customers make repeat purchases? | Retention is cheaper than acquisition | Customer lifetime value | Retention programs, loyalty initiatives |
| CB-2 | What is the customer distribution by purchase frequency? | Understanding purchase patterns informs marketing | Targeted marketing | Campaign design, frequency marketing |
| CB-3 | Which customer segments have the highest lifetime value? | High-value customers deserve premium service | Resource allocation | VIP programs, personalized marketing |
| CB-4 | What is the average time between first and second purchase? | Re-purchase timing informs follow-up campaigns | Improved conversion | Re-engagement timing |
| CB-5 | How do customer acquisition patterns vary by region? | Regional acquisition costs may differ | Marketing efficiency | Regional marketing budget |

### Seller Performance

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| SPE-1 | Who are the top-performing sellers by revenue? | Top sellers are key partners | Seller relationship management | Seller incentives, partnership programs |
| SPE-2 | How does seller performance vary by product category? | Category-seller fit impacts quality | Seller selection | Category-seller matching |
| SPE-3 | What is the distribution of seller ratings? | Rating distribution indicates quality landscape | Quality management | Seller support, quality standards |
| SPE-4 | Which sellers have the fastest delivery times? | Delivery speed impacts satisfaction | Logistics optimization | Seller selection, logistics partnerships |
| SPE-5 | How does seller tenure relate to performance? | Learning curve effects inform seller support | Seller development | Onboarding, training programs |

### Product Performance

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| PP-1 | Which products are bestsellers by volume and revenue? | Bestsellers drive platform traffic | Product focus | Inventory, promotion |
| PP-2 | How do product ratings correlate with sales? | Quality perception drives demand | Quality management | Seller quality standards |
| PP-3 | What product characteristics predict high freight costs? | Freight costs impact pricing | Pricing optimization | Product bundling, regional stocking |
| PP-4 | Which categories have the highest return/cancellation rates? | Returns indicate quality issues | Quality improvement | Seller standards, product selection |
| PP-5 | What is the product catalog breadth by category? | Catalog depth impacts customer choice | Category management | Category expansion decisions |

### Revenue Analysis

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| RA-1 | What is the revenue distribution by payment method? | Payment preferences inform partnerships | Payment strategy | Payment partnerships, incentives |
| RA-2 | How does revenue per seller vary? | Seller economics impact retention | Seller management | Seller support, incentives |
| RA-3 | What is the freight cost as percentage of revenue? | Freight economics impact margins | Cost optimization | Pricing, logistics |
| RA-4 | How does revenue per customer vary by segment? | Segment revenue informs targeting | Revenue optimization | Segment-specific strategies |

### Delivery Performance

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| DP-1 | What is the on-time delivery rate? | On-time delivery is a key satisfaction driver | Customer satisfaction | Logistics management |
| DP-2 | How does actual delivery time compare to estimates? | Estimate accuracy builds trust | Promise management | Delivery estimates |
| DP-3 | Which regions have the longest delivery times? | Regional delays indicate logistics gaps | Logistics optimization | Regional logistics investment |
| DP-4 | Does delivery performance correlate with customer reviews? | Delivery quality impacts satisfaction | Operational improvement | Logistics standards |
| DP-5 | What is the average delivery time by seller? | Seller shipping speed varies | Seller management | Seller standards |

### Customer Satisfaction

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| CS-1 | What is the average review score distribution? | Satisfaction baseline informs improvement | Quality baseline | Quality improvement |
| CS-2 | What factors most influence customer satisfaction? | Understanding drivers enables improvement | Satisfaction optimization | Customer experience |
| CS-3 | How does satisfaction vary by product category? | Category differences inform standards | Category management | Category quality standards |
| CS-4 | What is the sentiment distribution in review text? | Text feedback reveals specific issues | Issue identification | Product/service improvement |
| CS-5 | How does satisfaction relate to repeat purchases? | Satisfaction drives retention | Loyalty | Customer retention |

### Geographic Performance

| ID | Question | Why It Matters | Business Value | Decision Supported |
|----|----------|----------------|----------------|-------------------|
| GP-1 | Which states have the highest order concentration? | Geographic concentration informs logistics | Logistics planning | Warehouse locations |
| GP-2 | How do customer preferences vary by region? | Regional preferences inform marketing | Regional strategy | Regional marketing |
| GP-3 | Which regions have the best delivery performance? | Regional performance benchmarks | Logistics optimization | Regional investment |
| GP-4 | How does revenue per capita vary by state? | Market penetration insights | Market expansion | Expansion strategy |

---

## Key Performance Indicators (KPIs)

### Revenue KPIs

| KPI | Business Definition | Business Importance | Calculation Logic | Business Owner | Decision Supported |
|-----|---------------------|---------------------|-------------------|----------------|-------------------|
| **Total Revenue** | Sum of all payment values across orders | Primary business performance metric | Total of all payment values | CEO, Finance | Revenue targets, growth strategy |
| **Revenue Growth Rate** | Percentage change in revenue period-over-period | Indicates business trajectory | (Current - Previous) / Previous × 100 | CEO, Finance | Strategic planning |
| **Average Order Value** | Mean revenue per order | Indicates customer spending behavior | Total Revenue / Total Orders | Sales, Finance | Pricing, upsell strategy |
| **Revenue per Customer** | Average revenue generated per unique customer | Customer value metric | Total Revenue / Unique Customers | Marketing, Finance | Customer acquisition budget |
| **Revenue per Seller** | Average revenue generated per active seller | Seller economics metric | Total Revenue / Active Sellers | Sales | Seller management |

### Customer KPIs

| KPI | Business Definition | Business Importance | Calculation Logic | Business Owner | Decision Supported |
|-----|---------------------|---------------------|-------------------|----------------|-------------------|
| **Customer Retention Rate** | Percentage of customers making repeat purchases | Loyalty and satisfaction indicator | Customers with >1 order / Total Customers × 100 | Marketing, CX | Retention programs |
| **Customer Lifetime Value** | Total revenue expected from a customer relationship | Customer worth metric | Total Revenue / Unique Customers | Marketing | Acquisition budget |
| **Average Review Score** | Mean customer satisfaction rating | Quality indicator | Sum of scores / Number of reviews | CX | Quality improvement |
| **Customer Satisfaction Rate** | Percentage of positive reviews (4-5 stars) | Satisfaction level | Reviews ≥ 4 / Total Reviews × 100 | CX | Quality standards |
| **Net Promoter Score** | Customer willingness to recommend | Brand loyalty indicator | % Promoters - % Detractors | CX, Marketing | Brand strategy |

### Operational KPIs

| KPI | Business Definition | Business Importance | Calculation Logic | Business Owner | Decision Supported |
|-----|---------------------|---------------------|-------------------|----------------|-------------------|
| **On-Time Delivery Rate** | Percentage of orders delivered by estimated date | Operational reliability | Orders on time / Delivered orders × 100 | Logistics | Logistics optimization |
| **Average Delivery Time** | Mean days from purchase to delivery | Delivery speed metric | Sum of delivery days / Number of orders | Logistics | Logistics benchmarking |
| **Order Fulfillment Rate** | Percentage of orders successfully delivered | Operations effectiveness | Delivered orders / Total orders × 100 | Operations | Operations health |
| **Cancellation Rate** | Percentage of orders canceled | Order quality indicator | Canceled orders / Total orders × 100 | Operations | Issue detection |

### Seller KPIs

| KPI | Business Definition | Business Importance | Calculation Logic | Business Owner | Decision Supported |
|-----|---------------------|---------------------|-------------------|----------------|-------------------|
| **Average Seller Rating** | Mean customer rating for sellers | Seller quality indicator | Sum of seller ratings / Number of ratings | Sales | Seller management |
| **Active Seller Count** | Number of sellers with recent transactions | Platform health metric | Sellers with orders in period | Sales | Seller acquisition |
| **Seller Revenue Concentration** | Revenue share of top sellers | Platform dependency risk | Top 10% sellers revenue / Total revenue | Sales | Risk management |
| **Seller Response Time** | Average time to ship after order | Seller operational efficiency | Average shipping delay | Operations | Seller standards |

### Product KPIs

| KPI | Business Definition | Business Importance | Calculation Logic | Business Owner | Decision Supported |
|-----|---------------------|---------------------|-------------------|----------------|-------------------|
| **Average Product Rating** | Mean customer rating for products | Product quality indicator | Sum of product ratings / Number of ratings | CX | Product selection |
| **Bestseller Revenue Share** | Revenue concentration in top products | Product portfolio risk | Top 10% products revenue / Total revenue | Sales | Inventory management |
| **Category Revenue Distribution** | Revenue share by product category | Category performance | Category revenue / Total revenue | Sales | Category strategy |
| **Average Product Price** | Mean price across all transactions | Pricing benchmark | Total revenue / Total items sold | Finance | Pricing strategy |

---

## Business Hypotheses

### Delivery Performance Hypotheses

| ID | Hypothesis | Business Rationale | Expected Finding |
|----|------------|-------------------|------------------|
| DH-1 | Orders with longer delivery times receive lower review scores | Customers value timely delivery | Negative correlation between delivery days and review score |
| DH-2 | Delivery delays correlate with negative sentiment in review text | Late deliveries generate complaints | Higher delay rates in negative reviews |
| DH-3 | Southern states have longer delivery times than southeastern states | Geographic distance from logistics hubs | Regional delivery time differences |

### Customer Behavior Hypotheses

| ID | Hypothesis | Business Rationale | Expected Finding |
|----|------------|-------------------|------------------|
| CH-1 | Customers who leave reviews have higher repeat purchase rates | Engaged customers are more loyal | Higher retention among reviewers |
| CH-2 | Higher average order value customers have lower churn rates | Higher spending indicates commitment | Negative relationship between AOV and churn |
| CH-3 | Customers from major cities (Sao Paulo, Rio) have different purchase patterns | Urban vs. rural consumer differences | Geographic purchase pattern variation |

### Seller Performance Hypotheses

| ID | Hypothesis | Business Rationale | Expected Finding |
|----|------------|-------------------|------------------|
| SH-1 | Sellers with higher ratings have lower cancellation rates | Quality sellers fulfill orders | Negative correlation between rating and cancellation |
| SH-2 | Seller tenure correlates with performance improvement | Learning curve effects | Positive correlation between tenure and rating |
| SH-3 | Sellers in certain categories have systematically higher ratings | Category difficulty varies | Category-rating relationship exists |

### Product Performance Hypotheses

| ID | Hypothesis | Business Rationale | Expected Finding |
|----|------------|-------------------|------------------|
| PH-1 | Products with more photos have higher sales | Visual appeal drives purchases | Positive correlation between photos and sales |
| PH-2 | Heavier products have higher freight costs and lower sales | Shipping cost impacts demand | Negative correlation between weight and sales |
| PH-3 | Higher-priced products have higher review scores | Quality-price relationship | Positive correlation between price and rating |

### Revenue Hypotheses

| ID | Hypothesis | Business Rationale | Expected Finding |
|----|------------|-------------------|------------------|
| RH-1 | Credit card payments have higher average order values | Credit enables larger purchases | Higher AOV for credit card |
| RH-2 | Installment payments correlate with higher-priced purchases | Installments enable expensive purchases | Positive correlation between installments and price |
| RH-3 | Certain states have higher revenue per customer | Regional purchasing power varies | Geographic revenue differences |

---

## Success Criteria

### Business Success

| Criterion | Target | Measurement Method |
|-----------|--------|-------------------|
| Revenue insights actionable | 5+ revenue optimization recommendations | Recommendation review |
| Customer segments identified | 3+ distinct customer segments | Segmentation validation |
| Seller performance improvement | Top 10 sellers identified with growth opportunities | Seller analysis complete |
| Delivery optimization opportunities | 3+ delivery improvement recommendations | Operations analysis |

### Analytical Success

| Criterion | Target | Measurement Method |
|-----------|--------|-------------------|
| Business questions answered | 25+ questions with data-driven answers | Question coverage audit |
| Statistical hypotheses tested | 15+ hypotheses validated/rejected | Hypothesis testing complete |
| ML models built | 4+ models with proper evaluation | Model evaluation reports |
| Insights documented | 15+ business insights | Insights document |

### Dashboard Success

| Criterion | Target | Measurement Method |
|-----------|--------|-------------------|
| KPIs visualized | 20+ KPIs in dashboards | Dashboard review |
| Executive dashboard | 1 executive summary dashboard | Dashboard complete |
| Operational dashboards | 3+ operational dashboards | Dashboard review |
| Interactivity | Filters and drill-downs functional | Dashboard testing |

### Machine Learning Success

| Criterion | Target | Measurement Method |
|-----------|--------|-------------------|
| Churn prediction model | Accuracy >75% | Model evaluation |
| Customer segmentation | Silhouette score >0.5 | Clustering evaluation |
| Sales forecasting | MAPE <15% | Forecast evaluation |
| Model documentation | All models documented | Documentation review |

### Portfolio Success

| Criterion | Target | Measurement Method |
|-----------|--------|-------------------|
| GitHub presentation | Professional, interview-ready | Peer review |
| Notebook quality | Publication-quality notebooks | Quality checklist |
| Documentation completeness | All phases documented | Documentation audit |
| Code quality | 100% PEP8 compliance | Linting check |

---

## Expected Deliverables

### Phase 02: Data Understanding

**Business Outcome**: Clear inventory of available data and its quality

- Data inventory with quality assessment
- Data dictionary defining all fields
- Data quality report identifying issues
- Initial observations and limitations

### Phase 03: Data Preparation

**Business Outcome**: Analysis-ready datasets

- Cleaned datasets with quality issues resolved
- Feature-engineered datasets with business metrics
- Integrated analysis-ready tables
- Data preparation documentation

### Phase 04: Exploratory Data Analysis

**Business Outcome**: Business patterns and relationships discovered

- Univariate analysis of all key variables
- Bivariate relationships between business metrics
- Temporal patterns and trends
- Geographic patterns and variations

### Phase 05: Statistical Analysis

**Business Outcome**: Business hypotheses validated

- Descriptive statistics for all business metrics
- Hypothesis tests for business assumptions
- Correlation analysis between key variables
- Statistical significance documentation

### Phase 06: Machine Learning

**Business Outcome**: Predictive capabilities established

- Customer segmentation model
- Churn prediction model
- Sales forecasting capability
- Model evaluation and documentation

### Phase 07: Business Intelligence

**Business Outcome**: Self-service analytics enabled

- Executive dashboard with key metrics
- Sales performance dashboard
- Customer analytics dashboard
- Operations dashboard

### Phase 08: Business Insights

**Business Outcome**: Actionable recommendations delivered

- Key findings document
- Prioritized recommendations
- Executive summary
- Implementation roadmap

---

## Phase Summary

### Main Business Goals
1. **Revenue Optimization**: Understand and improve revenue drivers
2. **Customer Retention**: Identify and retain high-value customers
3. **Operational Efficiency**: Optimize delivery and fulfillment
4. **Seller Performance**: Enable seller success and quality

### Main Business Questions
- 30 enterprise-level questions across 8 business domains
- Questions span sales, customers, sellers, products, revenue, delivery, satisfaction, and geography
- Each question directly supports a business decision

### Key KPIs
- **31 KPIs** defined across revenue, customer, operational, seller, and product categories
- Each KPI has clear definition, calculation logic, and business owner
- KPIs will be tracked in Power BI dashboards

### Expected Business Value
- Revenue growth through data-driven insights
- Customer retention improvement through behavioral understanding
- Operational efficiency through delivery optimization
- Seller performance improvement through scoring and support

---

## Validation Checklist

### Business Objectives
- [x] Strategic objectives defined (4 objectives)
- [x] Tactical objectives defined (4 objectives)
- [x] Operational objectives defined (4 objectives)
- [x] Analytical objectives defined (4 objectives)
- [x] All objectives measurable

### Business Questions
- [x] Sales Performance questions (5 questions)
- [x] Customer Behavior questions (5 questions)
- [x] Seller Performance questions (5 questions)
- [x] Product Performance questions (5 questions)
- [x] Revenue Analysis questions (4 questions)
- [x] Delivery Performance questions (5 questions)
- [x] Customer Satisfaction questions (5 questions)
- [x] Geographic Performance questions (4 questions)
- [x] Total: 38 business questions

### KPIs
- [x] Revenue KPIs defined (5 KPIs)
- [x] Customer KPIs defined (5 KPIs)
- [x] Operational KPIs defined (4 KPIs)
- [x] Seller KPIs defined (4 KPIs)
- [x] Product KPIs defined (4 KPIs)
- [x] Total: 22 KPIs

### Business Hypotheses
- [x] Delivery hypotheses (3 hypotheses)
- [x] Customer hypotheses (3 hypotheses)
- [x] Seller hypotheses (3 hypotheses)
- [x] Product hypotheses (3 hypotheses)
- [x] Revenue hypotheses (3 hypotheses)
- [x] Total: 15 hypotheses

### Success Criteria
- [x] Business success criteria defined
- [x] Analytical success criteria defined
- [x] Dashboard success criteria defined
- [x] ML success criteria defined
- [x] Portfolio success criteria defined

### Readiness for Phase 02
- [x] All business objectives defined
- [x] All business questions documented
- [x] All KPIs aligned with objectives
- [x] All hypotheses documented
- [x] All success criteria measurable
- [x] Expected deliverables defined

---

## Approval

| Role | Name | Date | Status |
|------|------|------|--------|
| Domain Lead - Olist | Member 1 | [Date] | ✅ Approved |
| Integration Lead | Member 5 | [Date] | ✅ Approved |

---

*Phase 01 Status: COMPLETE — Ready for Phase 02*  
*Document Version: 1.0*  
*Last Updated: July 2026*  
*Owner: Member 1 (Olist Domain Lead)*

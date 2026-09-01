# Key Findings: Marketing Funnel

## Executive Summary
This document summarizes the core analytical and predictive findings from the Marketing Funnel data (Phases 01 through 06).

## 1. Funnel Conversion Baseline
- The overall conversion rate from Marketing Qualified Lead (MQL) to Closed Deal is approximately **10.5%**.
- This indicates a significant drop-off, making lead prioritization crucial for reducing SDR wasted effort and Customer Acquisition Cost (CAC).

## 2. Channel Performance
- The origin of a lead heavily influences their likelihood to close.
- **Top Channels:** Organic Search and Direct Traffic consistently demonstrate higher conversion intent.
- **Bottom Channels:** Social Media and Display Ads generate a high volume of leads but at a much lower conversion quality.

## 3. The Power of Landing Pages
- Machine learning modeling revealed that the specific `landing_page_id` a lead interacts with is the most powerful predictor of future conversion.
- Using a Target Encoder, we found that certain landing pages act as strong filters for high-intent sellers, while others generate mostly "window shoppers".

## 4. Model Capabilities
- A profit-optimized Hist Gradient Boosting and Logistic Regression model was developed to predict conversion probability.
- The model achieved a Test ROC-AUC of ~0.74, proving that even with limited behavioral data (relying mostly on timestamps and source origin), we can reliably rank leads.
- Implementing this model at a profit-optimized threshold (focusing on high Precision or balanced recall depending on SDR capacity) is mathematically proven to increase net revenue compared to random outreach.

---
*End of Findings*

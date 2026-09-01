# 5. UI Wireframe (Executive Style)

Low-fidelity wireframes. Style rules: clear headings, business language, enterprise palette
(`#2E86AB` primary, `#E74C3C` high-risk, `#2ECC71` low-risk), no decorative chrome.

## 5.1 Home (`app.py`)
```
┌───────────────────────────────────────────────────────────┐
│ Olist Churn Predictor            [Home] [Predict] [Model] […] │  <- top nav (primary blue)
├───────────────────────────────────────────────────────────┤
│ Customer Churn Risk — Retention Decision Support           │  <- H1
│                                                             │
│  "Score a customer and get a plain-language retention       │
│   recommendation in seconds."                              │
│                                                             │
│  Headline KPIs (cards):                                     │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                    │
│  │ Churn rate│ │ Model AUC │ │ Status   │                    │
│  │  27.2%   │ │  0.70    │ │ Approved │                    │
│  └──────────┘ └──────────┘ └──────────┘                    │
│                                                             │
│  ⚠ Demo only — decision support, not auto-outreach.        │
│  [ Start predicting → ]                                     │
└───────────────────────────────────────────────────────────┘
```

## 5.2 Prediction (`pages/01_prediction.py`)
```
┌───────────────────────────────────────────────────────────┐
│ Prediction                                                 │
│ Input:  (•) Customer ID   ( ) Manual features               │
│ Customer ID: [ dropdown: CUST-10293 ▾ ]  [ Score ]          │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐  │
│  │ Churn probability: 0.61   (gauge, amber→red)         │  │
│  │ Risk tier: HIGH  (red badge)                         │  │
│  └─────────────────────────────────────────────────────┘  │
│  Top drivers (SHAP):                                       │
│   • late_delivery_rate  ↑ risk                             │
│   • avg_review (low)     ↑ risk                             │
│   • n_orders (few)       ↑ risk                             │
│  Recommended action (CRM, P1):                             │
│   "Personalized win-back offer + CS call."                 │
└───────────────────────────────────────────────────────────┘
```

## 5.3 Portfolio (`pages/02_portfolio.py`)
```
┌───────────────────────────────────────────────────────────┐
│ Portfolio — Ranked At-Risk Customers                       │
│ [ Load sample ]   [ Download CSV ]                         │
│ ┌──────────┬────────┬────────┬────────────────────────┐   │
│ │ Customer │ Prob   │ Tier   │ Top driver             │   │
│ │ CUST-10293│ 0.61  │ HIGH   │ late_delivery_rate     │   │
│ │ CUST-55821│ 0.52  │ HIGH   │ avg_review (low)       │   │
│ │ ...      │ ...   │ ...    │ ...                    │   │
│ └──────────┴────────┴────────┴────────────────────────┘   │
└───────────────────────────────────────────────────────────┘
```

## 5.4 Model Information (`pages/04_model_information.py`)
```
┌───────────────────────────────────────────────────────────┐
│ Model Information (Registry)                                │
│ Name: Olist Customer Churn Predictor   Version: 1.1-sprint2│
│ Algorithm: Gradient Boosting        Features: 12           │
│ Training date: 2026-07-13            Status: Candidate      │
│ Test ROC-AUC: 0.70   PR-AUC: 0.48   Threshold: 0.45        │
│ Artifact: artifacts/churn_pipeline.joblib                    │
└───────────────────────────────────────────────────────────┘
```

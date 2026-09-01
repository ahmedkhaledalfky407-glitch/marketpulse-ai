# 3. User Workflow

End-to-end journey from customer input to business recommendation.

```
Customer Input
      │  (customer_id from sample  OR  manual 12 features)
      ▼
Feature Validation
      │  (all 12 features present, numeric, in-range)
      ▼
Prediction
      │  (churn_pipeline.joblib → probability)
      ▼
Business Interpretation
      │  (compare to THRESHOLD=0.45 → risk tier; SHAP drivers)
      ▼
Recommendation
         (action by stakeholder + priority)
```

## 3.1 Step detail
| Step | Actor | Action | Output |
|---|---|---|---|
| 1. Input | Business User | Picks customer_id or enters features | Validated feature vector |
| 2. Validate | App (`utils/feature_builder`) | Type/range checks | Pass / inline error |
| 3. Predict | Model (`artifacts/churn_pipeline.joblib`) | Inference | Churn probability |
| 4. Interpret | App (`utils/explain` + config) | Risk tier + top drivers | Tier badge + drivers |
| 5. Recommend | App (rules in `utils/config`) | Map tier→action | Stakeholder recommendation |

## 3.2 Persona journeys
**CRM Analyst** — opens Prediction, picks a customer, sees "High risk", reads drivers
(`late_delivery_rate` high, `avg_review` low), follows the recommendation to trigger a win-back call.

**Marketing Analyst** — opens Portfolio, downloads the ranked at-risk CSV, loads it into the
win-back campaign tool, targeting the top decile first.

**Business Manager** — opens Home for the program's headline KPIs, then Model Information to confirm
the model is governed (version, metrics) before approving continued spend.

## 3.3 Risk-tier → recommendation mapping (drives §5 wireframes)
| Tier | Probability | Recommended action | Owner | Priority |
|---|---|---|---|---|
| High | ≥ 0.45 | Personalized win-back offer + CS call | CRM | P1 |
| Medium | 0.30–0.45 | Automated re-engagement email | Marketing | P2 |
| Low | < 0.30 | No action; monitor | — | P3 |

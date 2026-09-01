# Instacart Real Recommendation Plan

## Objective

Upgrade the current prepared-snapshot demo into a genuinely personalized recommendation service that uses each customer's complete purchase history, the validated hybrid model, ALS collaborative filtering, and Product2Vec similarity.

## Current state

- FastAPI service and browser UI are working locally.
- The service loads `hybrid_ranker.pkl` and returns customer-specific results.
- The available `prepared_orders.parquet` and `prepared_order_products_train.parquet` are used for a snapshot flow.
- `prepared_order_products_prior.parquet` and `prepared_order_products_all.parquet` have now been regenerated from the public prior-order export.
- ALS and embedding values are fallback values in serving; the full hybrid candidate pipeline is not yet active.

## Target architecture

```text
Order database / event stream
        ↓
Feature pipeline
        ├── Customer features
        ├── Product features
        └── Customer-product features
        ↓
Candidate generation
        ├── Customer history
        ├── ALS candidates
        ├── Product2Vec candidates
        └── Popularity fallback
        ↓
Hybrid HGB ranker
        ↓
Business filters and explanations
        ↓
Recommendation API → UI / shopping application
```

## Phase 1 — Restore the correct data foundation

### Tasks

1. Restore or regenerate:
   - `prepared_order_products_prior.parquet`
   - `prepared_order_products_all.parquet`
2. Validate row counts against the documented Phase 07 values:
   - Prior line items: approximately 32.4 million
   - Train line items: approximately 1.38 million
   - All line items: approximately 33.8 million
3. Validate referential integrity between orders, products, users, and line items.
4. Store dataset version, row counts, checksum, and build timestamp.

### Exit criteria

- Data files exist and load successfully.
- No duplicate order-product records.
- Prior data contains no future train-order information.
- A temporal leakage test passes.

## Phase 2 — Build the serving feature pipeline

### Customer features

- `u_n_orders`
- `u_n_items`
- `u_reorder_rate`
- `u_n_unique_prods`
- `u_avg_basket`

### Product features

- `p_n_orders`
- `p_n_users`
- `p_reorder_rate`
- `p_n_items`

### Customer-product features

- `up_n_purchases`
- `up_n_reorders`
- `up_reorder_rate`
- `up_days_since`
- `up_orders_since`
- `up_freq`
- `up_in_history`

### Model features

- `als_score`
- `als_rank`
- `max_embed_sim`

### Exit criteria

- Feature output exactly matches the 19-feature model contract.
- Features are calculated only from data available before the recommendation timestamp.
- Feature generation works for returning, new, and unknown customers.

## Phase 3 — Activate the complete hybrid candidate generator

### Candidate sources

1. Products from the customer's purchase history.
2. Top products from the ALS model.
3. Similar products from Product2Vec embeddings.
4. Top-100 popularity fallback.
5. Positive catalog and department filters.

### Candidate rules

- Reorder surface: prioritize products already in history.
- Discovery surface: prioritize unseen products.
- Cross-sell surface: use basket context and embedding similarity.
- Remove invalid, unavailable, duplicate, and already-recommended products.
- Apply a candidate limit and latency budget.

### Exit criteria

- `als_score` is loaded from the real ALS model.
- `max_embed_sim` is calculated from real embeddings.
- Candidate generation is deterministic for the same customer state.
- Recommendation latency is measured and bounded.

## Phase 4 — Add production persistence

### PostgreSQL tables

- `customers`
- `products`
- `orders`
- `order_items`
- `recommendation_requests`
- `recommendation_items`
- `recommendation_events`
- `model_versions`

### Redis cache

- Cache key: `recommendations:{model_version}:{customer_id}:{surface}:{basket_hash}`
- Short TTL for basket recommendations.
- Longer TTL for reorder recommendations.
- Invalidate cache when a new purchase is received.

## Phase 5 — Add real-time feedback

Log:

- Recommendation impression
- Product click
- Product detail view
- Add to cart
- Purchase
- Dismissal

Use these events for online KPIs and future retraining. Do not use post-recommendation events as features for the same recommendation request.

## Phase 6 — API and UI integration

### API endpoints

- `GET /customers/{id}/recommendations?surface=reorder`
- `GET /customers/{id}/recommendations?surface=discovery`
- `POST /basket/recommendations`
- `POST /events/recommendation`
- `GET /model/info`
- `GET /health`

### UI surfaces

- Reorder carousel
- Discovery carousel
- Basket cross-sell panel
- Recommendation explanation
- Customer segment indicator
- Data freshness and model-version indicator

## Phase 7 — Evaluation and acceptance

### Offline evaluation

Use a temporal split:

```text
Prior orders → features and candidates
Next order → ground-truth labels
```

Track:

- HitRate@5 and HitRate@10
- NDCG@10
- Precision@10
- Recall@10
- Unseen-product HitRate@10
- Catalog coverage@100
- Cold-start HitRate@10
- p50 and p95 latency

### Acceptance targets

- Overall HitRate@10: at least 0.97 offline.
- Unseen-product HitRate@10: materially above the popularity baseline.
- No temporal leakage.
- p95 API latency within the agreed SLA.
- Zero invalid product IDs in responses.
- Fallback response for every customer state.

## Phase 8 — Online A/B testing

Run separate experiments:

1. History-based reorder recommendations.
2. Personalized unseen-product discovery.
3. Basket-level cross-sell.

Track:

- Reorder rate
- Items per order
- Discovery rate
- Add-to-cart rate
- Cross-sell conversion
- Recommendation latency
- Empty/error rate

Do not combine all interventions in the first experiment because attribution would be unclear.

## Phase 9 — Production operations

- Docker image with pinned Python and scikit-learn versions.
- CI/CD pipeline with unit, integration, leakage, load, and regression tests.
- Model registry and artifact checksum validation.
- Structured logs, metrics, traces, and alerting.
- Canary release and rollback.
- Scheduled feature refresh and model retraining.
- Drift monitoring for customer, product, and recommendation distributions.
- PostgreSQL backups and disaster recovery.
- Authentication, authorization, rate limiting, and privacy controls.

## Definition of done

The recommendation system is genuinely production-ready when:

- It reads real customer history from a persistent order store.
- It computes all 19 features from pre-recommendation data.
- It uses real ALS and embedding candidate scores.
- It supports reorder, discovery, cross-sell, and cold-start flows.
- It passes temporal leakage and recommendation regression tests.
- It is monitored, versioned, cache-backed, and rollback-ready.
- Online A/B testing confirms improvement over the current baseline.

## Immediate next action

Complete the ALS and Product2Vec serving adapter in an isolated model runtime. The prior/all line-item foundation and customer-specific feature generation are now active; the remaining gap is loading the legacy ALS/embedding artifacts without changing the NumPy environment required by `hybrid_ranker.pkl`.

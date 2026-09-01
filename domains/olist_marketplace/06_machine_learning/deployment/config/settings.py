"""Central configuration for the Olist Churn Predictor deployment demo.

All application-wide constants (paths, palette, features, risk tiers, business
assumptions) live here so that pages and utilities share a single source of
truth. The profit-optimal threshold and model version are loaded dynamically
from the Phase 06 artifacts at runtime; the constants here act as safe
fallbacks only.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = BASE_DIR / "artifacts"
LOGS_DIR = BASE_DIR / "logs"
ASSETS_DIR = BASE_DIR / "assets"

APP_TITLE = "Olist Churn Predictor"
APP_SUBTITLE = "Customer Churn Risk Assessment — Deployment Demo"
APP_VERSION = "1.0 (Deployment Demo)"

# Enterprise palette (shared with the Phase 06 reporting layer).
COLORS = {
    "primary": "#2E86AB",
    "secondary": "#A23B72",
    "accent": "#F18F01",
    "success": "#2ECC71",
    "danger": "#E74C3C",
    "dark": "#1F3A5F",
    "grey": "#7F8C8D",
}

# Fallback threshold; the real value is read from metrics_report.json.
THRESHOLD = 0.45

# The 12 leakage-controlled features expected by the deployed pipeline.
FEATURES = [
    "n_orders",
    "total_spend",
    "avg_order_value",
    "total_freight",
    "avg_review",
    "n_reviews",
    "n_products",
    "n_sellers",
    "n_categories",
    "n_payments",
    "avg_payment_value",
    "late_delivery_rate",
]

# Business-friendly labels and grouping for the prediction form.
FEATURE_GROUPS = {
    "Purchase Behavior": ["n_orders", "n_products", "n_sellers", "n_categories", "n_payments"],
    "Monetary": ["total_spend", "avg_order_value", "total_freight", "avg_payment_value"],
    "Satisfaction & Delivery": ["avg_review", "n_reviews", "late_delivery_rate"],
}

FEATURE_LABELS = {
    "n_orders": "Number of past orders",
    "total_spend": "Total amount spent (R$)",
    "avg_order_value": "Average order value (R$)",
    "total_freight": "Total freight paid (R$)",
    "avg_review": "Average review score (1-5)",
    "n_reviews": "Number of reviews given",
    "n_products": "Distinct products purchased",
    "n_sellers": "Distinct sellers used",
    "n_categories": "Product categories browsed",
    "n_payments": "Payment methods used",
    "avg_payment_value": "Average payment value (R$)",
    "late_delivery_rate": "Late-delivery rate (0-1)",
}

FEATURE_HELP = {
    "n_orders": "How many orders the customer has placed to date.",
    "total_spend": "Cumulative monetary value of all orders (Brazilian Real).",
    "avg_order_value": "Mean value of a single order (total_spend / n_orders).",
    "total_freight": "Cumulative freight cost paid by the customer.",
    "avg_review": "Mean satisfaction score across reviews (1 worst, 5 best).",
    "n_reviews": "Count of reviews the customer has written.",
    "n_products": "Number of distinct products the customer has bought.",
    "n_sellers": "Number of distinct sellers the customer has transacted with.",
    "n_categories": "Number of distinct product categories browsed/purchased.",
    "n_payments": "Number of distinct payment methods used.",
    "avg_payment_value": "Mean payment instalment value (R$).",
    "late_delivery_rate": "Share of orders delivered later than the estimate (0-1).",
}

# Sensible defaults so the form is usable without prior knowledge.
DEFAULTS = {
    "n_orders": 2,
    "total_spend": 500.0,
    "avg_order_value": 250.0,
    "total_freight": 50.0,
    "avg_review": 4.0,
    "n_reviews": 2,
    "n_products": 5,
    "n_sellers": 3,
    "n_categories": 4,
    "n_payments": 1,
    "avg_payment_value": 250.0,
    "late_delivery_rate": 0.1,
}

# Risk tiers keyed by the lower probability bound.
RISK_TIERS = {
    "Low": {"min": 0.0, "max": 0.30, "color": COLORS["success"], "label": "Low Risk"},
    "Medium": {"min": 0.30, "max": 0.45, "color": COLORS["accent"], "label": "Medium Risk"},
    "High": {"min": 0.45, "max": 1.01, "color": COLORS["danger"], "label": "High Risk"},
}

# Business recommendation per risk tier (owner + priority from the governance plan).
RECOMMENDATIONS = {
    "High": {
        "action": "Personalized win-back offer + customer-success call",
        "owner": "CRM Team",
        "priority": "P1",
    },
    "Medium": {
        "action": "Automated re-engagement email sequence",
        "owner": "Marketing Team",
        "priority": "P2",
    },
    "Low": {
        "action": "No action required; continue monitoring",
        "owner": "—",
        "priority": "P3",
    },
}

# Retention value assumptions (illustrative, derived from Phase 06 §23).
RECOVERY = {
    "cost_per_contact": 15.0,
    "clv_recovered": 120.0,
    "recovery_rate": 0.20,
}

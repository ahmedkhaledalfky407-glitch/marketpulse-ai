"""Generate Sprint 07.0 diagram exports (PNG + PDF) using matplotlib."""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PNG_DIR = os.path.join(OUT_DIR, "..", "png")
PDF_DIR = os.path.join(OUT_DIR, "..", "pdf")
os.makedirs(PNG_DIR, exist_ok=True)
os.makedirs(PDF_DIR, exist_ok=True)

# Enterprise color palette
PALETTE = {
    "primary": "#2E86AB",
    "secondary": "#A23B72",
    "accent": "#F18F01",
    "success": "#2ECC71",
    "warning": "#F39C12",
    "danger": "#E74C3C",
    "neutral": "#95A5A6",
    "light_bg": "#F8F9FA",
    "dark_text": "#2C3E50",
    "white": "#FFFFFF",
}

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "Helvetica"]
plt.rcParams["axes.edgecolor"] = PALETTE["neutral"]
plt.rcParams["axes.linewidth"] = 0.8


def save_fig(fig, name):
    fig.savefig(os.path.join(PNG_DIR, f"{name}.png"), dpi=200, bbox_inches="tight", facecolor="white")
    fig.savefig(os.path.join(PDF_DIR, f"{name}.pdf"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ============================================================
# 1. Enterprise BI Architecture
# ============================================================
def draw_architecture():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_facecolor(PALETTE["white"])

    # Title block
    title_box = FancyBboxPatch((0.3, 7.2), 13.4, 0.7, boxstyle="round,pad=0.05",
                                facecolor=PALETTE["primary"], edgecolor="none", linewidth=0)
    ax.add_patch(title_box)
    ax.text(7, 7.55, "Olist Marketplace — Enterprise BI Architecture",
            ha="center", va="center", fontsize=16, weight="bold", color="white")
    ax.text(7, 7.35, "Sprint 07.0 | Phase 07 Enterprise Business Intelligence",
            ha="center", va="center", fontsize=10, color="white", alpha=0.9)

    # Layer boxes
    layers = [
        (1.0, 5.8, 3.0, 1.2, PALETTE["accent"], "Data Sources\n(Olist Raw Datasets)", "9 Tables\n~100K Orders\n2016–2018"),
        (5.0, 5.8, 3.0, 1.2, PALETTE["primary"], "Data Warehouse\n(SQL Server 2025)", "Kimball Methodology\nStar Schema\nConformed Dimensions"),
        (9.0, 5.8, 3.0, 1.2, PALETTE["secondary"], "Semantic Layer\n(Star Schema)", "5 Core KPIs\nExecutive Summary\nSales, Customer, Ops, Finance"),
        (3.5, 3.8, 3.0, 1.2, PALETTE["success"], "Power BI Dashboards", "Executive Dashboard\nSales, Customer, Ops, Finance"),
        (7.5, 3.8, 3.0, 1.2, PALETTE["warning"], "Stakeholders", "Executives, Managers,\nAnalysts, CX Teams"),
    ]

    for x, y, w, h, color, title, desc in layers:
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                             facecolor=color, edgecolor="white", linewidth=2, alpha=0.9)
        ax.add_patch(box)
        ax.text(x + w/2, y + h/2 + 0.15, title, ha="center", va="center",
                fontsize=11, weight="bold", color="white")
        ax.text(x + w/2, y + h/2 - 0.25, desc, ha="center", va="center",
                fontsize=9, color="white", alpha=0.95)

    # Arrows
    arrows = [
        (4.0, 6.4, 5.0, 6.4), (8.0, 6.4, 9.0, 6.4),
        (5.5, 5.8, 5.5, 5.0), (9.5, 5.8, 9.5, 5.0),
        (6.5, 3.8, 6.5, 3.0), (10.5, 3.8, 10.5, 3.0),
    ]
    for x1, y1, x2, y2 in arrows:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))

    # Legend / notes
    note_y = 1.2
    ax.text(0.5, note_y + 0.4, "Governance:", fontsize=10, weight="bold", color=PALETTE["dark_text"])
    notes = [
        "• CRISP-DM Methodology",
        "• Kimball Star Schema",
        "• SQL Server 2025",
        "• Enterprise Design System",
        "• Quality Gates G1–G6",
    ]
    for i, note in enumerate(notes):
        ax.text(0.5, note_y - i*0.35, note, fontsize=9, color=PALETTE["dark_text"])

    save_fig(fig, "enterprise_bi_architecture")


# ============================================================
# 2. Business Process Flow
# ============================================================
def draw_business_process():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_facecolor(PALETTE["white"])

    title_box = FancyBboxPatch((0.3, 7.2), 13.4, 0.7, boxstyle="round,pad=0.05",
                                facecolor=PALETTE["secondary"], edgecolor="none", linewidth=0)
    ax.add_patch(title_box)
    ax.text(7, 7.55, "Olist Marketplace — Business Process Flow to BI",
            ha="center", va="center", fontsize=16, weight="bold", color="white")
    ax.text(7, 7.35, "Sprint 07.0 | Phase 07 Enterprise Business Intelligence",
            ha="center", va="center", fontsize=10, color="white", alpha=0.9)

    steps = [
        (1.0, 5.5, 2.2, 1.0, PALETTE["primary"], "1. Browse\n& Order"),
        (4.0, 5.5, 2.2, 1.0, PALETTE["accent"], "2. Payment\nProcessing"),
        (7.0, 5.5, 2.2, 1.0, PALETTE["success"], "3. Seller\nFulfillment"),
        (10.0, 5.5, 2.2, 1.0, PALETTE["warning"], "4. Delivery\n& Logistics"),
        (1.0, 3.0, 2.2, 1.0, PALETTE["danger"], "5. Review\n& Rating"),
        (4.0, 3.0, 2.2, 1.0, PALETTE["neutral"], "6. BI Layer\n(Power BI)"),
        (7.0, 3.0, 2.2, 1.0, PALETTE["primary"], "7. Executive\nDashboard"),
        (10.0, 3.0, 2.2, 1.0, PALETTE["secondary"], "8. Insights\n& Action"),
    ]

    for x, y, w, h, color, text in steps:
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                             facecolor=color, edgecolor="white", linewidth=2, alpha=0.9)
        ax.add_patch(box)
        ax.text(x + w/2, y + h/2, text, ha="center", va="center",
                fontsize=10, weight="bold", color="white")

    # Horizontal arrows top row
    for i in range(7):
        ax.annotate("", xy=(3.2 + i*3.0, 6.0), xytext=(1.0 + i*3.0 + 0.2, 6.0),
                    arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))

    # Vertical + horizontal connections to bottom row
    ax.annotate("", xy=(2.1, 4.0), xytext=(2.1, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))
    ax.annotate("", xy=(6.2, 4.0), xytext=(6.2, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))
    ax.annotate("", xy=(9.2, 4.0), xytext=(9.2, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))

    ax.annotate("", xy=(5.2, 3.5), xytext=(3.2, 3.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))
    ax.annotate("", xy=(8.2, 3.5), xytext=(6.2, 3.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))
    ax.annotate("", xy=(11.2, 3.5), xytext=(9.2, 3.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))

    # KPI mapping box
    box = FancyBboxPatch((0.3, 0.3), 13.4, 1.8, boxstyle="round,pad=0.05",
                         facecolor=PALETTE["light_bg"], edgecolor=PALETTE["neutral"], linewidth=1)
    ax.add_patch(box)
    ax.text(7, 1.9, "BI KPI Mapping", ha="center", va="center", fontsize=11, weight="bold", color=PALETTE["dark_text"])
    kpi_text = (
        "Orders → Total Revenue, AOV, Order Count    "
        "Payments → Payment Mix, Installments    "
        "Delivery → On-Time Rate, Avg Delivery Time    "
        "Reviews → CSAT, NPS, Satisfaction    "
        "Sellers → Seller Ratings, Performance Score"
    )
    ax.text(7, 1.5, kpi_text, ha="center", va="center", fontsize=8, color=PALETTE["dark_text"])
    ax.text(7, 1.1, "Stakeholders: CEO/Finance, Sales, CX/Marketing, Operations",
            ha="center", va="center", fontsize=8, color=PALETTE["dark_text"], style="italic")

    save_fig(fig, "business_process_flow")


# ============================================================
# 3. Conceptual Star Schema
# ============================================================
def draw_star_schema():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_facecolor(PALETTE["white"])

    title_box = FancyBboxPatch((0.3, 7.2), 13.4, 0.7, boxstyle="round,pad=0.05",
                                facecolor=PALETTE["accent"], edgecolor="none", linewidth=0)
    ax.add_patch(title_box)
    ax.text(7, 7.55, "Olist Marketplace — Conceptual Star Schema",
            ha="center", va="center", fontsize=16, weight="bold", color="white")
    ax.text(7, 7.35, "Sprint 07.0 | Phase 07 Enterprise Business Intelligence",
            ha="center", va="center", fontsize=10, color="white", alpha=0.9)

    # Fact table (center)
    fact = FancyBboxPatch((5.5, 3.5), 3.0, 2.2, boxstyle="round,pad=0.08",
                          facecolor=PALETTE["accent"], edgecolor="white", linewidth=2)
    ax.add_patch(fact)
    ax.text(7, 5.4, "Fact_Sales", ha="center", va="center", fontsize=12, weight="bold", color="white")
    metrics = ["order_id", "product_id", "seller_id", "customer_id", "date_id", "payment_id",
               "amount", "freight", "quantity"]
    for i, m in enumerate(metrics):
        ax.text(7, 5.2 - i*0.28, m, ha="center", va="center", fontsize=8, color="white", alpha=0.95)

    # Dimension tables around the fact
    dims = [
        (1.5, 5.8, 3.0, 1.8, PALETTE["primary"], "Dim_Customer", "customer_id, state, city,\nsegment, first_order_date,\ntotal_orders, total_spend"),
        (9.5, 5.8, 3.0, 1.8, PALETTE["secondary"], "Dim_Product", "product_id, category_en,\ncategory_pt, weight_g,\nphotos_qty, avg_rating"),
        (1.5, 1.5, 3.0, 1.8, PALETTE["success"], "Dim_Seller", "seller_id, state, city,\ntotal_sales, avg_rating,\non_time_rate"),
        (9.5, 1.5, 3.0, 1.8, PALETTE["warning"], "Dim_Date", "date_id, date, day,\nmonth, quarter, year,\nis_weekend, is_holiday"),
        (5.5, 0.8, 3.0, 1.2, "#9B59B6", "Dim_Payment", "payment_id, type,\ninstallments, value"),
    ]

    dim_centers = []
    for x, y, w, h, color, title, cols in dims:
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                             facecolor=color, edgecolor="white", linewidth=2, alpha=0.9)
        ax.add_patch(box)
        cx, cy = x + w/2, y + h/2
        dim_centers.append((cx, cy))
        ax.text(cx, cy + 0.25, title, ha="center", va="center", fontsize=10, weight="bold", color="white")
        ax.text(cx, cy - 0.2, cols, ha="center", va="center", fontsize=8, color="white", alpha=0.95)

    # Relationship lines from fact to dims
    fact_cx, fact_cy = 7, 5.1
    for cx, cy in dim_centers:
        ax.plot([fact_cx, cx], [fact_cy, cy], color=PALETTE["dark_text"], lw=1.2, linestyle="--", alpha=0.6)
        ax.scatter([cx], [cy], s=30, color=PALETTE["dark_text"], zorder=5)

    save_fig(fig, "conceptual_star_schema")


# ============================================================
# 4. Conceptual ERD
# ============================================================
def draw_erd():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_facecolor(PALETTE["white"])

    title_box = FancyBboxPatch((0.3, 7.2), 13.4, 0.7, boxstyle="round,pad=0.05",
                                facecolor=PALETTE["primary"], edgecolor="none", linewidth=0)
    ax.add_patch(title_box)
    ax.text(7, 7.55, "Olist Marketplace — Conceptual Entity Relationship Diagram",
            ha="center", va="center", fontsize=16, weight="bold", color="white")
    ax.text(7, 7.35, "Sprint 07.0 | Phase 07 Enterprise Business Intelligence",
            ha="center", va="center", fontsize=10, color="white", alpha=0.9)

    entities = [
        (1.0, 5.8, 2.8, 1.6, PALETTE["primary"], "Customers", "PK: customer_id\ncustomer_unique_id\nzip_code_prefix\ncity, state"),
        (5.5, 5.8, 2.8, 1.6, PALETTE["accent"], "Orders", "PK: order_id\nFK: customer_id\nstatus, timestamps\n(purchase, approved,\ndelivered, estimated)"),
        (10.0, 5.8, 2.8, 1.6, PALETTE["warning"], "Order_Items", "PK: order_id+item_id\nFK: product_id, seller_id\nprice, freight_value\nshipping_limit_date"),
        (1.0, 2.8, 2.8, 1.6, PALETTE["success"], "Products", "PK: product_id\ncategory_name_en\nweight_g, photos_qty\ndimensions (L,H,W)"),
        (5.5, 2.8, 2.8, 1.6, PALETTE["secondary"], "Sellers", "PK: seller_id\nzip_code_prefix\ncity, state"),
        (10.0, 2.8, 2.8, 1.6, PALETTE["danger"], "Order_Payments", "PK: order_id+seq\npayment_type\ninstallments\npayment_value"),
        (3.5, 0.5, 3.0, 1.4, "#9B59B6", "Order_Reviews", "PK: review_id\nFK: order_id\nreview_score (1-5)\ncomment, timestamps"),
    ]

    entity_centers = []
    for x, y, w, h, color, title, desc in entities:
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                             facecolor=color, edgecolor="white", linewidth=2, alpha=0.9)
        ax.add_patch(box)
        cx, cy = x + w/2, y + h/2
        entity_centers.append((cx, cy, title))
        ax.text(cx, cy + 0.3, title, ha="center", va="center", fontsize=10, weight="bold", color="white")
        ax.text(cx, cy - 0.2, desc, ha="center", va="center", fontsize=7.5, color="white", alpha=0.95, linespacing=1.3)

    # Relationships
    rels = [
        (0, 1, "places", "1..*"),
        (1, 2, "contains", "1..*"),
        (2, 3, "references", "N..1"),
        (2, 4, "fulfilled_by", "N..1"),
        (1, 5, "pays_with", "1..*"),
        (1, 6, "receives", "0..1"),
    ]
    for i, j, label, cardinality in rels:
        x1, y1, _ = entity_centers[i]
        x2, y2, _ = entity_centers[j]
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2,
                                   connectionstyle="arc3,rad=0.1"))
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx + 0.1, my + 0.1, label, fontsize=8, color=PALETTE["dark_text"],
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor=PALETTE["neutral"], alpha=0.9))

    # Cardinality labels
    ax.text(2.4, 5.2, "1", fontsize=9, weight="bold", color=PALETTE["dark_text"])
    ax.text(2.4, 5.5, "*", fontsize=9, weight="bold", color=PALETTE["dark_text"])
    ax.text(7.7, 5.2, "*", fontsize=9, weight="bold", color=PALETTE["dark_text"])
    ax.text(7.7, 5.5, "1", fontsize=9, weight="bold", color=PALETTE["dark_text"])

    save_fig(fig, "conceptual_erd")


# ============================================================
# 5. Dashboard Portfolio Overview
# ============================================================
def draw_dashboard_portfolio():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_facecolor(PALETTE["white"])

    title_box = FancyBboxPatch((0.3, 7.2), 13.4, 0.7, boxstyle="round,pad=0.05",
                                facecolor=PALETTE["secondary"], edgecolor="none", linewidth=0)
    ax.add_patch(title_box)
    ax.text(7, 7.55, "Olist Marketplace — Dashboard Portfolio Overview",
            ha="center", va="center", fontsize=16, weight="bold", color="white")
    ax.text(7, 7.35, "Sprint 07.0 | Phase 07 Enterprise Business Intelligence",
            ha="center", va="center", fontsize=10, color="white", alpha=0.9)

    # Executive Tier
    exec_box = FancyBboxPatch((0.5, 5.8), 13.0, 1.2, boxstyle="round,pad=0.06",
                              facecolor=PALETTE["accent"], edgecolor="white", linewidth=2)
    ax.add_patch(exec_box)
    ax.text(7, 6.7, "Executive Tier", ha="center", va="center", fontsize=11, weight="bold", color="white")
    ax.text(7, 6.3, "Executive Summary Dashboard (1 Page)  |  KPI Cards  |  Trend Indicators  |  Key Alerts  |  Revenue/Customer/Operations Health",
            ha="center", va="center", fontsize=9, color="white", alpha=0.95)

    # Department Tier
    dept_y = 4.2
    dept_w = 3.0
    dept_h = 1.4
    depts = [
        (0.5, dept_y, dept_w, dept_h, PALETTE["primary"], "Sales Performance", "Revenue by Category\nRevenue by Region\nSeller Performance\nAOV Trends\nCategory Mix"),
        (4.0, dept_y, dept_w, dept_h, PALETTE["secondary"], "Customer Analytics", "Retention Rate\nCLV Distribution\nCustomer Segments\nSatisfaction Trends\nChurn Risk"),
        (7.5, dept_y, dept_w, dept_h, PALETTE["success"], "Operations", "On-Time Delivery\nAvg Delivery Time\nFulfillment Rate\nCancellation Rate\nDelay Analysis"),
        (11.0, dept_y, dept_w, dept_h, "#9B59B6", "Financial", "Payment Mix\nRevenue per Seller\nFreight Economics\nInstallment Analysis"),
    ]
    for x, y, w, h, color, title, items in depts:
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                             facecolor=color, edgecolor="white", linewidth=2)
        ax.add_patch(box)
        cx, cy = x + w/2, y + h/2
        ax.text(cx, cy + 0.25, title, ha="center", va="center", fontsize=10, weight="bold", color="white")
        ax.text(cx, cy - 0.15, items, ha="center", va="center", fontsize=8, color="white", alpha=0.95, linespacing=1.4)

    # Detail Tier
    detail_box = FancyBboxPatch((0.5, 1.0), 13.0, 1.0, boxstyle="round,pad=0.06",
                                facecolor=PALETTE["neutral"], edgecolor="white", linewidth=2)
    ax.add_patch(detail_box)
    ax.text(7, 1.7, "Detail Tier — Drillthrough Reports", ha="center", va="center", fontsize=11, weight="bold", color="white")
    ax.text(7, 1.25, "Order Detail  |  Customer Profile  |  Seller Performance  |  Product Analysis  |  Review Sentiment",
            ha="center", va="center", fontsize=9, color="white", alpha=0.95)

    # Hierarchy arrows
    ax.annotate("", xy=(7, 6.0), xytext=(7, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.5))
    ax.annotate("", xy=(2.0, 5.0), xytext=(7, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))
    ax.annotate("", xy=(5.5, 5.0), xytext=(7, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))
    ax.annotate("", xy=(9.5, 5.0), xytext=(7, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))
    ax.annotate("", xy=(12.5, 5.0), xytext=(7, 5.5),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))

    ax.annotate("", xy=(2.0, 2.0), xytext=(2.0, 4.2),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))
    ax.annotate("", xy=(5.5, 2.0), xytext=(5.5, 4.2),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))
    ax.annotate("", xy=(9.5, 2.0), xytext=(9.5, 4.2),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))
    ax.annotate("", xy=(12.5, 2.0), xytext=(12.5, 4.2),
                arrowprops=dict(arrowstyle="->", color=PALETTE["dark_text"], lw=1.2))

    save_fig(fig, "dashboard_portfolio_overview")


if __name__ == "__main__":
    draw_architecture()
    draw_business_process()
    draw_star_schema()
    draw_erd()
    draw_dashboard_portfolio()
    print("Diagrams generated successfully.")

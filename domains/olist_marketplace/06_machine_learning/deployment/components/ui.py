"""Shared UI components for the Olist Churn Predictor (V1 Streamlit).

Added 2026-11-28 to complete V1: ``app.py`` imports ``page_header``,
``kpi_card``, ``error_banner`` and ``footer`` from this module, which was
missing from the repo (``components/`` contained only a .gitkeep).

UI polish 2026-11-28 (visual only — no logic changes): class-based styling
from ``assets/style.css`` design tokens, plus two subject-specific visuals
shared with V2 — a segmented risk gauge (Low/Medium/High bands with the
operating-threshold tick) and diverging SHAP driver bars around a zero line.
"""

from pathlib import Path

import streamlit as st

from config.settings import APP_TITLE, APP_VERSION, COLORS, RISK_TIERS

_CSS_PATH = Path(__file__).resolve().parent.parent / "assets" / "style.css"


def inject_css() -> None:
    """Inject the shared stylesheet, resolved relative to this file.

    The previous Home-page loader used a working-directory-relative path,
    which misses on Streamlit Cloud (the app then renders unstyled).
    Every page should call this instead of reading the file itself.
    """
    if _CSS_PATH.exists():
        st.markdown(
            f"<style>{_CSS_PATH.read_text(encoding='utf-8')}</style>",
            unsafe_allow_html=True,
        )


def feature_card(icon: str, title: str, text: str) -> None:
    """Navigation feature card used on the Home page."""
    st.markdown(
        f"""
        <div class="feature-card">
          <div class="feature-icon">{icon}</div>
          <div class="feature-title">{title}</div>
          <div class="feature-text">{text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def action_card(action: str, owner: str, priority: str, tier: str) -> None:
    """Styled recommendation card shown under the prediction gauge."""
    cfg = RISK_TIERS[tier]
    st.markdown(
        f"""
        <div class="action-card" style="--tier:{cfg['color']}">
          <div class="action-head">
            <span class="action-title">Recommended action</span>
            <span class="priority-chip">{priority}</span>
          </div>
          <div class="action-body">{action}</div>
          <div class="action-owner">Owner: {owner}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div class="app-header">
          <h1>{title}</h1>
          <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label: str, value: str, sub: str = "",
             color: str = COLORS["primary"]) -> None:
    st.markdown(
        f"""
        <div class="kpi-card" style="--accent:{color}">
          <div class="kpi-label">{label}</div>
          <div class="kpi-value">{value}</div>
          <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def risk_gauge(probability: float, tier: str, threshold: float) -> None:
    """Segmented probability gauge: tier bands, threshold tick, marker."""
    cfg = RISK_TIERS[tier]
    pct = min(max(probability, 0.0), 1.0) * 100
    thr = min(max(threshold, 0.0), 1.0) * 100
    st.markdown(
        f"""
        <div class="result-card">
          <div class="result-top">
            <div>
              <div class="result-label">Churn probability</div>
              <div class="result-value">{probability:.1%}</div>
            </div>
            <span class="tier-badge" style="--tier:{cfg['color']}">
              {cfg['label']}</span>
          </div>
          <div class="gauge-track">
            <div class="gauge-seg seg-low"></div>
            <div class="gauge-seg seg-med"></div>
            <div class="gauge-seg seg-high"></div>
            <div class="gauge-threshold" style="left:{thr:.1f}%"></div>
            <div class="gauge-marker" style="left:{pct:.1f}%"></div>
          </div>
          <div class="gauge-scale">
            <span style="left:0%">0%</span>
            <span style="left:30%">30%</span>
            <span style="left:{thr:.1f}%">threshold {threshold:.2f}</span>
            <span style="left:100%">100%</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def drivers_chart(top_drivers: dict) -> None:
    """Diverging SHAP bars: red pushes toward churn, green pulls away."""
    if not top_drivers:
        return
    max_abs = max(abs(v) for v in top_drivers.values()) or 1.0
    rows = []
    for name, v in top_drivers.items():
        width = abs(v) / max_abs * 50.0
        side = "pos" if v >= 0 else "neg"
        rows.append(
            f"""
            <div class="driver-row">
              <span class="driver-name">{name}</span>
              <div class="driver-track">
                <div class="driver-zero"></div>
                <div class="driver-fill {side}"
                     style="width:{width:.1f}%"></div>
              </div>
              <span class="driver-value">{v:+.3f}</span>
            </div>"""
        )
    st.markdown(
        '<div class="drivers">' + "".join(rows) + "</div>"
        '<p class="drivers-note">Bars show SHAP impact on churn risk — '
        "red increases risk, green decreases it.</p>",
        unsafe_allow_html=True,
    )


def tier_mix_bar(n_low: int, n_med: int, n_high: int) -> None:
    """Stacked proportion bar of the session portfolio by risk tier."""
    total = max(n_low + n_med + n_high, 1)
    st.markdown(
        f"""
        <div class="mix-bar">
          <div class="mix-seg" style="width:{n_low / total * 100:.1f}%;
               background:{RISK_TIERS['Low']['color']}"></div>
          <div class="mix-seg" style="width:{n_med / total * 100:.1f}%;
               background:{RISK_TIERS['Medium']['color']}"></div>
          <div class="mix-seg" style="width:{n_high / total * 100:.1f}%;
               background:{RISK_TIERS['High']['color']}"></div>
        </div>
        <p class="mix-legend">Low {n_low} · Medium {n_med} · High {n_high}</p>
        """,
        unsafe_allow_html=True,
    )


def metric_bars(metrics: dict) -> None:
    """Labelled 0–1 bars for evaluation metrics."""
    rows = []
    for name, v in metrics.items():
        try:
            fv = float(v)
        except (TypeError, ValueError):
            continue
        rows.append(
            f"""
            <div class="metric-row">
              <span class="metric-name">{name}</span>
              <div class="metric-track">
                <div class="metric-fill" style="width:{fv * 100:.1f}%"></div>
              </div>
              <span class="metric-value">{fv:.4f}</span>
            </div>"""
        )
    if rows:
        st.markdown('<div class="metrics">' + "".join(rows) + "</div>",
                    unsafe_allow_html=True)


def error_banner(html: str) -> None:
    st.markdown(
        f"""<div class="error-banner">{html}</div>""",
        unsafe_allow_html=True,
    )


def footer() -> None:
    st.markdown("---")
    st.caption(f"{APP_TITLE} — {APP_VERSION} · Phase 06 churn model · "
               "Local demonstration only; not a production system.")

"""Shared UI components for the Olist Churn Predictor (V1 Streamlit).

Added 2026-11-28 to complete V1: ``app.py`` imports ``page_header``,
``kpi_card``, ``error_banner`` and ``footer`` from this module, which was
missing from the repo (``components/`` contained only a .gitkeep).
"""

import streamlit as st

from config.settings import APP_TITLE, APP_VERSION, COLORS


def page_header(title: str, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div style="border-bottom:3px solid {COLORS['primary']};
                    padding-bottom:0.4rem; margin-bottom:1rem;">
          <h1 style="color:{COLORS['dark']}; margin:0;">{title}</h1>
          <p style="color:{COLORS['grey']}; margin:0.2rem 0 0;">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label: str, value: str, sub: str = "",
             color: str = COLORS["primary"]) -> None:
    st.markdown(
        f"""
        <div style="border-left:5px solid {color}; background:#F7F9FA;
                    padding:0.8rem 1rem; border-radius:6px;">
          <div style="color:{COLORS['grey']}; font-size:0.8rem;">{label}</div>
          <div style="color:{COLORS['dark']}; font-size:1.25rem;
                      font-weight:700;">{value}</div>
          <div style="color:{color}; font-size:0.8rem;">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def error_banner(html: str) -> None:
    st.markdown(
        f"""
        <div style="border:1px solid {COLORS['danger']};
                    background:#FDECEA; color:#7B241C; padding:1rem;
                    border-radius:6px;">{html}</div>
        """,
        unsafe_allow_html=True,
    )


def footer() -> None:
    st.markdown("---")
    st.caption(f"{APP_TITLE} — {APP_VERSION} · Phase 06 churn model · "
               "Local demonstration only; not a production system.")

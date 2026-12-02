"""Pestaña Dashboard: analítica y visualización de los datos de entrenamiento (data/train.csv)."""

import streamlit as st

from components import charts
from components.filters import sidebar_filters
from components.kpis import show_kpis
from core.config import DASHBOARD_SUBTITLE, DASHBOARD_TITLE
from services.data import load_train


def _plot(fig) -> None:
    st.plotly_chart(fig, width="stretch")


def render() -> None:
    """Dibuja la pestaña Dashboard."""
    st.title(DASHBOARD_TITLE)
    st.caption(DASHBOARD_SUBTITLE)

    df = sidebar_filters(load_train())
    if df.empty:
        st.warning("Ninguna vivienda cumple los filtros seleccionados.")
        return

    show_kpis(df)
    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        _plot(charts.price_histogram(df))
    with col2:
        _plot(charts.price_by_quality(df))

    col3, col4 = st.columns(2)
    with col3:
        _plot(charts.price_vs_area(df))
    with col4:
        _plot(charts.price_by_decade(df))

    _plot(charts.price_by_neighborhood(df))

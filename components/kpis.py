"""Tarjetas de KPIs del Dashboard."""

import pandas as pd
import streamlit as st


def _usd(valor: float) -> str:
    return f"${valor:,.0f}"


def show_kpis(df: pd.DataFrame) -> None:
    """Muestra una fila de tarjetas con los indicadores principales."""
    precio = df["SalePrice"]
    cols = st.columns(5)
    cols[0].metric("Viviendas", f"{len(df):,}")
    cols[1].metric("Precio mediano", _usd(precio.median()))
    cols[2].metric("Precio promedio", _usd(precio.mean()))
    cols[3].metric(
        "Precio mediano por pie²",
        _usd(df["PrecioPorPie2"].median()),
        help="Precio de venta dividido entre el área habitable sobre el suelo (GrLivArea).",
    )
    cols[4].metric("Rango de precios", f"{_usd(precio.min())} – {_usd(precio.max())}")

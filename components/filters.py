"""Filtros del Dashboard en la barra lateral."""

import pandas as pd
import streamlit as st


def sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Dibuja los filtros en la barra lateral y devuelve los datos filtrados."""
    st.sidebar.header("Filtros")

    barrios = sorted(df["Barrio"].unique())
    sel_barrios = st.sidebar.multiselect(
        "Barrio", barrios, placeholder="Todos los barrios"
    )

    precio_min, precio_max = int(df["SalePrice"].min()), int(df["SalePrice"].max())
    sel_precio = st.sidebar.slider(
        "Rango de precio ($)",
        min_value=precio_min,
        max_value=precio_max,
        value=(precio_min, precio_max),
        step=5_000,
        format="$%d",
    )

    sel_calidad = st.sidebar.slider(
        "Calidad general (1 = muy mala, 10 = excelente)",
        min_value=1,
        max_value=10,
        value=(1, 10),
    )

    anio_min, anio_max = int(df["YearBuilt"].min()), int(df["YearBuilt"].max())
    sel_anio = st.sidebar.slider(
        "Año de construcción",
        min_value=anio_min,
        max_value=anio_max,
        value=(anio_min, anio_max),
    )

    mask = (
        df["SalePrice"].between(*sel_precio)
        & df["OverallQual"].between(*sel_calidad)
        & df["YearBuilt"].between(*sel_anio)
    )
    if sel_barrios:
        mask &= df["Barrio"].isin(sel_barrios)
    return df[mask]

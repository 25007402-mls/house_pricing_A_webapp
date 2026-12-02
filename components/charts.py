"""Gráficas (Plotly) del Dashboard."""

import pandas as pd
import plotly.express as px
from plotly.graph_objects import Figure

COLOR = "#2E6DB4"
LABELS = {
    "SalePrice": "Precio de venta ($)",
    "GrLivArea": "Área habitable (pie²)",
    "OverallQual": "Calidad general",
    "YearBuilt": "Año de construcción",
    "DecadaConstruccion": "Década de construcción",
    "Barrio": "Barrio",
    "count": "Viviendas",
}


def _style(fig: Figure) -> Figure:
    fig.update_layout(margin=dict(l=10, r=10, t=50, b=10), yaxis_tickformat=",")
    return fig


def price_histogram(df: pd.DataFrame) -> Figure:
    """Distribución del precio de venta, con la mediana marcada."""
    fig = px.histogram(
        df, x="SalePrice", nbins=40, labels=LABELS,
        title="Distribución del precio de venta",
        color_discrete_sequence=[COLOR],
    )
    mediana = df["SalePrice"].median()
    fig.add_vline(
        x=mediana, line_dash="dash", line_color="#D1495B",
        annotation_text=f"Mediana ${mediana:,.0f}",
    )
    fig.update_layout(yaxis_title="Viviendas", xaxis_tickformat="$,", bargap=0.05)
    return _style(fig)


def price_by_neighborhood(df: pd.DataFrame) -> Figure:
    """Precio mediano por barrio, de mayor a menor."""
    resumen = (
        df.groupby("Barrio")
        .agg(Mediana=("SalePrice", "median"), Viviendas=("SalePrice", "size"))
        .sort_values("Mediana")
        .reset_index()
    )
    fig = px.bar(
        resumen, x="Mediana", y="Barrio", orientation="h",
        hover_data={"Viviendas": True, "Mediana": ":$,.0f"},
        labels={"Mediana": "Precio mediano ($)", "Barrio": ""},
        title="Precio mediano por barrio",
        color_discrete_sequence=[COLOR],
    )
    fig.update_layout(height=max(350, 22 * len(resumen)), xaxis_tickformat="$,")
    return _style(fig)


def price_by_quality(df: pd.DataFrame) -> Figure:
    """Distribución del precio según la calidad general (boxplot)."""
    fig = px.box(
        df.sort_values("OverallQual"), x="OverallQual", y="SalePrice", labels=LABELS,
        title="Precio según calidad general",
        color_discrete_sequence=[COLOR],
    )
    fig.update_layout(xaxis_type="category", yaxis_tickformat="$,")
    return _style(fig)


def price_vs_area(df: pd.DataFrame) -> Figure:
    """Precio vs área habitable, coloreado por calidad general."""
    fig = px.scatter(
        df, x="GrLivArea", y="SalePrice", color="OverallQual",
        hover_data={"Barrio": True, "YearBuilt": True},
        labels=LABELS, title="Precio vs área habitable",
        color_continuous_scale="Blues", opacity=0.75,
    )
    fig.update_layout(yaxis_tickformat="$,", xaxis_tickformat=",")
    return _style(fig)


def price_by_decade(df: pd.DataFrame) -> Figure:
    """Precio mediano por década de construcción."""
    resumen = (
        df.groupby("DecadaConstruccion")
        .agg(Mediana=("SalePrice", "median"), Viviendas=("SalePrice", "size"))
        .reset_index()
    )
    fig = px.line(
        resumen, x="DecadaConstruccion", y="Mediana", markers=True,
        hover_data={"Viviendas": True, "Mediana": ":$,.0f"},
        labels={**LABELS, "Mediana": "Precio mediano ($)"},
        title="Precio mediano por década de construcción",
        color_discrete_sequence=[COLOR],
    )
    fig.update_layout(yaxis_tickformat="$,", xaxis_tickformat="d")
    return _style(fig)

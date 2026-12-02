"""Componentes de la pestaña Predicciones: inputs de las variables del modelo y
modal con el resultado."""

from datetime import datetime

import pandas as pd
import streamlit as st

from core.features import FEATURES, NO_TIENE

MESES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]


def feature_input(name: str, df: pd.DataFrame):
    """Dibuja el input de una variable y devuelve su valor (None = "No tiene").

    Rango, opciones y valor inicial salen de train.csv: mediana para las
    continuas y valor más frecuente (incluido el vacío) para las demás.
    """
    spec = FEATURES[name]
    col = df[name]
    help_text = f"Variable del modelo: `{name}`"

    if spec["tipo"] == "continua":
        sin_valor = False
        if spec.get("no_tiene"):
            sin_valor = st.checkbox(f"{spec['label']}: {NO_TIENE.lower()}", key=f"{name}_no_tiene")
        value = st.slider(
            spec["label"],
            min_value=int(col.min()),
            max_value=int(col.max()),
            value=int(col.median()),
            key=name,
            help=help_text,
            disabled=sin_valor,
        )
        return None if sin_valor else value

    leyenda = spec.get("leyenda")
    presentes = set(col.dropna().unique())
    if leyenda:
        options = [code for code in leyenda if code in presentes]
    else:
        options = list(range(int(col.min()), int(col.max()) + 1))
    if spec.get("no_tiene"):
        options = [None] + options

    moda = col.value_counts(dropna=False).idxmax()
    default = None if pd.isna(moda) else moda

    def _format(value) -> str:
        if value is None:
            return NO_TIENE
        return leyenda[value] if leyenda else str(value)

    return st.selectbox(
        spec["label"],
        options,
        index=options.index(default),
        format_func=_format,
        key=name,
        help=help_text,
    )


def format_timestamp(timestamp: str) -> str:
    """'2026-12-01T19:30:15.123456-06:00' → '1 de diciembre de 2026, 19:30:15 (UTC-06:00)'."""
    dt = datetime.fromisoformat(timestamp)
    offset = dt.strftime("%z")
    offset = f"UTC{offset[:3]}:{offset[3:]}" if offset else "hora local"
    return f"{dt.day} de {MESES[dt.month - 1]} de {dt.year}, {dt:%H:%M:%S} ({offset})"


@st.dialog("Resultado de la predicción")
def show_prediction(result: dict) -> None:
    """Modal con el precio estimado y la fecha y hora de la predicción."""
    st.metric("Precio estimado de la vivienda", f"${result['prediccion']:,.2f}")
    st.caption(f"Predicción realizada el {format_timestamp(result['timestamp'])}, hora de Guatemala.")

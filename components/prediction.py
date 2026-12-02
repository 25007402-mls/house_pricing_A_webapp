"""Componentes de las pestañas de predicción: opciones y valores iniciales de las
variables del modelo, inputs, botón verde y modales con el resultado."""

from datetime import datetime

import pandas as pd
import streamlit as st

from core.features import FEATURES, NO_TIENE

MESES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]

GREEN = "#2E9E4F"
GREEN_DARK = "#23803F"


# --- Opciones y valores iniciales (salen de train.csv) ---------------------

def feature_range(name: str, df: pd.DataFrame) -> tuple[int, int]:
    """Mínimo y máximo de una variable continua."""
    return int(df[name].min()), int(df[name].max())


def feature_options(name: str, df: pd.DataFrame) -> list:
    """Opciones de una variable discreta o categórica (None = "No tiene")."""
    spec = FEATURES[name]
    col = df[name]
    leyenda = spec.get("leyenda")
    if leyenda:
        presentes = set(col.dropna().unique())
        options = [code for code in leyenda if code in presentes]
    else:
        options = list(range(int(col.min()), int(col.max()) + 1))
    if spec.get("no_tiene"):
        options = [None] + options
    return options


def feature_default(name: str, df: pd.DataFrame):
    """Valor de una vivienda típica: mediana (continuas) o valor más frecuente,
    incluido el vacío (None = "No tiene"), para las demás."""
    col = df[name]
    if FEATURES[name]["tipo"] == "continua":
        return int(col.median())
    moda = col.value_counts(dropna=False).idxmax()
    if pd.isna(moda):
        return None
    return int(moda) if FEATURES[name]["tipo"] == "discreta" else str(moda)


def format_option(name: str, value) -> str:
    """Texto que ve el usuario para un valor (leyenda en español)."""
    if value is None or value == NO_TIENE:
        return NO_TIENE
    leyenda = FEATURES[name].get("leyenda")
    return leyenda[value] if leyenda else str(value)


def help_text(name: str) -> str:
    return f"Variable del modelo: `{name}`"


# --- Input individual (pestaña Predecir Precio Una Casa) -------------------

def feature_input(name: str, df: pd.DataFrame):
    """Dibuja el input de una variable y devuelve su valor (None = "No tiene")."""
    spec = FEATURES[name]

    if spec["tipo"] == "continua":
        sin_valor = False
        if spec.get("no_tiene"):
            sin_valor = st.checkbox(f"{spec['label']}: {NO_TIENE.lower()}", key=f"{name}_no_tiene")
        min_value, max_value = feature_range(name, df)
        value = st.slider(
            spec["label"],
            min_value=min_value,
            max_value=max_value,
            value=feature_default(name, df),
            key=name,
            help=help_text(name),
            disabled=sin_valor,
        )
        return None if sin_valor else value

    options = feature_options(name, df)
    return st.selectbox(
        spec["label"],
        options,
        index=options.index(feature_default(name, df)),
        format_func=lambda value: format_option(name, value),
        key=name,
        help=help_text(name),
    )


# --- Botón verde y resultados ---------------------------------------------

def green_button_css(key: str) -> None:
    """Pinta de verde el botón con esa key."""
    st.markdown(
        f"""
<style>
.st-key-{key} button {{
    background-color: {GREEN};
    border-color: {GREEN};
    color: white;
}}
.st-key-{key} button:hover {{
    background-color: {GREEN_DARK};
    border-color: {GREEN_DARK};
    color: white;
}}
</style>
""",
        unsafe_allow_html=True,
    )


def format_timestamp(timestamp: str) -> str:
    """'2026-12-01T19:30:15.123456-06:00' → '1 de diciembre de 2026, 19:30:15 (UTC-06:00)'."""
    dt = datetime.fromisoformat(timestamp)
    offset = dt.strftime("%z")
    offset = f"UTC{offset[:3]}:{offset[3:]}" if offset else "hora local"
    return f"{dt.day} de {MESES[dt.month - 1]} de {dt.year}, {dt:%H:%M:%S} ({offset})"


def _show_result(result: dict) -> None:
    st.metric("Precio estimado de la vivienda", f"${result['prediccion']:,.2f}")
    st.caption(f"Predicción realizada el {format_timestamp(result['timestamp'])}, hora de Guatemala.")


@st.dialog("Resultado de la predicción")
def show_prediction(result: dict) -> None:
    """Modal con el precio estimado y la fecha y hora de la predicción."""
    _show_result(result)


@st.dialog("Resultado de las predicciones")
def show_predictions(results: list[dict]) -> None:
    """Modal con una predicción por casa, numeradas 1, 2, 3... en el orden de la tabla."""
    for i, result in enumerate(results, start=1):
        if i > 1:
            st.divider()
        st.subheader(f"Casa {i}")
        _show_result(result)

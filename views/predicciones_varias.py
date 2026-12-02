"""Pestaña Predecir Varias Casas: predicciones de SalePrice para varias viviendas
con POST /predict_multiple_rows del API house_pricing_A_api.

Las casas se editan en una tabla (una fila por casa, una columna por cada una de
las 30 variables del modelo). Los botones + y − agregan una casa típica al final
o quitan la última; "Predecir n casas" predice todas las filas de la tabla.
"""

import pandas as pd
import streamlit as st

from components.prediction import (
    feature_default,
    feature_options,
    feature_range,
    format_option,
    green_button_css,
    help_text,
    show_predictions,
)
from core.config import PREDICCIONES_VARIAS_SUBTITLE
from core.features import FEATURES, NO_TIENE, SECTIONS
from services.api import ApiError, predict_multiple_rows
from services.data import load_train

COLUMNS = [name for names in SECTIONS.values() for name in names]


def _table_value(name: str, value):
    """En la tabla, "No tiene" de las categóricas se guarda como texto (los
    dropdowns de la tabla no admiten None); en las continuas es la celda vacía."""
    if value is None and FEATURES[name]["tipo"] != "continua":
        return NO_TIENE
    return value


def _typical_house(df: pd.DataFrame) -> dict:
    return {name: _table_value(name, feature_default(name, df)) for name in COLUMNS}


def _column_config(df: pd.DataFrame) -> dict:
    config = {"_index": st.column_config.NumberColumn("Casa")}
    for name in COLUMNS:
        spec = FEATURES[name]
        if spec["tipo"] == "continua":
            min_value, max_value = feature_range(name, df)
            extra = " Vacío = no tiene." if spec.get("no_tiene") else ""
            config[name] = st.column_config.NumberColumn(
                spec["label"],
                help=f"{help_text(name)}. Entre {min_value:,} y {max_value:,}.{extra}",
                min_value=min_value,
                max_value=max_value,
                step=1,
                required=not spec.get("no_tiene", False),
            )
        else:
            options = [_table_value(name, op) for op in feature_options(name, df)]
            config[name] = st.column_config.SelectboxColumn(
                spec["label"],
                help=help_text(name),
                options=options,
                format_func=lambda value, name=name: format_option(name, value),
                required=True,
            )
    return config


def _to_api(row: pd.Series) -> dict:
    """Fila de la tabla → vivienda para el API (None = "No tiene")."""
    house = {}
    for name in COLUMNS:
        value = row[name]
        if value == NO_TIENE or pd.isna(value):
            house[name] = None
        elif FEATURES[name]["tipo"] == "categorica":
            house[name] = str(value)
        else:
            house[name] = int(round(float(value)))
    return house


def _set_rows(rows: pd.DataFrame) -> None:
    """Guarda las filas (numeradas 1, 2, 3...) y reinicia la tabla editable."""
    rows = rows.reset_index(drop=True)
    rows.index = rows.index + 1
    st.session_state.casas = rows
    st.session_state.casas_version += 1
    st.rerun()


def render() -> None:
    """Dibuja la pestaña Predecir Varias Casas."""
    st.title("Predecir Varias Casas")
    st.caption(PREDICCIONES_VARIAS_SUBTITLE)
    green_button_css("predecir_varias")

    df = load_train()
    if "casas" not in st.session_state:
        st.session_state.casas = pd.DataFrame([_typical_house(df)], index=[1])
        st.session_state.casas_version = 0

    casas = st.data_editor(
        st.session_state.casas,
        column_config=_column_config(df),
        column_order=COLUMNS,
        num_rows="fixed",
        key=f"tabla_casas_{st.session_state.casas_version}",
    )

    col_mas, col_menos, _ = st.columns([1, 1, 8])
    if col_mas.button("➕", key="agregar_casa", help="Agregar una casa (vivienda típica)", width="stretch"):
        _set_rows(pd.concat([casas, pd.DataFrame([_typical_house(df)])]))
    if col_menos.button(
        "➖", key="quitar_casa", help="Quitar la última casa", width="stretch", disabled=len(casas) <= 1
    ):
        _set_rows(casas.iloc[:-1])

    n = len(casas)
    etiqueta = f"Predecir {n} casa" if n == 1 else f"Predecir {n} casas"
    if st.button(etiqueta, key="predecir_varias", type="primary", width="stretch"):
        houses = [_to_api(row) for _, row in casas.iterrows()]
        try:
            with st.spinner("Calculando las predicciones..."):
                results = predict_multiple_rows(houses)
        except ApiError as exc:
            st.error(str(exc))
        else:
            show_predictions(results)

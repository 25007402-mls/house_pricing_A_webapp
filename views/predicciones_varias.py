"""Pestaña Predecir Varias Casas: predicciones de SalePrice para varias viviendas
con POST /predict_multiple_rows del API house_pricing_A_api. (Pendiente)"""

import streamlit as st

from core.config import EN_CONSTRUCCION


def render() -> None:
    """Dibuja la pestaña Predecir Varias Casas (en construcción)."""
    st.title("Predecir Varias Casas")
    st.info(EN_CONSTRUCCION)

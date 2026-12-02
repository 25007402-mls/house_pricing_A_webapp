"""Pestaña Predecir Precio Una Casa: predicción de SalePrice usando el API house_pricing_A_api.

Por ahora predice una vivienda (POST /predict_one_row) con las 30 variables del
modelo, que el usuario elige manualmente.
"""

import streamlit as st

from components.prediction import feature_input, show_prediction
from core.config import PREDICCIONES_SUBTITLE
from core.features import SECTIONS
from services.api import ApiError, predict_one_row
from services.data import load_train

# Botón "Predecir" en verde (se identifica por su key)
GREEN_BUTTON_CSS = """
<style>
.st-key-predecir button {
    background-color: #2E9E4F;
    border-color: #2E9E4F;
    color: white;
}
.st-key-predecir button:hover {
    background-color: #23803F;
    border-color: #23803F;
    color: white;
}
</style>
"""

COLUMNS_PER_ROW = 3


def render() -> None:
    """Dibuja la pestaña Predicciones."""
    st.title("Predecir Precio Una Casa")
    st.caption(PREDICCIONES_SUBTITLE)
    st.markdown(GREEN_BUTTON_CSS, unsafe_allow_html=True)

    df = load_train()
    house = {}
    for section, names in SECTIONS.items():
        # Expander: cada área se oculta o despliega con el triángulo
        with st.expander(f"**{section}**", expanded=True):
            cols = st.columns(COLUMNS_PER_ROW)
            for i, name in enumerate(names):
                with cols[i % COLUMNS_PER_ROW]:
                    house[name] = feature_input(name, df)

    if st.button("Predecir", key="predecir", type="primary", width="stretch"):
        try:
            with st.spinner("Calculando la predicción..."):
                result = predict_one_row(house)
        except ApiError as exc:
            st.error(str(exc))
        else:
            show_prediction(result)

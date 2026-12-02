"""Punto de entrada de la web app: menú lateral (radio en la barra lateral) que
selecciona la pestaña activa: Dashboard, Predecir Precio Una Casa,
Predecir Varias Casas o Usuario.

Se ejecuta con: python -m streamlit run app.py
"""

import streamlit as st

from components.menu import sidebar_menu
from core.config import APP_ICON, APP_TITLE
from views import dashboard, predicciones, predicciones_varias, usuario

st.set_page_config(page_title=APP_TITLE, page_icon=APP_ICON, layout="wide")

opcion = sidebar_menu()

if opcion == "Dashboard":
    dashboard.render()
elif opcion == "Predecir Precio Una Casa":
    predicciones.render()
elif opcion == "Predecir Varias Casas":
    predicciones_varias.render()
elif opcion == "Usuario":
    usuario.render()

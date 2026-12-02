"""Punto de entrada de la web app: menú lateral (radio en la barra lateral) que
selecciona la pestaña activa: Dashboard, Predicciones o Usuario.

Se ejecuta con: streamlit run app.py
"""

import streamlit as st

from core.config import APP_ICON, APP_TITLE, MENU_OPTIONS
from views import dashboard, predicciones, usuario

st.set_page_config(page_title=APP_TITLE, page_icon=APP_ICON, layout="wide")

st.sidebar.title(f"{APP_ICON} {APP_TITLE}")
opcion = st.sidebar.radio("Menú", MENU_OPTIONS)

if opcion == "Dashboard":
    dashboard.render()
elif opcion == "Predicciones":
    predicciones.render()
elif opcion == "Usuario":
    usuario.render()

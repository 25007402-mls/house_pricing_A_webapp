"""Pestaña Usuario: información general del usuario. (Pendiente)"""

import streamlit as st

from core.config import EN_CONSTRUCCION


def render() -> None:
    """Dibuja la pestaña Usuario (en construcción)."""
    st.title("Usuario")
    st.info(EN_CONSTRUCCION)

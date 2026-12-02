"""Menú lateral: st.sidebar.radio con estilo de tarjetas grandes e íconos."""

import streamlit as st

from core.config import APP_ICON, APP_SUBTITLE, APP_TITLE, MENU

COLOR = "#2E6DB4"
COLOR_DARK = "#1B4F8A"

# El CSS se limita al radio con key="menu" (Streamlit le pone la clase .st-key-menu).
MENU_CSS = f"""
<style>
section[data-testid="stSidebar"] {{
    width: 340px !important;
    min-width: 340px !important;
}}
.sidebar-brand {{
    font-size: 1.7rem;
    font-weight: 800;
    line-height: 1.2;
    color: {COLOR_DARK};
}}
.sidebar-subtitle {{
    color: #5B6B7F;
    font-size: 0.95rem;
    margin: 0.2rem 0 1rem 0;
}}
.st-key-menu [data-testid="stRadioGroup"] {{
    gap: 0.6rem;
}}
.st-key-menu [data-testid="stRadioGroup"] > div {{
    width: 100%;
}}
.st-key-menu [data-testid="stRadioOption"] {{
    width: 100%;
    padding: 0.85rem 1rem;
    border: 1px solid #D5DEEA;
    border-radius: 12px;
    background: #FFFFFF;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
    cursor: pointer;
    transition: all 0.15s ease-in-out;
}}
.st-key-menu [data-testid="stRadioOption"]:hover {{
    border-color: {COLOR};
    background: #EEF4FB;
    transform: translateX(4px);
}}
.st-key-menu [data-testid="stRadioOption"][data-selected="true"] {{
    background: linear-gradient(135deg, {COLOR}, {COLOR_DARK});
    border-color: {COLOR_DARK};
    box-shadow: 0 4px 10px rgba(27, 79, 138, 0.35);
}}
/* Oculta el círculo del radio: la tarjeta completa es la opción */
.st-key-menu [data-testid="stRadioOption"] > div > div:first-child {{
    display: none;
}}
.st-key-menu [data-testid="stRadioOption"] p {{
    font-size: 1.15rem;
    font-weight: 600;
    color: #1F2A37;
}}
.st-key-menu [data-testid="stRadioOption"][data-selected="true"] p {{
    color: #FFFFFF;
}}
</style>
"""


def sidebar_menu() -> str:
    """Dibuja el menú lateral y devuelve la opción elegida."""
    st.sidebar.markdown(MENU_CSS, unsafe_allow_html=True)
    st.sidebar.markdown(
        f'<div class="sidebar-brand">{APP_ICON} {APP_TITLE}</div>'
        f'<div class="sidebar-subtitle">{APP_SUBTITLE}</div>',
        unsafe_allow_html=True,
    )
    opcion = st.sidebar.radio(
        "Menú",
        list(MENU),
        format_func=lambda op: f"{MENU[op]}  {op}",
        key="menu",
        label_visibility="collapsed",
        width="stretch",
    )
    st.sidebar.divider()
    return opcion

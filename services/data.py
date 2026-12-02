"""Carga de los datos de entrenamiento (data/train.csv) con caché de Streamlit."""

import pandas as pd
import streamlit as st

from core.config import NEIGHBORHOOD_NAMES, TRAIN_PATH


@st.cache_data
def load_train() -> pd.DataFrame:
    """Lee train.csv y agrega columnas derivadas para el Dashboard."""
    df = pd.read_csv(TRAIN_PATH)
    df["Barrio"] = df["Neighborhood"].map(NEIGHBORHOOD_NAMES).fillna(df["Neighborhood"])
    df["PrecioPorPie2"] = df["SalePrice"] / df["GrLivArea"]
    df["DecadaConstruccion"] = (df["YearBuilt"] // 10) * 10
    return df

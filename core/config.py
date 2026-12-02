"""Configuración de la web app: rutas de los datos, URL del API y textos."""

from pathlib import Path

# Rutas (relativas a la raíz del proyecto, no absolutas)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
TRAIN_PATH = DATA_DIR / "train.csv"

# API de predicción (pestaña Predicciones, pendiente)
API_URL = "http://127.0.0.1:8000"

# Textos de la app
APP_TITLE = "House Pricing A"
APP_ICON = "🏠"
MENU_OPTIONS = ["Dashboard", "Predicciones", "Usuario"]
DASHBOARD_TITLE = "Dashboard del mercado de viviendas"
DASHBOARD_SUBTITLE = (
    "Análisis de las 1,460 ventas de viviendas en Ames, Iowa (2006-2010) "
    "usadas para entrenar el modelo de precios."
)
EN_CONSTRUCCION = "Esta pestaña está en construcción."

# Nombres completos de los barrios (códigos de Neighborhood, según data_description.txt)
NEIGHBORHOOD_NAMES = {
    "Blmngtn": "Bloomington Heights",
    "Blueste": "Bluestem",
    "BrDale": "Briardale",
    "BrkSide": "Brookside",
    "ClearCr": "Clear Creek",
    "CollgCr": "College Creek",
    "Crawfor": "Crawford",
    "Edwards": "Edwards",
    "Gilbert": "Gilbert",
    "IDOTRR": "Iowa DOT and Rail Road",
    "MeadowV": "Meadow Village",
    "Mitchel": "Mitchell",
    "NAmes": "North Ames",
    "NoRidge": "Northridge",
    "NPkVill": "Northpark Villa",
    "NridgHt": "Northridge Heights",
    "NWAmes": "Northwest Ames",
    "OldTown": "Old Town",
    "SWISU": "South & West of Iowa State University",
    "Sawyer": "Sawyer",
    "SawyerW": "Sawyer West",
    "Somerst": "Somerset",
    "StoneBr": "Stone Brook",
    "Timber": "Timberland",
    "Veenker": "Veenker",
}

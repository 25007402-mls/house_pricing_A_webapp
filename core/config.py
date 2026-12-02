"""Configuración de la web app: rutas de los datos, URL del API y textos."""

from pathlib import Path

# Rutas (relativas a la raíz del proyecto, no absolutas)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
TRAIN_PATH = DATA_DIR / "train.csv"

# API de predicción (pestaña Predicciones), levantado en ../house_pricing_A_api
API_URL = "http://127.0.0.1:8000"
API_TIMEOUT = 10  # segundos

# Textos de la app
APP_TITLE = "House Pricing A"
APP_ICON = "🏠"
APP_SUBTITLE = "Precios de viviendas en Ames, Iowa"
# Opciones del menú lateral: nombre → ícono
MENU = {
    "Dashboard": "📊",
    "Predecir Precio Una Casa": "🏡",
    "Predecir Varias Casas": "🏘️",
    "Usuario": "👤",
}
DASHBOARD_TITLE = "Dashboard del mercado de viviendas"
DASHBOARD_SUBTITLE = (
    "Análisis de las 1,460 ventas de viviendas en Ames, Iowa (2006-2010) "
    "usadas para entrenar el modelo de precios."
)
PREDICCIONES_SUBTITLE = (
    "Elige las características de la vivienda y presiona «Predecir» para estimar "
    "su precio de venta con el modelo. Los valores iniciales corresponden a una "
    "vivienda típica de los datos de entrenamiento."
)
PREDICCIONES_VARIAS_SUBTITLE = (
    "Cada fila de la tabla es una casa. Haz doble clic en una celda para cambiar "
    "su valor, usa ➕ y ➖ para agregar o quitar casas y presiona «Predecir» para "
    "estimar el precio de todas. Las casas nuevas inician como una vivienda típica."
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

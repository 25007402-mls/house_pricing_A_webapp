"""Las 30 variables que usa el modelo (MODEL_FEATURES de house_pricing_A) y cómo
se piden en la pestaña Predicciones.

Tipos (misma clasificación que el notebook de preprocesamiento del modelo):
- "continua":   slider.
- "discreta":   dropdown (con leyenda cuando data_description.txt la define).
- "categorica": dropdown con leyenda.

`no_tiene=True` agrega la opción "No tiene", que se envía al API como null
(en train.csv el vacío significa que la casa no tiene sótano, garaje, etc.).
Los rangos, las opciones y los valores iniciales salen de data/train.csv.
"""

from core.config import NEIGHBORHOOD_NAMES

NO_TIENE = "No tiene"

QUALITY = {
    "Ex": "Excelente",
    "Gd": "Buena",
    "TA": "Típica / promedio",
    "Fa": "Regular",
    "Po": "Mala",
}

OVERALL_SCALE = {
    10: "10 - Muy excelente",
    9: "9 - Excelente",
    8: "8 - Muy buena",
    7: "7 - Buena",
    6: "6 - Sobre el promedio",
    5: "5 - Promedio",
    4: "4 - Bajo el promedio",
    3: "3 - Regular",
    2: "2 - Mala",
    1: "1 - Muy mala",
}

MS_SUBCLASS = {
    20: "1 piso, 1946 o más nueva",
    30: "1 piso, 1945 o más antigua",
    40: "1 piso con ático terminado",
    45: "1½ pisos, segundo piso sin terminar",
    50: "1½ pisos, segundo piso terminado",
    60: "2 pisos, 1946 o más nueva",
    70: "2 pisos, 1945 o más antigua",
    75: "2½ pisos",
    80: "Niveles divididos (split level)",
    85: "Entrada dividida (split foyer)",
    90: "Dúplex",
    120: "1 piso en urbanización planificada (PUD)",
    160: "2 pisos en urbanización planificada (PUD)",
    180: "Multinivel en urbanización planificada (PUD)",
    190: "Conversión para 2 familias",
}

FEATURES = {
    # Ubicación y tipo
    "Neighborhood": {"label": "Barrio", "tipo": "categorica", "leyenda": NEIGHBORHOOD_NAMES},
    "MSSubClass": {"label": "Tipo de vivienda", "tipo": "discreta", "leyenda": MS_SUBCLASS},
    # Calidad y condición
    "OverallQual": {"label": "Calidad general", "tipo": "discreta", "leyenda": OVERALL_SCALE},
    "OverallCond": {"label": "Condición general", "tipo": "discreta", "leyenda": OVERALL_SCALE},
    "ExterQual": {"label": "Calidad del exterior", "tipo": "categorica", "leyenda": QUALITY},
    "KitchenQual": {"label": "Calidad de la cocina", "tipo": "categorica", "leyenda": QUALITY},
    "HeatingQC": {"label": "Calidad de la calefacción", "tipo": "categorica", "leyenda": QUALITY},
    # Construcción
    "YearBuilt": {"label": "Año de construcción", "tipo": "continua"},
    "YearRemodAdd": {"label": "Año de remodelación", "tipo": "continua"},
    "Foundation": {
        "label": "Cimientos",
        "tipo": "categorica",
        "leyenda": {
            "PConc": "Concreto vertido",
            "CBlock": "Bloque de concreto",
            "BrkTil": "Ladrillo y teja",
            "Slab": "Losa",
            "Stone": "Piedra",
            "Wood": "Madera",
        },
    },
    "MasVnrArea": {"label": "Área de revestimiento de mampostería (pie²)", "tipo": "continua"},
    # Terreno y áreas
    "LotFrontage": {"label": "Frente a la calle (pies)", "tipo": "continua", "no_tiene": True},
    "GrLivArea": {"label": "Área habitable sobre el suelo (pie²)", "tipo": "continua"},
    "1stFlrSF": {"label": "Área del primer piso (pie²)", "tipo": "continua"},
    # Habitaciones y baños
    "TotRmsAbvGrd": {"label": "Habitaciones sobre el suelo (sin baños)", "tipo": "discreta"},
    "BedroomAbvGr": {"label": "Dormitorios sobre el suelo", "tipo": "discreta"},
    "FullBath": {"label": "Baños completos", "tipo": "discreta"},
    "HalfBath": {"label": "Medios baños", "tipo": "discreta"},
    "BsmtFullBath": {"label": "Baños completos en el sótano", "tipo": "discreta"},
    # Sótano
    "TotalBsmtSF": {"label": "Área total del sótano (pie²)", "tipo": "continua"},
    "BsmtQual": {
        "label": "Altura del sótano",
        "tipo": "categorica",
        "no_tiene": True,
        "leyenda": {
            "Ex": "Excelente (100+ pulgadas)",
            "Gd": "Buena (90-99 pulgadas)",
            "TA": "Típica (80-89 pulgadas)",
            "Fa": "Regular (70-79 pulgadas)",
            "Po": "Mala (<70 pulgadas)",
        },
    },
    "BsmtFinType1": {
        "label": "Acabado del sótano",
        "tipo": "categorica",
        "no_tiene": True,
        "leyenda": {
            "GLQ": "Habitable, buena calidad",
            "ALQ": "Habitable, calidad promedio",
            "BLQ": "Habitable, bajo el promedio",
            "Rec": "Sala recreativa promedio",
            "LwQ": "Baja calidad",
            "Unf": "Sin terminar",
        },
    },
    "BsmtFinSF1": {"label": "Área terminada del sótano (pie²)", "tipo": "continua"},
    # Garaje
    "GarageType": {
        "label": "Tipo de garaje",
        "tipo": "categorica",
        "no_tiene": True,
        "leyenda": {
            "Attchd": "Adjunto a la casa",
            "Detchd": "Separado de la casa",
            "BuiltIn": "Integrado a la casa",
            "Basment": "En el sótano",
            "CarPort": "Cochera abierta (carport)",
            "2Types": "Más de un tipo",
        },
    },
    "GarageFinish": {
        "label": "Acabado del garaje",
        "tipo": "categorica",
        "no_tiene": True,
        "leyenda": {"Fin": "Terminado", "RFn": "Semiterminado", "Unf": "Sin terminar"},
    },
    "GarageCars": {"label": "Capacidad del garaje (carros)", "tipo": "discreta"},
    "GarageArea": {"label": "Área del garaje (pie²)", "tipo": "continua"},
    "GarageYrBlt": {"label": "Año de construcción del garaje", "tipo": "continua", "no_tiene": True},
    # Chimeneas
    "Fireplaces": {"label": "Chimeneas", "tipo": "discreta"},
    "FireplaceQu": {"label": "Calidad de la chimenea", "tipo": "categorica", "no_tiene": True, "leyenda": QUALITY},
}

SECTIONS = {
    "Ubicación y tipo": ["Neighborhood", "MSSubClass"],
    "Calidad y condición": ["OverallQual", "OverallCond", "ExterQual", "KitchenQual", "HeatingQC"],
    "Construcción": ["YearBuilt", "YearRemodAdd", "Foundation", "MasVnrArea"],
    "Terreno y áreas": ["LotFrontage", "GrLivArea", "1stFlrSF"],
    "Habitaciones y baños": ["TotRmsAbvGrd", "BedroomAbvGr", "FullBath", "HalfBath", "BsmtFullBath"],
    "Sótano": ["TotalBsmtSF", "BsmtQual", "BsmtFinType1", "BsmtFinSF1"],
    "Garaje": ["GarageType", "GarageFinish", "GarageCars", "GarageArea", "GarageYrBlt"],
    "Chimeneas": ["Fireplaces", "FireplaceQu"],
}

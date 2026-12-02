# house_pricing_A_webapp

Web app en Streamlit para análisis y visualización de los datos de entrenamiento
del modelo de precios de casas (Kaggle House Prices), pensada para dar una
perspectiva analítica al equipo de negocio.

Forma parte de tres proyectos:

- [house_pricing_A](https://github.com/25007402-mls/house_pricing_A): entrenamiento del modelo.
- [house_pricing_A_api](https://github.com/25007402-mls/house_pricing_A_api): API FastAPI que sirve las predicciones.
- **house_pricing_A_webapp** (este repo): web app para el equipo de negocio.

## Pestañas

| Pestaña | Contenido | Estado |
|---|---|---|
| Dashboard | Analítica de los datos de entrenamiento | En desarrollo |
| Predicciones | Predicciones de `SalePrice` usando el API | Pendiente |
| Usuario | Información general del usuario | Pendiente |

## Estructura

```
house_pricing_A_webapp/
├── app.py                  # Entrada: radio en la barra lateral que elige la pestaña activa
├── views/
│   ├── dashboard.py        # Pestaña Dashboard    → SE TRABAJA PRIMERO
│   ├── predicciones.py     # Pestaña Predicciones → pendiente (solo en el menú)
│   └── usuario.py          # Pestaña Usuario      → pendiente (solo en el menú)
├── services/
│   ├── data.py             # Carga de data/train.csv (usar @st.cache_data)
│   └── api.py              # Cliente del API de predicción (pendiente)
├── core/config.py          # Rutas de los datos, URL del API y textos
├── components/             # Gráficas, KPIs y filtros reutilizables
├── data/
│   ├── train.csv           # Copia de ../house_pricing_A/data/raw/train.csv (1460 filas, 81 columnas)
│   └── data_description.txt# Significado de cada columna y de sus códigos (Kaggle)
├── requirements.txt        # streamlit, pandas, requests (sin versiones aún)
├── .gitignore
├── CLAUDE.md
└── README.md
```

## Ejecución

Pendiente: la app todavía no tiene código. Cuando lo tenga:

```bash
conda activate env_house_pricing_a
pip install -r requirements.txt
streamlit run app.py
```

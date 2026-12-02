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
| Dashboard | KPIs, filtros y gráficas de los datos de entrenamiento | Listo |
| Predicciones | Predicciones de `SalePrice` usando el API | Pendiente |
| Usuario | Información general del usuario | Pendiente |

## Estructura

```
house_pricing_A_webapp/
├── app.py                  # Entrada: radio en la barra lateral que elige la pestaña activa
├── views/
│   ├── dashboard.py        # Pestaña Dashboard: KPIs + gráficas sobre los datos filtrados
│   ├── predicciones.py     # Pestaña Predicciones (en construcción)
│   └── usuario.py          # Pestaña Usuario (en construcción)
├── services/
│   ├── data.py             # Carga de data/train.csv con @st.cache_data y columnas derivadas
│   └── api.py              # Cliente del API de predicción (pendiente)
├── core/config.py          # Rutas, URL del API, textos y nombres de los barrios
├── components/
│   ├── filters.py          # Filtros de la barra lateral (barrio, precio, calidad, año)
│   ├── kpis.py             # Tarjetas de KPIs
│   └── charts.py           # Gráficas Plotly
├── data/
│   ├── train.csv           # Copia de ../house_pricing_A/data/raw/train.csv (1460 filas, 81 columnas)
│   └── data_description.txt# Significado de cada columna y de sus códigos (Kaggle)
├── requirements.txt
├── .gitignore
├── CLAUDE.md
└── README.md
```

## Dashboard

- **Filtros** (barra lateral): barrio, rango de precio, calidad general (1-10) y año de construcción.
- **KPIs**: nº de viviendas, precio mediano y promedio, precio mediano por pie² y rango de precios.
- **Gráficas** (Plotly): distribución del precio, precio según calidad, precio vs área habitable,
  precio mediano por década de construcción y precio mediano por barrio.

## Ejecución

Desde la raíz del repo, en Anaconda Prompt:

```bash
conda activate env_house_pricing_a
pip install -r requirements.txt
python -m streamlit run app.py
```

Se usa `python -m streamlit` en lugar de `streamlit` porque en Windows con
Smart App Control el ejecutable `streamlit.exe` puede quedar bloqueado.

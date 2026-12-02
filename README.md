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
| Predecir Precio Una Casa | Predicción de `SalePrice` de una vivienda usando el API | Listo |
| Predecir Varias Casas | Predicción de varias viviendas editadas en una tabla | Listo |
| Usuario | Información general del usuario | Pendiente |

## Estructura

```
house_pricing_A_webapp/
├── app.py                  # Entrada: radio en la barra lateral que elige la pestaña activa
├── views/
│   ├── dashboard.py        # Pestaña Dashboard: KPIs + gráficas sobre los datos filtrados
│   ├── predicciones.py     # Pestaña Predecir Precio Una Casa: formulario de 30 variables + botón Predecir
│   ├── predicciones_varias.py # Pestaña Predecir Varias Casas: tabla editable + botones ➕/➖ + Predecir
│   └── usuario.py          # Pestaña Usuario (en construcción)
├── services/
│   ├── data.py             # Carga de data/train.csv con @st.cache_data y columnas derivadas
│   └── api.py              # Cliente del API (POST /predict_one_row y /predict_multiple_rows)
├── core/
│   ├── config.py           # Rutas, URL del API, textos y nombres de los barrios
│   └── features.py         # Las 30 variables del modelo: etiqueta, tipo de input y leyenda
├── components/
│   ├── menu.py             # Menú lateral: radio con estilo de tarjetas e íconos
│   ├── filters.py          # Filtros de la barra lateral (barrio, precio, calidad, año)
│   ├── kpis.py             # Tarjetas de KPIs
│   ├── charts.py           # Gráficas Plotly
│   └── prediction.py       # Inputs de las variables y modal con el resultado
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

## Predecir Precio Una Casa

Formulario con las **30 variables que usa el modelo**, agrupadas por secciones
(ubicación, calidad, construcción, áreas, habitaciones, sótano, garaje y chimeneas)
que se ocultan o despliegan con el triángulo de cada sección:

- **Sliders** para las 10 variables continuas (áreas y años).
- **Dropdowns** para las discretas y categóricas, con su leyenda en español
  (según `data_description.txt`).
- La opción **"No tiene"** (sótano, garaje, chimenea, frente a la calle) se envía
  al API como `null`, igual que el vacío en los datos de entrenamiento.
- Los valores iniciales son los de una vivienda típica de `train.csv`
  (mediana o valor más frecuente).

El botón verde **Predecir** llama a `POST /predict_one_row` y muestra en un modal
el precio estimado y la fecha y hora de la predicción.

Requiere el API levantado en `http://127.0.0.1:8000` (URL en `core/config.py`).
En otra ventana de Anaconda Prompt, desde `../house_pricing_A_api`:

```bash
conda activate env_house_pricing_a
uvicorn app.main:app --reload
```

## Predecir Varias Casas

Tabla editable (`st.data_editor`) con una fila por casa y una columna por cada
una de las 30 variables (doble clic en una celda para cambiarla):

- Dropdowns con leyenda para las discretas y categóricas; celdas numéricas con
  mínimo y máximo para las continuas (vacío = "No tiene" en frente a la calle y
  año del garaje).
- **➕** agrega una casa típica al final y **➖** quita la última (mínimo una).
- El botón verde **Predecir n casas** envía todas las filas a
  `POST /predict_multiple_rows` y muestra en un modal Casa 1, Casa 2, ... (en el
  orden de la tabla) con su precio estimado y la fecha y hora, separadas por una línea.

## Ejecución

Desde la raíz del repo, en Anaconda Prompt:

```bash
conda activate env_house_pricing_a
pip install -r requirements.txt
python -m streamlit run app.py
```

Se usa `python -m streamlit` en lugar de `streamlit` porque en Windows con
Smart App Control el ejecutable `streamlit.exe` puede quedar bloqueado.

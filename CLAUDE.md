# CLAUDE.md — house_pricing_A_webapp

Contexto para sesiones de Claude Code que trabajen en esta carpeta.

## Qué es

Web app en **Streamlit** para análisis y visualización de los datos de
entrenamiento del modelo de precios de casas (Kaggle House Prices). Objetivo:
dar una **perspectiva analítica al equipo de negocio** (público no técnico).

Es el tercero de tres proyectos hermanos, en la misma carpeta padre:

| Carpeta | Qué es | GitHub |
|---|---|---|
| `../house_pricing_A` | Entrenamiento del modelo (notebooks, MLflow) | https://github.com/25007402-mls/house_pricing_A |
| `../house_pricing_A_api` | API FastAPI de predicción | https://github.com/25007402-mls/house_pricing_A_api |
| `house_pricing_A_webapp` (esta) | Web app Streamlit | https://github.com/25007402-mls/house_pricing_A_webapp |

- **Repositorio git independiente** con remoto `origin` en GitHub (rama base
  `main`). No hacer push sin que el usuario lo pida.
- Es un proyecto de clase: el usuario replica los pasos de su maestro. Antes de
  agregar extras (Dockerfile, tests, entorno nuevo, CI) **preguntar**.

## Estado actual

- **Dashboard terminado** (en `main`): menú en `app.py`, filtros, KPIs y
  gráficas Plotly (ver README).
- **Predicciones de una vivienda** (rama `feature/predict-one-row`): formulario
  con las 30 variables (`core/features.py`), botón verde "Predecir" →
  `POST /predict_one_row` (`services/api.py`) → modal con precio y timestamp.
- Menú (`components/menu.py`): `st.sidebar.radio` con CSS (tarjetas grandes,
  íconos, opción activa resaltada) y 4 opciones: Dashboard, Predecir Precio Una
  Casa, Predecir Varias Casas y Usuario. Las secciones del formulario son
  `st.expander`.
- **Predecir Varias Casas** (`views/predicciones_varias.py`): `st.data_editor`
  con las 30 variables (filas en `st.session_state.casas`; la key de la tabla
  cambia al agregar/quitar filas), botones ➕/➖ (casa típica al final / quitar la
  última), botón verde "Predecir n casas" → `POST /predict_multiple_rows` →
  modal con Casa 1, 2, ... (no el uuid), precio y timestamp. En la tabla, el
  "No tiene" de las categóricas se guarda como el texto "No tiene" y se envía null.
- Usuario muestra "en construcción".

```
house_pricing_A_webapp/
├── app.py                  # Entrada: radio en la barra lateral que elige la pestaña activa
├── views/
│   ├── dashboard.py        # Pestaña Dashboard    → SE TRABAJA PRIMERO
│   ├── predicciones.py     # Pestaña Predicciones → una vivienda lista
│   └── usuario.py          # Pestaña Usuario      → pendiente (solo en el menú)
├── services/
│   ├── data.py             # Carga de data/train.csv (usar @st.cache_data)
│   └── api.py              # Cliente del API (predict_one_row)
├── core/config.py          # Rutas de los datos, URL del API y textos
├── core/features.py        # Las 30 variables: etiqueta, tipo de input, leyenda
├── components/             # Gráficas, KPIs y filtros reutilizables
├── data/
│   ├── train.csv           # Copia de ../house_pricing_A/data/raw/train.csv (1460 filas, 81 columnas)
│   └── data_description.txt# Significado de cada columna y de sus códigos (Kaggle)
├── requirements.txt        # streamlit, pandas, requests (sin versiones aún)
├── .gitignore
├── CLAUDE.md
└── README.md
```

## Decisiones ya tomadas por el usuario

- **Estructura igual a la del maestro** (`views/`, `services/`, `core/`, `components/`).
- **Menú lateral** con un `st.sidebar.radio`, como el maestro (con estilo CSS,
  sin librerías de menús): según la opción elegida, `app.py` llama a la función
  que dibuja la pestaña en `views/`.
- **3 pestañas en el menú desde el inicio**: Dashboard, Predicciones y Usuario.
  Por ahora **solo se desarrolla Dashboard**; las otras dos muestran un aviso
  de "en construcción".
- **Datos**: copia de `train.csv` dentro de `data/` (el repo funciona solo y se
  puede empaquetar en Docker). Leerlo con ruta relativa al proyecto, no absoluta.
- **Entorno**: `env_house_pricing_a` (Python 3.11, el mismo del API), con
  streamlit 1.68.0, pandas 3.1.0, requests 2.34.2 y plotly 7.2.0 (fijadas en
  `requirements.txt`).
- **Gráficas con Plotly**. Dashboard: filtros (barrio, precio, OverallQual,
  YearBuilt), KPIs (viviendas, precio mediano/promedio, precio por pie², rango)
  y gráficas (histograma de precio, boxplot por calidad, precio vs GrLivArea,
  precio por década, precio por barrio). Barrios con su nombre completo.
- Se ejecuta con: `python -m streamlit run app.py` desde la raíz del repo.
  `streamlit run app.py` falla porque Smart App Control bloquea `streamlit.exe`
  ("blocked by your organization's Device Guard policy").

## Pendiente de decidir (preguntar al usuario)

- Pestaña Predicciones: consume el API local `http://127.0.0.1:8000` (puerto
  8000 elegido por el usuario; el maestro usa 3000), que se levanta en `../house_pricing_A_api` con
  `uvicorn app.main:app --reload`. Endpoints disponibles:
  - `POST /predict_one_row`: body = un objeto con columnas crudas de test.csv
    (nombres originales, p. ej. `"1stFlrSF"`; todas opcionales; llaves
    desconocidas → 422). Respuesta `{"prediccion": float, "timestamp": str}`.
  - `POST /predict_multiple_rows`: body = arreglo de esos objetos (mínimo 1).
    Respuesta `[{"uuid", "prediccion", "timestamp"}]` en el mismo orden.
  - El timestamp va en hora de Guatemala (`-06:00`).
  - Cliente con `requests` en `services/api.py`; URL en `core/config.py`.
  - Decisiones del formulario: sliders para continuas, dropdowns para discretas
    y categóricas (clasificación del notebook de preprocesamiento); opción
    "No tiene" → null (el modelo imputa con mediana/moda, igual que al entrenar);
    valores iniciales = vivienda típica de train.csv.
- Pestaña Usuario: qué información mostrar y de dónde sale.

## Datos (para el Dashboard)

- `train.csv`: 1460 viviendas de Ames, Iowa; 79 variables + `Id` + `SalePrice`
  (objetivo, en dólares). Nulos frecuentes en PoolQC, MiscFeature, Alley, Fence,
  FireplaceQu, LotFrontage; en muchas categóricas `NA` significa "no tiene" (ver
  `data_description.txt`).
- El modelo usa 30 variables (`MODEL_FEATURES` en `../house_pricing_A/pipeline_config.yaml`),
  útiles para priorizar qué mostrar: GrLivArea, GarageArea, TotalBsmtSF, 1stFlrSF,
  YearBuilt, YearRemodAdd, GarageYrBlt, MasVnrArea, BsmtFinSF1, LotFrontage,
  OverallQual, GarageCars, FullBath, TotRmsAbvGrd, MSSubClass, Fireplaces,
  OverallCond, HalfBath, BedroomAbvGr, BsmtFullBath, Neighborhood, ExterQual,
  BsmtQual, KitchenQual, GarageFinish, FireplaceQu, Foundation, GarageType,
  BsmtFinType1, HeatingQC.
- El modelo champion (GradientBoosting) tiene RMSE de validación ≈ $27,093.

## Reglas de trabajo del usuario

- Responder en **español**; texto claro y profesional.
- No asumir decisiones metodológicas o de diseño: **preguntar**.
- Todo desarrollo nuevo en una **rama aparte** (`feature/...`). Al terminar:
  commit, push de la rama y **Pull Request** hacia `main` (como hace el maestro);
  no hacer merge local a `main`. No hay `gh`: pasar al usuario el enlace
  `https://github.com/<cuenta>/house_pricing_A_webapp/compare/main...<rama>`
  con título y descripción sugeridos. No hacer push sin confirmación.
- Si se instala una librería nueva, agregarla a `requirements.txt`.
- No incluir rutas absolutas locales en archivos versionados.

## Peculiaridades del entorno (Windows)

- Conda con **OpenBLAS** (`libblas=*=*openblas`); MKL tumbaba el kernel.
- **Smart App Control** está activo y a veces bloquea DLLs/.pyd la primera vez
  ("An Application Control policy has blocked this file"): reintentar funciona.
  No cambiar la configuración de seguridad.
- `python` no está en el PATH del shell de Claude: usar el `python.exe` del
  entorno conda `env_house_pricing_a` directamente.
- La ruta del proyecto tiene espacios y "Ñ" (`MAES BI\AÑO 2\...`): siempre entre comillas.
- El usuario levanta los servicios desde **Anaconda Prompt**.
- Docker Desktop está instalado y funcionando.

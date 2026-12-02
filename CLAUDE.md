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
| `house_pricing_A_webapp` (esta) | Web app Streamlit | todavía **no** existe |

- **Repositorio git independiente** (rama `main`, solo local). No crear el repo
  en GitHub ni hacer push sin que el usuario lo pida.
- Es un proyecto de clase: el usuario replica los pasos de su maestro. Antes de
  agregar extras (Dockerfile, tests, entorno nuevo, CI) **preguntar**.

## Estado actual

Solo existe la **estructura**: cada `.py` tiene únicamente un docstring con su
propósito; no hay código. `data/` ya tiene los datos.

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

## Decisiones ya tomadas por el usuario

- **Estructura igual a la del maestro** (`views/`, `services/`, `core/`, `components/`).
- **Menú lateral** con un `st.sidebar.radio` en `app.py`, como el maestro: según
  la opción elegida, `app.py` llama a la función que dibuja la pestaña en `views/`.
- **3 pestañas en el menú desde el inicio**: Dashboard, Predicciones y Usuario.
  Por ahora **solo se desarrolla Dashboard**; las otras dos muestran un aviso
  de "en construcción".
- **Datos**: copia de `train.csv` dentro de `data/` (el repo funciona solo y se
  puede empaquetar en Docker). Leerlo con ruta relativa al proyecto, no absoluta.
- **Entorno**: `env_house_pricing_a` (Python 3.11, el mismo del API). Ya tiene
  pandas 3.1.0 y numpy; **falta instalar streamlit y requests**. Al instalarlos,
  fijar sus versiones en `requirements.txt` (pandas en 3.1.0, como el API).
- Se ejecuta con: `streamlit run app.py` desde la raíz del repo.

## Pendiente de decidir (preguntar al usuario)

- Qué analítica mostrar en el Dashboard (KPIs, gráficas, filtros).
- Librería de gráficas: las nativas de Streamlit, Plotly, Altair u otra.
- Pestaña Predicciones (más adelante): consumirá el API local
  `http://127.0.0.1:8000`, que se levanta en `../house_pricing_A_api` con
  `uvicorn app.main:app --reload`. Endpoints disponibles:
  - `POST /predict_one_row`: body = un objeto con columnas crudas de test.csv
    (nombres originales, p. ej. `"1stFlrSF"`; todas opcionales; llaves
    desconocidas → 422). Respuesta `{"prediccion": float, "timestamp": str}`.
  - `POST /predict_multiple_rows`: body = arreglo de esos objetos (mínimo 1).
    Respuesta `[{"uuid", "prediccion", "timestamp"}]` en el mismo orden.
  - El timestamp va en hora de Guatemala (`-06:00`).
  - El cliente usará `requests` (ya listado en requirements) desde `services/api.py`;
    la URL del API va en `core/config.py`.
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

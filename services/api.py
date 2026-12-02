"""Cliente del API de predicción house_pricing_A_api (/predict_one_row, /predict_multiple_rows)."""

import requests

from core.config import API_TIMEOUT, API_URL


class ApiError(Exception):
    """Error al llamar al API, con un mensaje legible para el usuario."""


def predict_one_row(house: dict) -> dict:
    """Envía una vivienda a POST /predict_one_row.

    `house` usa los nombres originales de las columnas (p. ej. "1stFlrSF").
    Devuelve {"prediccion": float, "timestamp": str}.
    """
    url = f"{API_URL}/predict_one_row"
    try:
        response = requests.post(url, json=house, timeout=API_TIMEOUT)
    except requests.ConnectionError as exc:
        raise ApiError(
            f"No se pudo conectar con el API en {API_URL}. "
            "Verifica que esté levantado (uvicorn app.main:app --reload)."
        ) from exc
    except requests.Timeout as exc:
        raise ApiError(f"El API no respondió en {API_TIMEOUT} segundos.") from exc

    if response.status_code != 200:
        raise ApiError(f"El API respondió con error {response.status_code}: {response.text}")
    return response.json()

import requests


BASE_URL = "http://127.0.0.1:8000"


def forecast(data: dict) -> dict:
    """
    Send a forecasting request to the backend API.
    """

    response = requests.post(
        f"{BASE_URL}/forecast/",
        json=data,
        timeout=30,
    )

    response.raise_for_status()

    return response.json()


def recommend(data: dict) -> dict:
    """
    Send a recommendation request to the backend API.
    """

    response = requests.post(
        f"{BASE_URL}/recommendation/",
        json=data,
        timeout=30,
    )

    response.raise_for_status()

    return response.json()
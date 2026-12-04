import os
import requests
from dotenv import load_dotenv


load_dotenv()
API_KEY = os.getenv("ORS_API_KEY")


def geocode(address: str) -> tuple[float, float]:
    if not API_KEY:
        raise ValueError("No se encontraron las key en el .env")
    url = "https://api.heigit.org/pelias/v1/search"

    params = {
        "api_key": API_KEY,
        "text": address,
        "size": 1,
        "boundary.country": "MEX",
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    features = data.get("features", [])
    if not features:
        raise ValueError(f"No se encontraron coordenadas para {address}")

    lon, lat = features[0]["geometry"]["coordinates"]
    return(lat, lon)





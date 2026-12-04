import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("ORS_API_KEY")


def get_route(
    origin_coords: tuple[float, float],
    destination_coords: tuple[float, float]
)-> tuple[list[tuple[float, float]], float, float]:
    if not API_KEY:
        raise ValueError("No se encontro la API_KEY en el archivo .env")
    url = "https://api.heigit.org/openrouteservice/v2/directions/driving-car"

    params = {
        "api_key": API_KEY,
        "start" : f"{origin_coords[1]}, {origin_coords[0]}",
        "end": f"{destination_coords[1]}, {destination_coords[0]}",
    }


    response = requests.get(url, params= params, timeout=15)
    response.raise_for_status()
    data = response.json()

    features = data.get("features", [])

    if not features:
        raise ValueError("No se pudo calcular la lista de puntos necesaria para la ruta")

    feature = features[0]

    raw_coords = feature["geometry"]["coordinates"]
    geometry = [(lat, lon) for lon, lat in raw_coords]

    summary = feature["properties"]["summary"]
    distance_km = round(summary["distance"]/1000, 2)
    duration_min = round(summary["duration"]/60,1)
    return geometry, distance_km, duration_min
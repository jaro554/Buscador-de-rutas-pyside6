from dataclasses import dataclass

@dataclass
class Route:
    origin_address: str
    destination_address: str
    origin_coords: tuple[float, float]       # (latitud, longitud)
    destination_coords: tuple[float, float]  # (latitud, longitud)
    geometry: list[tuple[float, float]]      # Lista de puntos [(lat, lon), ...] para dibujar la línea
    distance_km: float
    duration_min: float
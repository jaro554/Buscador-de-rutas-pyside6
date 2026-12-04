from pathlib import Path
import folium
from models.route import Route

def generate_map(route: Route, output_path: str = "route_map.html") -> str:
    #centrar el mapa
    mapa = folium.Map(location = route.origin_coords, zoom_start=14)

    #poner el marcador de origen
    folium.Marker(
        location = route.origin_coords,
        popup=f"Origen: {route.origin_address}",
        tooltip="Origen",
        icon=folium.Icon(color = "green", icon = "play")
    ).add_to(mapa)

    #marcador de destino
    folium.Marker(
        location = route.origin_coords,
        popup=f"Destion: {route.origin_address}",
        tooltip="Destino",
        icon = folium.Icon(color = "red", icon = "stop")
    ).add_to(mapa)

    folium.PolyLine(
        locations = route.geometry,
        color = "blue",
        weight = 5,
        opacity = 0.8,
        tooltip=f"{route.distance_km} km ({route.duration_min} min)",
    ).add_to(mapa)

    mapa.fit_bounds([route.origin_coords, route.destination_coords])
    file_path = Path(output_path).resolve()
    mapa.save(str(file_path))
    return str(file_path)
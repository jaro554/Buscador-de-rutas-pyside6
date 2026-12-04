# Buscador de Rutas

Aplicación de escritorio desarrollada en Python y PySide6 que permite buscar direcciones, calcular la ruta óptima en automóvil mediante la API de OpenRouteService (HeiGIT) y visualizar el recorrido en un mapa interactivo.

## Estructura del proyecto

```text
Mapa/
├── main.py                  # Aplicacion principal
├── requirements.txt         # Dependencias del proyecto
├── .env.example             # Plantilla ejemplo variables de entorno
├── models/
│   └── route.py             # Modelo de datos Route
├── services/
│   ├── geocoding.py         # Conversión de direcciones a coordenadas
│   ├── routing.py           # Cálculo de ruta, distancia y duración
│   └── map_window.py        # Generación del mapa HTML con Folium
└── ui/
    └── main_window.py       # Interfaz gráfica principal realizada con PySide6
```

# Instalacion profesor
### Instancias
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

### Ejecucion
python main.py
(la API_KEY ya vieen en el archivo .env)

### VIDEO
https://drive.google.com/file/d/1sbmmS3uYtIAEIkZu2S4etc-sMvULGNs1/view?usp=drive_link


### Instalacion desde Git Hub
git clone <URL_DE_TU_REPOSITORIO>
cd Mapa

### Instancias
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

### Configuracion de API_KEY
cp .env.example .env
abre .env y coloca la llave real
ORS_API_KEY=tu_clave

### Ejecucion
python main.py
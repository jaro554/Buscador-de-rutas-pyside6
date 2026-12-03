from PySide6.QtCore import Qt, QUrl
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from PySide6.QtWebEngineWidgets import QWebEngineView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Buscador de Rutas")
        self.resize(800, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Título superior
        title_label = QLabel("BUSCADOR DE RUTAS")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin: 8px;")
        main_layout.addWidget(title_label)

        # Fila Origen
        origin_layout = QHBoxLayout()
        origin_layout.addWidget(QLabel("Origen:"))
        self.origin_input = QLineEdit()
        self.origin_input.setPlaceholderText("Facultad de Ingeniería UASLP")
        origin_layout.addWidget(self.origin_input)
        main_layout.addLayout(origin_layout)

        # Fila Destino
        dest_layout = QHBoxLayout()
        dest_layout.addWidget(QLabel("Destino:"))
        self.dest_input = QLineEdit()
        self.dest_input.setPlaceholderText("Plaza de Armas, San Luis Potosí")
        dest_layout.addWidget(self.dest_input)
        main_layout.addLayout(dest_layout)

        # Botón de búsqueda
        self.search_button = QPushButton("Buscar ruta")
        self.search_button.clicked.connect(self.on_search_clicked)
        main_layout.addWidget(self.search_button)

        # Visor del mapa 
        self.map_view = QWebEngineView()
        self.map_view.setHtml(
            "<body style='display:flex;justify-content:center;align-items:center;"
            "height:100vh;font-family:sans-serif;background:#f0f0f0;'>"
            "<h2>MAPA INTERACTIVO (Vista previa)</h2></body>"
        )

        main_layout.addWidget(self.map_view, stretch=1)

        # Resultados inferiores
        self.distance_label = QLabel("Distancia: ------ km")
        self.duration_label = QLabel("Duración:  ------ min")
        main_layout.addWidget(self.distance_label)
        main_layout.addWidget(self.duration_label)

    def on_search_clicked(self):
        origen = self.origin_input.text().strip()
        destino = self.dest_input.text().strip()

        if not origen or not destino:
            QMessageBox.warning(self, "Campos vacíos", "Ingresa origen y destino.")
            return

        self.distance_label.setText("Distancia: 12.4 km")
        self.duration_label.setText("Duración:  18 min")
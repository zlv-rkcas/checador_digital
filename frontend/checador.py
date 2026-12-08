from datetime import datetime
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
    QLineEdit, QFrame, QMessageBox
)


class Checador(QWidget):
    # Emite nombre, fecha, hora y tipo de movimiento.
    asistencia_registrada = pyqtSignal(list)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("pagina")
        self.crear_interfaz()

    def crear_tarjeta(self):
        tarjeta = QFrame()
        tarjeta.setObjectName("panel")
        return tarjeta

    def crear_interfaz(self):
        principal = QVBoxLayout(self)
        titulo = QLabel("Checador de asistencia")
        titulo.setObjectName("pageTitle")
        subtitulo = QLabel("Registra la entrada del personal desde esta pantalla.")
        subtitulo.setObjectName("muted")
        principal.addWidget(titulo)
        principal.addWidget(subtitulo)

        fila = QHBoxLayout()
        camara = self.crear_tarjeta()
        camara_layout = QVBoxLayout(camara)
        etiqueta = QLabel("CÁMARA DE RECONOCIMIENTO")
        etiqueta.setObjectName("eyebrow")
        camara_layout.addWidget(etiqueta)

        self.vista_camara = QLabel("◉\\n\\nVISTA DE CÁMARA")
        self.vista_camara.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.vista_camara.setMinimumHeight(310)
        self.vista_camara.setStyleSheet(
            "background:#1b2d47; border:1px dashed #52739d; "
            "border-radius:14px; color:#b8cbe4; font-size:25px; font-weight:700;"
        )
        camara_layout.addWidget(self.vista_camara, 1)
        nota = QLabel("Espacio visual de demostración. La cámara real se integra después.")
        nota.setObjectName("muted")
        camara_layout.addWidget(nota)

        biometria = self.crear_tarjeta()
        bio_layout = QVBoxLayout(biometria)
        bio_titulo = QLabel("IDENTIFICACIÓN BIOMÉTRICA")
        bio_titulo.setObjectName("eyebrow")
        bio_layout.addWidget(bio_titulo)

        huella = QLabel("◎")
        huella.setAlignment(Qt.AlignmentFlag.AlignCenter)
        huella.setStyleSheet("font-size:90px; color:#69a7ff;")
        bio_layout.addWidget(huella)

        instruccion = QLabel("Coloca tu dedo en el lector")
        instruccion.setObjectName("muted")
        instruccion.setAlignment(Qt.AlignmentFlag.AlignCenter)
        bio_layout.addWidget(instruccion)

        self.nombre = QLineEdit()
        self.nombre.setPlaceholderText("Nombre del docente para la prueba")
        bio_layout.addWidget(self.nombre)

        self.estado = QLabel("SISTEMA EN ESPERA")
        self.estado.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.estado.setStyleSheet(
            "background:#3b3218; color:#facc15; padding:13px; "
            "border-radius:9px; font-weight:800;"
        )
        bio_layout.addWidget(self.estado)

        correcto = QPushButton("✓  ACCESO CORRECTO")
        correcto.setObjectName("green")
        correcto.clicked.connect(self.acceso_correcto)
        bio_layout.addWidget(correcto)

        rechazado = QPushButton("✕  NO RECONOCIDO")
        rechazado.setObjectName("red")
        rechazado.clicked.connect(self.acceso_rechazado)
        bio_layout.addWidget(rechazado)

        fila.addWidget(camara, 1)
        fila.addWidget(biometria, 1)
        principal.addLayout(fila, 1)

    def acceso_correcto(self):
        nombre = self.nombre.text().strip()
        if not nombre:
            QMessageBox.warning(self, "Falta el nombre", "Escribe el nombre para registrar la prueba.")
            return

        ahora = datetime.now()
        registro = [
            nombre,
            ahora.strftime("%d/%m/%Y"),
            ahora.strftime("%H:%M:%S"),
            "Entrada"
        ]
        self.estado.setText("✓  ACCESO CORRECTO")
        self.estado.setStyleSheet(
            "background:#123d35; color:#4ade80; padding:13px; "
            "border-radius:9px; font-weight:800;"
        )
        self.asistencia_registrada.emit(registro)

    def acceso_rechazado(self):
        self.estado.setText("✕  NO RECONOCIDO")
        self.estado.setStyleSheet(
            "background:#481f2b; color:#fb7185; padding:13px; "
            "border-radius:9px; font-weight:800;"
        )

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QFrame

class Checador(QWidget):
    """Pantalla informativa: el registro biométrico se realiza en el equipo físico."""
    asistencia_registrada = pyqtSignal(dict)
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("pagina")
        layout = QVBoxLayout(self)
        titulo = QLabel("Checador biométrico")
        titulo.setObjectName("pageTitle")
        subtitulo = QLabel("El personal debe registrar su asistencia directamente en el dispositivo ZKTeco.")
        subtitulo.setObjectName("muted")
        layout.addWidget(titulo)
        layout.addWidget(subtitulo)
        panel = QFrame()
        panel.setObjectName("panel")
        caja = QVBoxLayout(panel)
        icono = QLabel("◉")
        icono.setStyleSheet("font-size:86px; color:#69a7ff;")
        icono.setAlignment(__import__("PyQt6.QtCore", fromlist=["Qt"]).Qt.AlignmentFlag.AlignCenter)
        caja.addWidget(icono)
        estado = QLabel("REGISTRO EN DISPOSITIVO FÍSICO")
        estado.setAlignment(__import__("PyQt6.QtCore", fromlist=["Qt"]).Qt.AlignmentFlag.AlignCenter)
        estado.setStyleSheet("font-size:20px; font-weight:800; color:#dbeafe; padding:12px;")
        caja.addWidget(estado)
        nota = QLabel("Esta pantalla no simula la captura de huellas ni registra asistencias manualmente. "
                      "La comunicación y sincronización se configuran en la pestaña «Checador ZKTeco» "
                      "del panel administrativo.")
        nota.setObjectName("muted")
        nota.setWordWrap(True)
        nota.setAlignment(__import__("PyQt6.QtCore", fromlist=["Qt"]).Qt.AlignmentFlag.AlignCenter)
        caja.addWidget(nota)
        layout.addWidget(panel, 1)
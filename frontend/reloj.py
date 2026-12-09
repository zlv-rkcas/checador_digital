from datetime import datetime
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QLabel


class Reloj(QLabel):
    """Etiqueta que muestra fecha y hora y se actualiza cada segundo."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("clock")
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.actualizar)
        self.timer.start(1000)
        self.actualizar()

    def actualizar(self):
        ahora = datetime.now()
        self.setText(ahora.strftime("%H:%M:%S"))

import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QFrame, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QStackedWidget, QGridLayout
)

from frontend.estilos import APP_STYLE
from frontend.reloj import Reloj
from frontend.checador import Checador
from frontend.panel_admin import PanelAdmin


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AURA | Control de asistencia")
        self.resize(1250, 790)
        self.setMinimumSize(1050, 680)
        self.setStyleSheet(APP_STYLE)
        self.crear_interfaz()

    def crear_interfaz(self):
        central = QWidget()
        central.setObjectName("central")
        self.setCentralWidget(central)

        principal = QHBoxLayout(central)
        principal.setContentsMargins(0, 0, 0, 0)
        principal.setSpacing(0)

        lateral = QFrame()
        lateral.setObjectName("sidebar")
        lateral.setFixedWidth(225)
        menu = QVBoxLayout(lateral)
        menu.setContentsMargins(18, 25, 18, 20)
        menu.setSpacing(10)

        marca = QLabel("◈  AURA")
        marca.setObjectName("brand")
        menu.addWidget(marca)
        descripcion = QLabel("CONTROL DE ASISTENCIA")
        descripcion.setObjectName("eyebrow")
        menu.addWidget(descripcion)
        menu.addSpacing(28)

        self.botones_menu = []
        opciones = [
            ("▦   Resumen", 0),
            ("◉   Checador", 1),
            ("♙   Personal", 2),
            ("◷   Horarios", 3),
            ("▤   Asistencias", 4),
            ("▧   Reportes", 5),
        ]
        for texto, indice in opciones:
            boton = QPushButton(texto)
            boton.setObjectName("nav")
            boton.setCursor(Qt.CursorShape.PointingHandCursor)
            boton.clicked.connect(lambda checked=False, i=indice: self.mostrar_pagina(i))
            menu.addWidget(boton)
            self.botones_menu.append(boton)

        menu.addStretch()
        pie = QLabel("PROYECTO FRONTEND\
Interfaz PyQt6")
        pie.setObjectName("muted")
        menu.addWidget(pie)

        zona = QWidget()
        contenido = QVBoxLayout(zona)
        contenido.setContentsMargins(26, 22, 26, 22)
        contenido.setSpacing(18)

        barra = QFrame()
        barra.setObjectName("topbar")
        barra_layout = QHBoxLayout(barra)
        barra_layout.setContentsMargins(18, 12, 18, 12)
        self.ruta = QLabel("Panel  /  Resumen")
        self.ruta.setObjectName("muted")
        barra_layout.addWidget(self.ruta)
        barra_layout.addStretch()
        hora_texto = QLabel("HORA LOCAL")
        hora_texto.setObjectName("eyebrow")
        barra_layout.addWidget(hora_texto)
        barra_layout.addWidget(Reloj())
        contenido.addWidget(barra)

        self.paginas = QStackedWidget()
        contenido.addWidget(self.paginas, 1)

        self.pagina_resumen = self.crear_resumen()
        self.checador = Checador()
        self.admin = PanelAdmin()
        self.checador.asistencia_registrada.connect(lambda *args: self.admin.cargar_asistencias())

        self.paginas.addWidget(self.pagina_resumen)
        self.paginas.addWidget(self.checador)
        self.paginas.addWidget(self.admin)
        self.paginas.addWidget(self.admin)  # La pestaña de horarios se abre dentro del panel.
        self.paginas.addWidget(self.admin)  # La pestaña de asistencias se abre dentro del panel.
        self.paginas.addWidget(self.admin)  # Los reportes se abren dentro del panel.

        principal.addWidget(lateral)
        principal.addWidget(zona, 1)
        self.mostrar_pagina(0)

    def crear_resumen(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        titulo = QLabel("Resumen general")
        titulo.setObjectName("pageTitle")
        subtitulo = QLabel("Vista rápida del sistema de control de asistencia.")
        subtitulo.setObjectName("muted")
        layout.addWidget(titulo)
        layout.addWidget(subtitulo)

        tarjetas = QGridLayout()
        tarjetas.setSpacing(13)
        self.valor_personal = self.crear_tarjeta(tarjetas, "PERSONAL REGISTRADO", "0", 0, "#60a5fa")
        self.valor_asistencias = self.crear_tarjeta(tarjetas, "REGISTROS DE HOY", "0", 1, "#34d399")
        self.valor_horarios = self.crear_tarjeta(tarjetas, "HORARIOS ASIGNADOS", "0", 2, "#c4b5fd")
        layout.addLayout(tarjetas)

        bienvenida = QFrame()
        bienvenida.setObjectName("panel")
        caja = QVBoxLayout(bienvenida)
        caja.setContentsMargins(25, 23, 25, 23)
        etiqueta = QLabel("SISTEMA DE CHECADO")
        etiqueta.setObjectName("eyebrow")
        caja.addWidget(etiqueta)
        mensaje = QLabel("Bienvenido a AURA")
        mensaje.setStyleSheet("font-size:25px; font-weight:800; color:white;")
        caja.addWidget(mensaje)
        texto = QLabel(
            "Administra el registro del personal, consulta horarios y revisa "
            "las asistencias desde un solo lugar."
        )
        texto.setObjectName("muted")
        texto.setWordWrap(True)
        caja.addWidget(texto)
        abrir = QPushButton("ABRIR CHECADOR")
        abrir.setObjectName("primary")
        abrir.clicked.connect(lambda: self.mostrar_pagina(1))
        caja.addWidget(abrir, 0, Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(bienvenida)
        layout.addStretch()
        return pagina

    def crear_tarjeta(self, grid, titulo, valor, columna, color):
        tarjeta = QFrame()
        tarjeta.setObjectName("stat")
        caja = QVBoxLayout(tarjeta)
        etiqueta = QLabel(titulo)
        etiqueta.setObjectName("statLabel")
        numero = QLabel(valor)
        numero.setObjectName("statValue")
        numero.setStyleSheet(f"color:{color};")
        caja.addWidget(etiqueta)
        caja.addWidget(numero)
        grid.addWidget(tarjeta, 0, columna)
        return numero

    def mostrar_pagina(self, indice):
        nombres = ["Resumen", "Checador", "Personal", "Horarios", "Asistencias", "Reportes"]
        if indice in (2, 3, 4, 5):
            self.paginas.setCurrentIndex(2)
            self.admin.pestanas.setCurrentIndex(indice - 2)
        else:
            self.paginas.setCurrentIndex(indice)
        self.ruta.setText(f"Panel  /  {nombres[indice]}")
        for i, boton in enumerate(self.botones_menu):
            boton.setObjectName("navActive" if i == indice else "nav")
            boton.style().unpolish(boton)
            boton.style().polish(boton)
        self.actualizar_estadisticas()

    def actualizar_estadisticas(self):
        try:
            from backend.rol4_service import listar_personal, listar_horarios, listar_asistencias
            from datetime import date
            self.valor_personal.setText(str(len(listar_personal())))
            self.valor_horarios.setText(str(len(listar_horarios())))
            self.valor_asistencias.setText(str(len(listar_asistencias(date.today(), date.today()))))
        except Exception:
            self.valor_personal.setText("—")
            self.valor_horarios.setText("—")
            self.valor_asistencias.setText("—")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
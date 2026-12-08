import csv
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, QFormLayout,
    QLineEdit, QComboBox, QTableWidget, QTableWidgetItem, QFrame,
    QHeaderView, QMessageBox, QFileDialog, QTabWidget
)


class PanelAdmin(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.docentes = []
        self.horarios = []
        self.asistencias = []
        self.crear_interfaz()

    def tarjeta(self):
        frame = QFrame()
        frame.setObjectName("panel")
        return frame

    def crear_tabla(self, encabezados):
        tabla = QTableWidget(0, len(encabezados))
        tabla.setHorizontalHeaderLabels(encabezados)
        tabla.setAlternatingRowColors(True)
        tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        tabla.verticalHeader().setVisible(False)
        tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        return tabla

    def agregar_fila(self, tabla, datos):
        fila = tabla.rowCount()
        tabla.insertRow(fila)
        for columna, dato in enumerate(datos):
            item = QTableWidgetItem(str(dato))
            item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
            tabla.setItem(fila, columna, item)

    def crear_interfaz(self):
        layout = QVBoxLayout(self)
        titulo = QLabel("Panel administrativo")
        titulo.setObjectName("pageTitle")
        subtitulo = QLabel("Administra personal, horarios y reportes de asistencia.")
        subtitulo.setObjectName("muted")
        layout.addWidget(titulo)
        layout.addWidget(subtitulo)

        self.pestanas = QTabWidget()
        layout.addWidget(self.pestanas, 1)
        self.pestanas.addTab(self.crear_personal(), "Personal")
        self.pestanas.addTab(self.crear_horarios(), "Horarios")
        self.pestanas.addTab(self.crear_asistencias(), "Asistencias")

    def crear_personal(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        tarjeta = self.tarjeta()
        formulario = QFormLayout(tarjeta)
        formulario.setContentsMargins(20, 18, 20, 18)

        self.nombre_personal = QLineEdit()
        self.nombre_personal.setPlaceholderText("Nombre completo")
        self.identificacion_personal = QLineEdit()
        self.identificacion_personal.setPlaceholderText("Número de identificación")
        self.puesto_personal = QComboBox()
        self.puesto_personal.addItems(["Docente", "Administrativo"])

        formulario.addRow("Nombre completo:", self.nombre_personal)
        formulario.addRow("Número de identificación:", self.identificacion_personal)
        formulario.addRow("Puesto:", self.puesto_personal)

        guardar = QPushButton("＋  GUARDAR PERSONAL")
        guardar.setObjectName("primary")
        guardar.clicked.connect(self.guardar_personal)
        formulario.addRow("", guardar)
        layout.addWidget(tarjeta)

        self.tabla_personal = self.crear_tabla(
            ["Nombre", "Número de identificación", "Puesto"]
        )
        layout.addWidget(self.tabla_personal, 1)
        return pagina

    def crear_horarios(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        tarjeta = self.tarjeta()
        formulario = QFormLayout(tarjeta)
        formulario.setContentsMargins(20, 18, 20, 18)

        self.nombre_horario = QLineEdit()
        self.nombre_horario.setPlaceholderText("Nombre del docente")
        self.entrada_horario = QLineEdit("08:00")
        self.salida_horario = QLineEdit("14:00")

        formulario.addRow("Docente:", self.nombre_horario)
        formulario.addRow("Hora de entrada:", self.entrada_horario)
        formulario.addRow("Hora de salida:", self.salida_horario)

        guardar = QPushButton("＋  ASIGNAR HORARIO")
        guardar.setObjectName("primary")
        guardar.clicked.connect(self.guardar_horario)
        formulario.addRow("", guardar)
        layout.addWidget(tarjeta)

        self.tabla_horarios = self.crear_tabla(["Docente", "Entrada", "Salida"])
        layout.addWidget(self.tabla_horarios, 1)
        return pagina

    def crear_asistencias(self):
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        actualizar = QPushButton("↻  ACTUALIZAR")
        actualizar.clicked.connect(self.actualizar_asistencias)
        exportar = QPushButton("⇩  EXPORTAR CSV")
        exportar.setObjectName("green")
        exportar.clicked.connect(self.exportar_asistencias)

        from PyQt6.QtWidgets import QHBoxLayout
        botones = QHBoxLayout()
        botones.addWidget(actualizar)
        botones.addStretch()
        botones.addWidget(exportar)
        layout.addLayout(botones)

        self.tabla_asistencias = self.crear_tabla(
            ["Nombre", "Fecha", "Hora", "Movimiento"]
        )
        layout.addWidget(self.tabla_asistencias, 1)
        return pagina

    def guardar_personal(self):
        nombre = self.nombre_personal.text().strip()
        identificacion = self.identificacion_personal.text().strip()
        puesto = self.puesto_personal.currentText()

        if not nombre or not identificacion:
            QMessageBox.warning(
                self, "Faltan datos",
                "Escribe el nombre y el número de identificación."
            )
            return

        if any(persona[1] == identificacion for persona in self.docentes):
            QMessageBox.warning(
                self, "Identificación duplicada",
                "Ese número de identificación ya está registrado."
            )
            return

        registro = [nombre, identificacion, puesto]
        self.docentes.append(registro)
        self.agregar_fila(self.tabla_personal, registro)
        self.nombre_personal.clear()
        self.identificacion_personal.clear()
        QMessageBox.information(
            self, "Registro",
            "Personal registrado correctamente."
        )

    def guardar_horario(self):
        nombre = self.nombre_horario.text().strip()
        entrada = self.entrada_horario.text().strip()
        salida = self.salida_horario.text().strip()
        if not nombre or not entrada or not salida:
            QMessageBox.warning(self, "Faltan datos", "Completa todos los campos.")
            return

        registro = [nombre, entrada, salida]
        self.horarios.append(registro)
        self.agregar_fila(self.tabla_horarios, registro)
        self.nombre_horario.clear()
        QMessageBox.information(self, "Horario", "Horario asignado correctamente.")

    def agregar_asistencia(self, registro):
        self.asistencias.append(registro)
        self.actualizar_asistencias()

    def actualizar_asistencias(self):
        self.tabla_asistencias.setRowCount(0)
        for registro in self.asistencias:
            self.agregar_fila(self.tabla_asistencias, registro)

    def exportar_asistencias(self):
        if not self.asistencias:
            QMessageBox.information(
                self, "Sin registros",
                "Todavía no hay asistencias para exportar."
            )
            return

        ruta, _ = QFileDialog.getSaveFileName(
            self, "Guardar reporte", "asistencias.csv", "Archivos CSV (*.csv)"
        )
        if not ruta:
            return

        with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["Nombre", "Fecha", "Hora", "Movimiento"])
            escritor.writerows(self.asistencias)

        QMessageBox.information(
            self, "Exportación",
            "El reporte se exportó correctamente."
        )

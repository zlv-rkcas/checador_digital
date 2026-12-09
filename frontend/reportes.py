import csv
from datetime import date, timedelta
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
    QLineEdit, QTableWidget, QTableWidgetItem, QHeaderView, QFileDialog,
    QMessageBox, QDateEdit, QFrame)
from backend.rol4_service import resumen_reporte

class ReportesPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.datos = []
        self._ui()
        self.aplicar_filtros()

    def _ui(self):
        layout=QVBoxLayout(self); layout.setSpacing(12)
        t=QLabel("Reportes de asistencia"); t.setObjectName("pageTitle"); layout.addWidget(t)
        d=QLabel("Consulta asistencia, retardos y faltas por periodo y persona."); d.setObjectName("muted"); layout.addWidget(d)
        filtros=QFrame(); filtros.setObjectName("panel"); fila=QHBoxLayout(filtros)
        self.nombre=QLineEdit(); self.nombre.setPlaceholderText("Nombre o número de identificación")
        self.desde=QDateEdit(calendarPopup=True); self.desde.setDate(QDate.currentDate().addDays(-6))
        self.hasta=QDateEdit(calendarPopup=True); self.hasta.setDate(QDate.currentDate())
        for w in (self.nombre,self.desde,self.hasta): fila.addWidget(w)
        aplicar=QPushButton("APLICAR FILTROS"); aplicar.setObjectName("primary"); aplicar.clicked.connect(self.aplicar_filtros)
        fila.addWidget(aplicar); layout.addWidget(filtros)
        acciones=QHBoxLayout()
        self.resumen=QLabel("Sin consultar"); self.resumen.setObjectName("muted"); acciones.addWidget(self.resumen); acciones.addStretch()
        for texto, funcion in [("CSV",self.exportar_csv),("EXCEL",self.exportar_excel),("PDF",self.exportar_pdf)]:
            b=QPushButton("EXPORTAR "+texto); b.clicked.connect(funcion); acciones.addWidget(b)
        layout.addLayout(acciones)
        self.tabla=QTableWidget(0,6); self.tabla.setHorizontalHeaderLabels(["Personal","Identificación","Fecha","Entrada registrada","Entrada programada","Estatus"])
        self.tabla.setAlternatingRowColors(True); self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows); self.tabla.verticalHeader().setVisible(False)
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch); layout.addWidget(self.tabla,1)

    def aplicar_filtros(self):
        inicio=self.desde.date().toPyDate(); fin=self.hasta.date().toPyDate()
        if fin < inicio:
            QMessageBox.warning(self,"Fechas inválidas","La fecha final debe ser igual o posterior a la inicial."); return
        try:
            self.datos=resumen_reporte(inicio,fin,self.nombre.text().strip())
            self.tabla.setRowCount(0)
            for registro in self.datos:
                fila=self.tabla.rowCount(); self.tabla.insertRow(fila)
                for col,valor in enumerate(registro):
                    item=QTableWidgetItem(str(valor)); item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter|Qt.AlignmentFlag.AlignLeft)
                    self.tabla.setItem(fila,col,item)
            conteo={x:sum(1 for r in self.datos if r[5]==x) for x in ("Asistencia","Retardo","Falta")}
            self.resumen.setText(f"{len(self.datos)} días programados   ·   Asistencias: {conteo['Asistencia']}   ·   Retardos: {conteo['Retardo']}   ·   Faltas: {conteo['Falta']}")
        except Exception as e: QMessageBox.critical(self,"Error de consulta",str(e))

    def _ruta(self, nombre, filtro):
        ruta,_=QFileDialog.getSaveFileName(self,"Guardar reporte",nombre,filtro)
        return ruta

    def exportar_csv(self):
        if not self.datos: QMessageBox.information(self,"Sin datos","No hay datos para exportar."); return
        ruta=self._ruta("reporte_asistencia.csv","CSV (*.csv)")
        if not ruta:return
        if not ruta.lower().endswith(".csv"): ruta+=".csv"
        with open(ruta,"w",newline="",encoding="utf-8-sig") as f:
            w=csv.writer(f); w.writerow(["Personal","Identificación","Fecha","Entrada registrada","Entrada programada","Estatus"]); w.writerows(self.datos)
        QMessageBox.information(self,"Exportación","CSV guardado correctamente.")

    def exportar_excel(self):
        if not self.datos: QMessageBox.information(self,"Sin datos","No hay datos para exportar."); return
        try: from openpyxl import Workbook
        except ImportError: QMessageBox.warning(self,"Dependencia faltante","Instala openpyxl: pip install openpyxl"); return
        ruta=self._ruta("reporte_asistencia.xlsx","Excel (*.xlsx)")
        if not ruta:return
        if not ruta.lower().endswith(".xlsx"):ruta+=".xlsx"
        wb=Workbook(); ws=wb.active; ws.title="Asistencias"
        ws.append(["Personal","Identificación","Fecha","Entrada registrada","Entrada programada","Estatus"])
        for row in self.datos: ws.append(row)
        for col in ws.columns:
            letra=col[0].column_letter; ws.column_dimensions[letra].width=min(max(max(len(str(c.value or "")) for c in col)+2,14),32)
        wb.save(ruta); QMessageBox.information(self,"Exportación","Excel guardado correctamente.")

    def exportar_pdf(self):
        if not self.datos: QMessageBox.information(self,"Sin datos","No hay datos para exportar."); return
        try: from reportlab.lib import colors
        except ImportError: QMessageBox.warning(self,"Dependencia faltante","Instala reportlab: pip install reportlab"); return
        from reportlab.lib.pagesizes import landscape, letter
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        ruta=self._ruta("reporte_asistencia.pdf","PDF (*.pdf)")
        if not ruta:return
        if not ruta.lower().endswith(".pdf"):ruta+=".pdf"
        doc=SimpleDocTemplate(ruta,pagesize=landscape(letter))
        datos=[["Personal","Identificación","Fecha","Entrada","Programada","Estatus"]]+[[str(x) for x in r] for r in self.datos]
        tabla=Table(datos,repeatRows=1)
        tabla.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1e3a8a")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.HexColor("#cbd5e1")),("FONTSIZE",(0,0),(-1,-1),8),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#eff6ff")]),("PADDING",(0,0),(-1,-1),6)]))
        estilos=getSampleStyleSheet()
        doc.build([Paragraph("Reporte de asistencia",estilos["Title"]),Spacer(1,12),tabla])
        QMessageBox.information(self,"Exportación","PDF guardado correctamente.")

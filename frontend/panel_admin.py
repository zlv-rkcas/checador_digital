from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget,QLabel,QPushButton,QVBoxLayout,QFormLayout,QHBoxLayout,
    QLineEdit,QComboBox,QTableWidget,QTableWidgetItem,QFrame,QHeaderView,QMessageBox,
    QTabWidget,QTimeEdit,QTableWidgetSelectionRange)
from PyQt6.QtCore import QTime
from backend.rol4_service import (listar_personal,guardar_personal,listar_horarios,guardar_horario,
    listar_asistencias,listar_dispositivos,guardar_dispositivo,actualizar_estado_dispositivo)
from biometrico.zkteco import probar_conexion
from frontend.reportes import ReportesPanel

class PanelAdmin(QWidget):
    def __init__(self,parent=None):
        super().__init__(parent); self.personas=[]; self.crear_interfaz(); self.recargar_todo()

    def tarjeta(self):
        f=QFrame(); f.setObjectName("panel"); return f

    def tabla(self,headers):
        t=QTableWidget(0,len(headers)); t.setHorizontalHeaderLabels(headers); t.setAlternatingRowColors(True)
        t.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers); t.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        t.verticalHeader().setVisible(False); t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch); return t

    def llenar(self,t,rows):
        t.setRowCount(0)
        for row in rows:
            i=t.rowCount(); t.insertRow(i)
            for j,v in enumerate(row):
                item=QTableWidgetItem(str(v if v is not None else "")); item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter|Qt.AlignmentFlag.AlignLeft); t.setItem(i,j,item)

    def crear_interfaz(self):
        layout=QVBoxLayout(self); titulo=QLabel("Administración del checador"); titulo.setObjectName("pageTitle")
        sub=QLabel("Personal, horarios, registros biométricos y reportes."); sub.setObjectName("muted")
        layout.addWidget(titulo); layout.addWidget(sub)
        self.pestanas=QTabWidget(); layout.addWidget(self.pestanas,1)
        self.pestanas.addTab(self.crear_personal(),"Personal")
        self.pestanas.addTab(self.crear_horarios(),"Horarios")
        self.pestanas.addTab(self.crear_asistencias(),"Asistencias")
        self.pestanas.addTab(ReportesPanel(),"Reportes")
        self.pestanas.addTab(self.crear_dispositivo(),"Checador ZKTeco")

    def crear_personal(self):
        p=QWidget(); l=QVBoxLayout(p); box=self.tarjeta(); f=QFormLayout(box); f.setContentsMargins(18,16,18,16)
        self.nombre=QLineEdit(); self.nombre.setPlaceholderText("Nombre completo")
        self.identificacion=QLineEdit(); self.identificacion.setPlaceholderText("Número asignado por la institución")
        self.puesto=QComboBox(); self.puesto.addItems(["Docente","Administrativo"])
        f.addRow("Nombre:",self.nombre); f.addRow("Número de identificación:",self.identificacion); f.addRow("Puesto:",self.puesto)
        b=QPushButton("GUARDAR PERSONAL"); b.setObjectName("primary"); b.clicked.connect(self.guardar_persona); f.addRow("",b)
        l.addWidget(box); self.tabla_personal=self.tabla(["ID","Nombre","Identificación","Puesto"]); l.addWidget(self.tabla_personal,1); return p

    def crear_horarios(self):
        p=QWidget(); l=QVBoxLayout(p); box=self.tarjeta(); f=QFormLayout(box); f.setContentsMargins(18,16,18,16)
        self.persona_horario=QComboBox(); self.dia=QComboBox(); self.dia.addItems(["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado"])
        self.entrada=QTimeEdit(); self.entrada.setDisplayFormat("HH:mm"); self.entrada.setTime(QTime(8,0))
        self.salida=QTimeEdit(); self.salida.setDisplayFormat("HH:mm"); self.salida.setTime(QTime(14,0))
        f.addRow("Personal:",self.persona_horario); f.addRow("Día:",self.dia); f.addRow("Entrada:",self.entrada); f.addRow("Salida:",self.salida)
        b=QPushButton("ASIGNAR HORARIO"); b.setObjectName("primary"); b.clicked.connect(self.guardar_horario); f.addRow("",b)
        l.addWidget(box); self.tabla_horarios=self.tabla(["ID","Personal","Identificación","Día","Entrada","Salida"]); l.addWidget(self.tabla_horarios,1); return p

    def crear_asistencias(self):
        p=QWidget(); l=QVBoxLayout(p); barra=QHBoxLayout()
        b=QPushButton("ACTUALIZAR REGISTROS"); b.clicked.connect(self.cargar_asistencias); barra.addWidget(b); barra.addStretch(); l.addLayout(barra)
        self.tabla_asistencias=self.tabla(["ID","Personal","Identificación","Fecha","Hora","Movimiento"]); l.addWidget(self.tabla_asistencias,1); return p

    def crear_dispositivo(self):
        p=QWidget(); l=QVBoxLayout(p); box=self.tarjeta(); f=QFormLayout(box); f.setContentsMargins(18,16,18,16)
        self.disp_nombre=QLineEdit("Checador principal"); self.disp_marca=QLineEdit("ZKTeco")
        self.disp_modelo=QLineEdit(); self.disp_serie=QLineEdit("CLXQ221060108")
        self.disp_ip=QLineEdit(); self.disp_ip.setPlaceholderText("Ej. 192.168.1.201")
        self.disp_puerto=QLineEdit("4370"); self.disp_ubicacion=QLineEdit("C3PAC14")
        for label,w in [("Nombre:",self.disp_nombre),("Marca:",self.disp_marca),("Modelo:",self.disp_modelo),("Número de serie:",self.disp_serie),("Dirección IP:",self.disp_ip),("Puerto:",self.disp_puerto),("Ubicación:",self.disp_ubicacion)]: f.addRow(label,w)
        botones=QHBoxLayout(); guardar=QPushButton("GUARDAR DISPOSITIVO"); guardar.clicked.connect(self.guardar_dispositivo_ui); probar=QPushButton("SINCRONIZAR / PROBAR CONEXIÓN"); probar.setObjectName("primary"); probar.clicked.connect(self.sincronizar); botones.addWidget(guardar); botones.addWidget(probar); f.addRow(botones)
        self.estado=QLabel("Estado: pendiente de configuración"); self.estado.setObjectName("muted"); f.addRow(self.estado)
        l.addWidget(box); self.tabla_dispositivos=self.tabla(["ID","Nombre","Marca","Modelo","Serie","IP","Puerto","Ubicación","Estado","Última sincronización"]); l.addWidget(self.tabla_dispositivos,1)
        nota=QLabel("La prueba verifica comunicación con el equipo. La descarga de marcaciones requiere validar el modelo, firmware y protocolo habilitado."); nota.setObjectName("muted"); nota.setWordWrap(True); l.addWidget(nota); return p

    def ejecutar(self,fn,*args):
        try: return fn(*args)
        except Exception as e: QMessageBox.critical(self,"Error",str(e)); return None

    def recargar_todo(self):
        self.cargar_personal(); self.cargar_horarios(); self.cargar_asistencias(); self.cargar_dispositivos()

    def cargar_personal(self):
        rows=self.ejecutar(listar_personal)
        if rows is None:return
        self.personas=rows; self.llenar(self.tabla_personal,[[r["id_personal"],r["nombre_completo"],r["numero_identificacion"],r["puesto"]] for r in rows])
        self.persona_horario.clear()
        for r in rows:self.persona_horario.addItem(f'{r["nombre_completo"]} · {r["numero_identificacion"]}',r["id_personal"])

    def guardar_persona(self):
        n=self.nombre.text().strip(); i=self.identificacion.text().strip()
        if not n or not i: QMessageBox.warning(self,"Datos incompletos","Captura nombre e identificación."); return
        if self.ejecutar(guardar_personal,n,i,self.puesto.currentText()) is not None:
            self.nombre.clear(); self.identificacion.clear(); self.cargar_personal()

    def cargar_horarios(self):
        rows=self.ejecutar(listar_horarios)
        if rows is not None:self.llenar(self.tabla_horarios,[[r["id_horario"],r["nombre_completo"],r["numero_identificacion"],r["dia_semana"],r["hora_entrada"],r["hora_salida"]] for r in rows])

    def guardar_horario(self):
        pid=self.persona_horario.currentData()
        if pid is None: QMessageBox.warning(self,"Sin personal","Primero registra al personal."); return
        a=self.entrada.time().toString("HH:mm:ss"); s=self.salida.time().toString("HH:mm:ss")
        if a>=s: QMessageBox.warning(self,"Horario inválido","La hora de salida debe ser posterior a la entrada."); return
        if self.ejecutar(guardar_horario,pid,self.dia.currentText(),a,s) is not None:self.cargar_horarios()

    def cargar_asistencias(self):
        rows=self.ejecutar(listar_asistencias)
        if rows is not None:self.llenar(self.tabla_asistencias,[[r["id_asistencia"],r["nombre_completo"],r["numero_identificacion"],r["fecha"],r["hora"],r["movimiento"]] for r in rows])

    def guardar_dispositivo_ui(self):
        try: puerto=int(self.disp_puerto.text())
        except ValueError: QMessageBox.warning(self,"Puerto inválido","El puerto debe ser numérico."); return
        if not self.disp_ip.text().strip(): QMessageBox.warning(self,"Falta IP","Escribe la IP configurada en el checador."); return
        result=self.ejecutar(guardar_dispositivo,self.disp_nombre.text().strip(),self.disp_marca.text().strip(),self.disp_modelo.text().strip(),self.disp_serie.text().strip(),self.disp_ip.text().strip(),puerto,self.disp_ubicacion.text().strip())
        if result is not None:self.cargar_dispositivos()

    def cargar_dispositivos(self):
        rows=self.ejecutar(listar_dispositivos)
        if rows is not None:self.llenar(self.tabla_dispositivos,[[r[k] for k in ("id_dispositivo","nombre","marca","modelo","numero_serie","direccion_ip","puerto","ubicacion","estado","ultima_sincronizacion")] for r in rows])

    def sincronizar(self):
        ip=self.disp_ip.text().strip()
        try: puerto=int(self.disp_puerto.text())
        except ValueError: QMessageBox.warning(self,"Puerto inválido","Revisa el puerto."); return
        if not ip: QMessageBox.warning(self,"Falta IP","Configura la dirección IP del checador."); return
        try:
            info=probar_conexion(ip,puerto)
            rows=listar_dispositivos()
            if rows: actualizar_estado_dispositivo(rows[0]["id_dispositivo"],"Conectado")
            self.estado.setText(f'Conectado · {info.get("nombre","ZKTeco")}')
            QMessageBox.information(self,"Conexión exitosa","El equipo respondió correctamente. Esta prueba no importa todavía las marcaciones.")
        except Exception as e:
            rows=self.ejecutar(listar_dispositivos)
            if rows:
                try: actualizar_estado_dispositivo(rows[0]["id_dispositivo"],"Desconectado")
                except Exception: pass
            self.estado.setText("Estado: desconectado / sin respuesta")
            QMessageBox.warning(self,"No se pudo conectar",str(e)+"\nVerifica IP, red, puerto y protocolo del equipo.")
        self.cargar_dispositivos()

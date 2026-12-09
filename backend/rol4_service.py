from database.conexion import crear_conexion
from datetime import date, datetime, timedelta

def _consulta(sql, params=(), fetch=True):
    db = crear_conexion()
    if db is None:
        raise RuntimeError("No fue posible conectar con MySQL. Revisa XAMPP y conexion.py.")
    cursor = None
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute(sql, params)
        resultado = cursor.fetchall() if fetch else None
        if not fetch:
            db.commit()
            return cursor.lastrowid
        return resultado
    except Exception:
        db.rollback()
        raise
    finally:
        if cursor:
            cursor.close()
        db.close()

def listar_personal():
    return _consulta("""SELECT id_personal, nombre_completo, numero_identificacion, puesto
                        FROM personal ORDER BY nombre_completo""")

def guardar_personal(nombre, identificacion, puesto):
    return _consulta("""INSERT INTO personal (nombre_completo, numero_identificacion, puesto)
                        VALUES (%s, %s, %s)""", (nombre, identificacion, puesto), False)

def listar_horarios():
    return _consulta("""SELECT h.id_horario, p.nombre_completo, p.numero_identificacion,
                               h.dia_semana, h.hora_entrada, h.hora_salida
                        FROM horarios h JOIN personal p ON p.id_personal=h.id_personal
                        ORDER BY p.nombre_completo, h.dia_semana""")

def guardar_horario(id_personal, dia, entrada, salida):
    return _consulta("""INSERT INTO horarios (id_personal, dia_semana, hora_entrada, hora_salida)
                        VALUES (%s, %s, %s, %s)""", (id_personal, dia, entrada, salida), False)

def listar_asistencias(desde=None, hasta=None, nombre=""):
    sql = """SELECT a.id_asistencia, p.nombre_completo, p.numero_identificacion,
                    a.fecha, a.hora, a.movimiento
             FROM asistencias a JOIN personal p ON p.id_personal=a.id_personal
             WHERE (%s IS NULL OR a.fecha >= %s)
               AND (%s IS NULL OR a.fecha <= %s)
               AND (%s = '' OR p.nombre_completo LIKE %s OR p.numero_identificacion LIKE %s)
             ORDER BY a.fecha DESC, a.hora DESC"""
    patron = f"%{nombre}%"
    return _consulta(sql, (desde, desde, hasta, hasta, nombre, patron, patron))

def listar_dispositivos():
    return _consulta("""SELECT id_dispositivo, nombre, marca, modelo, numero_serie,
                               direccion_ip, puerto, ubicacion, estado, ultima_sincronizacion
                        FROM dispositivos ORDER BY id_dispositivo DESC""")

def guardar_dispositivo(nombre, marca, modelo, serie, ip, puerto, ubicacion):
    return _consulta("""INSERT INTO dispositivos
        (nombre, marca, modelo, numero_serie, direccion_ip, puerto, ubicacion)
        VALUES (%s,%s,%s,%s,%s,%s,%s)""",
        (nombre, marca, modelo, serie, ip, puerto, ubicacion), False)

def actualizar_estado_dispositivo(id_dispositivo, estado):
    return _consulta("""UPDATE dispositivos SET estado=%s,
                        ultima_sincronizacion=IF(%s='Conectado', NOW(), ultima_sincronizacion)
                        WHERE id_dispositivo=%s""", (estado, estado, id_dispositivo), False)

def resumen_reporte(desde, hasta, nombre=""):
    # El estado se calcula a partir de los horarios y movimientos registrados.
    personal = _consulta("""SELECT id_personal, nombre_completo, numero_identificacion
                           FROM personal
                           WHERE (%s='' OR nombre_completo LIKE %s OR numero_identificacion LIKE %s)
                           ORDER BY nombre_completo""",
                         (nombre, f"%{nombre}%", f"%{nombre}%"))
    horarios = _consulta("""SELECT id_personal, dia_semana, hora_entrada, hora_salida
                           FROM horarios""")
    registros = listar_asistencias(desde, hasta, nombre)
    dias = (hasta - desde).days + 1
    nombres_dia = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    salida = []
    for persona in personal:
        hs = [h for h in horarios if h["id_personal"] == persona["id_personal"]]
        for n in range(dias):
            dia = desde + timedelta(days=n)
            dia_nombre = nombres_dia[dia.weekday()]
            horario = next((h for h in hs if h["dia_semana"].casefold() == dia_nombre.casefold()), None)
            if not horario:
                continue
            regs = [r for r in registros if r["id_personal"] == persona["id_personal"]
                    and str(r["fecha"]) == str(dia)]
            entradas = [r for r in regs if str(r["movimiento"]).casefold() == "entrada"]
            if not entradas:
                estatus = "Falta"
                hora_real = ""
            else:
                hora_real = str(entradas[0]["hora"])
                hora_limite = str(horario["hora_entrada"])
                estatus = "Retardo" if hora_real[:8] > hora_limite[:8] else "Asistencia"
            salida.append([persona["nombre_completo"], persona["numero_identificacion"],
                           str(dia), hora_real, str(horario["hora_entrada"]), estatus])
    return salida

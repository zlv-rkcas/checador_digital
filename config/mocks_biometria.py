from datetime import datetime

# Cambiar a False cuando estén en la misma red local que el ZKTeco y quieran leer datos reales
MODO_SIMULACION = True

# Datos de red del dispositivo ZKTeco (ajustar según la IP que muestre el equipo en su menú)
IP_DISPOSITIVO = "192.168.1.201"
PUERTO_DISPOSITIVO = 4370

# Registros de prueba con el mismo formato que devolverá el módulo real
CHECADAS_SIMULADAS = [
    {
        "id_usuario_dispositivo": 101,
        "fecha_hora": datetime(2026, 12, 8, 7, 55, 0),
        "metodo": "face_id",
    },
    {
        "id_usuario_dispositivo": 102,
        "fecha_hora": datetime(2026, 12, 8, 8, 10, 0),
        "metodo": "huella",
    },
    {
        "id_usuario_dispositivo": 103,
        "fecha_hora": datetime(2026, 12, 8, 8, 2, 0),
        "metodo": "tarjeta",
    },
]
def probar_conexion(ip, puerto=4370, timeout=5):
    """Prueba conexión con ZKTeco mediante pyzk. No descarga ni modifica huellas."""
    try:
        from zk import ZK
    except ImportError:
        raise RuntimeError("Falta instalar pyzk. Ejecuta: pip install pyzk")
    zk = ZK(ip, port=int(puerto), timeout=int(timeout), password=0, force_udp=False, ommit_ping=True)
    dispositivo = None
    try:
        dispositivo = zk.connect()
        info = {
            "nombre": getattr(dispositivo, "get_device_name", lambda: "ZKTeco")(),
            "firmware": getattr(dispositivo, "get_firmware_version", lambda: "No disponible")(),
        }
        return info
    finally:
        if dispositivo:
            dispositivo.disconnect()

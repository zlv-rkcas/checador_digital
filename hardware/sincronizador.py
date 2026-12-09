"""Descarga, normaliza, respalda en JSON y guarda el lote en MySQL."""

from datetime import datetime
from pathlib import Path
import json
import logging
import os
import tempfile
from typing import Any

from .config import Settings, HARDWARE_DIR
from .normalizador import normalizar_asistencia, normalizar_usuario
from .mysql_repository import guardar_lote_mysql
from .zk_client import descargar_datos_terminal

logger = logging.getLogger(__name__)


def _guardar_json_atomico(datos: dict[str, Any], carpeta: Path) -> Path:
    carpeta.mkdir(parents=True, exist_ok=True)
    nombre = datetime.now().strftime("descarga_zkteco_%Y%m%d_%H%M%S_%f.json")
    destino = carpeta / nombre
    fd, temporal = tempfile.mkstemp(prefix="zkteco_", suffix=".tmp", dir=carpeta)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=2, default=str)
            archivo.flush()
            os.fsync(archivo.fileno())
        os.replace(temporal, destino)
    finally:
        if os.path.exists(temporal):
            os.remove(temporal)
    return destino


def sincronizar(settings: Settings) -> dict[str, Any]:
    usuarios_crudos, marcas_crudas = descargar_datos_terminal(settings)

    usuarios = [normalizar_usuario(usuario) for usuario in usuarios_crudos]
    nombres_por_id: dict[str, str] = {}
    for usuario in usuarios:
        if usuario["id_usuario"]:
            nombres_por_id[usuario["id_usuario"]] = usuario["nombre"]
        if usuario["uid_dispositivo"] is not None:
            nombres_por_id[str(usuario["uid_dispositivo"])] = usuario["nombre"]

    marcas = []
    for marca_cruda in marcas_crudas:
        marca_base = normalizar_asistencia(marca_cruda)
        nombre = nombres_por_id.get(marca_base["id_usuario"])
        if not nombre and marca_base["uid_dispositivo"] is not None:
            nombre = nombres_por_id.get(str(marca_base["uid_dispositivo"]))
        marca_base["nombre_usuario"] = nombre or ""
        marcas.append(marca_base)

    lote = {
        "dispositivo_serie": settings.device_serial,
        "descargado_en": datetime.now().astimezone().isoformat(timespec="seconds"),
        "ip_dispositivo": settings.zk_ip,
        "usuarios": usuarios,
        "asistencias": marcas,
    }

    # Primero se crea una copia local para que la descarga no dependa solo de MySQL.
    carpeta_exportaciones = HARDWARE_DIR / "exports"
    respaldo = _guardar_json_atomico(lote, carpeta_exportaciones)
    logger.info("Respaldo JSON creado: %s", respaldo)

    # La función solo termina correctamente si MySQL confirma el COMMIT.
    resultado_mysql = guardar_lote_mysql(usuarios, marcas, settings)

    return {
        "respaldo_json": str(respaldo),
        "usuarios_descargados": len(usuarios),
        "marcas_descargadas": len(marcas),
        "mysql": resultado_mysql,
        "mysql_confirmado": True,
        "memoria_reloj_borrada": False,
    }

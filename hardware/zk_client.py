"""Cliente de lectura ZKTeco a través de la librería pyzk."""

import logging
import time
from typing import Any

from .config import Settings
from .red import comprobar_puerto

logger = logging.getLogger(__name__)


def descargar_datos_terminal(settings: Settings) -> tuple[list[Any], list[Any]]:
    """Descarga usuarios y asistencias. No borra ni modifica datos del reloj."""
    settings.validar_para_terminal()

    # Importación diferida para que el diagnóstico y las pruebas no requieran pyzk.
    try:
        from zk import ZK
    except ImportError as exc:
        raise RuntimeError(
            "No se encontró pyzk. Instálalo con: python -m pip install pyzk"
        ) from exc

    ultimo_error: Exception | None = None

    for intento in range(1, settings.zk_retries + 1):
        conexion = None
        try:
            prueba = comprobar_puerto(
                settings.zk_ip,
                settings.zk_port,
                timeout=settings.zk_timeout,
            )
            if not prueba["disponible"]:
                raise ConnectionError(
                    f"No responde {settings.zk_ip}:{settings.zk_port}: {prueba['detalle']}"
                )

            terminal = ZK(
                settings.zk_ip,
                port=settings.zk_port,
                timeout=settings.zk_timeout,
                password=settings.zk_password,
                force_udp=False,
                ommit_ping=True,
                verbose=False,
            )
            logger.info(
                "Conectando al reloj %s:%s (intento %s/%s)",
                settings.zk_ip,
                settings.zk_port,
                intento,
                settings.zk_retries,
            )
            conexion = terminal.connect()

            # No se llama disable_device(): el reloj continúa aceptando checadas.
            usuarios = conexion.get_users()
            asistencias = conexion.get_attendance()
            logger.info(
                "Descarga terminada: %s usuarios y %s marcas",
                len(usuarios),
                len(asistencias),
            )
            return list(usuarios or []), list(asistencias or [])

        except Exception as exc:  # pyzk puede exponer distintos errores según firmware/red.
            ultimo_error = exc
            logger.warning(
                "Fallo de comunicación (intento %s/%s): %s",
                intento,
                settings.zk_retries,
                exc,
            )
            if intento < settings.zk_retries:
                time.sleep(settings.zk_retry_delay * intento)
        finally:
            if conexion is not None:
                try:
                    conexion.disconnect()
                except Exception as exc:
                    logger.warning("No se pudo cerrar limpiamente la conexión: %s", exc)

    raise ConnectionError(
        f"No fue posible descargar datos del ZKTeco después de "
        f"{settings.zk_retries} intentos. Último error: {ultimo_error}"
    ) from ultimo_error

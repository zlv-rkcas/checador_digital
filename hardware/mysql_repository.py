"""Persistencia idempotente en MySQL. Nunca ejecuta DELETE ni limpia el reloj."""

import json
from typing import Any

from .config import Settings


def guardar_lote_mysql(
    usuarios: list[dict[str, Any]],
    asistencias: list[dict[str, Any]],
    settings: Settings,
) -> dict[str, int]:
    settings.validar_para_mysql()

    try:
        import mysql.connector
    except ImportError as exc:
        raise RuntimeError(
            "Falta mysql-connector-python. Instálalo con: "
            "python -m pip install mysql-connector-python"
        ) from exc

    conexion = mysql.connector.connect(
        host=settings.mysql_host,
        port=settings.mysql_port,
        user=settings.mysql_user,
        password=settings.mysql_password,
        database=settings.mysql_database,
        connection_timeout=settings.mysql_connection_timeout,
        autocommit=False,
    )
    cursor = conexion.cursor()

    try:
        sql_usuario = """
            INSERT INTO zk_usuarios
                (dispositivo_serie, uid_dispositivo, id_usuario, nombre,
                 privilegio_codigo, grupo, tarjeta)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                id_usuario = VALUES(id_usuario),
                nombre = VALUES(nombre),
                privilegio_codigo = VALUES(privilegio_codigo),
                grupo = VALUES(grupo),
                tarjeta = VALUES(tarjeta),
                actualizado_en = CURRENT_TIMESTAMP
        """

        usuario_params = [
            (
                settings.device_serial,
                usuario.get("uid_dispositivo"),
                usuario.get("id_usuario", ""),
                usuario.get("nombre", ""),
                usuario.get("privilegio_codigo"),
                usuario.get("grupo", ""),
                usuario.get("tarjeta", ""),
            )
            for usuario in usuarios
            if usuario.get("uid_dispositivo") is not None
        ]
        if usuario_params:
            cursor.executemany(sql_usuario, usuario_params)

        sql_asistencia = """
            INSERT IGNORE INTO zk_asistencias
                (dispositivo_serie, uid_dispositivo, id_usuario, nombre_usuario,
                 fecha_hora, verificacion_codigo, tipo_marca_codigo,
                 tipo_marca, datos_originales)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        asistencia_params = [
            (
                settings.device_serial,
                marca.get("uid_dispositivo"),
                marca.get("id_usuario", ""),
                marca.get("nombre_usuario", ""),
                marca.get("fecha_hora"),
                marca.get("verificacion_codigo") if marca.get("verificacion_codigo") is not None else -1,
                marca.get("tipo_marca_codigo") if marca.get("tipo_marca_codigo") is not None else -1,
                marca.get("tipo_marca", "sin_clasificar"),
                json.dumps(marca, ensure_ascii=False, default=str),
            )
            for marca in asistencias
            if marca.get("uid_dispositivo") is not None and marca.get("fecha_hora")
        ]
        if asistencia_params:
            cursor.executemany(sql_asistencia, asistencia_params)
            nuevas_marcas = max(cursor.rowcount, 0)
        else:
            nuevas_marcas = 0

        # Solo se informa éxito después de que MySQL confirma el COMMIT.
        conexion.commit()
        return {
            "usuarios_procesados": len(usuario_params),
            "marcas_recibidas": len(asistencias),
            "marcas_insertadas_nuevas": nuevas_marcas,
            "marcas_duplicadas_o_ignoradas": max(0, len(asistencia_params) - nuevas_marcas),
        }
    except Exception:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()

"""Convierte objetos crudos de pyzk en diccionarios/JSON estandarizados."""

from datetime import date, datetime
from typing import Any


# Códigos de estado de asistencia habituales en terminales ZKTeco.
# Se conserva siempre el código original porque la interpretación puede variar por modelo.
TIPOS_MARCA = {
    0: "entrada",
    1: "salida",
    2: "salida_descanso",
    3: "regreso_descanso",
    4: "entrada_horas_extra",
    5: "salida_horas_extra",
}


def _obtener(objeto: Any, *nombres: str, default: Any = None) -> Any:
    for nombre in nombres:
        if hasattr(objeto, nombre):
            valor = getattr(objeto, nombre)
            if valor is not None:
                return valor
        if isinstance(objeto, dict) and nombre in objeto and objeto[nombre] is not None:
            return objeto[nombre]
    return default


def _entero_o_none(valor: Any) -> int | None:
    if valor is None or valor == "":
        return None
    try:
        return int(valor)
    except (TypeError, ValueError):
        return None


def _fecha_hora_iso(valor: Any) -> str:
    if isinstance(valor, datetime):
        # MySQL DATETIME no almacena zona horaria. Conservamos la hora de pared
        # que entrega el reloj, sin convertirla y sin cambiar su valor local.
        return valor.replace(tzinfo=None).isoformat(sep=" ", timespec="seconds")
    if isinstance(valor, date):
        return datetime.combine(valor, datetime.min.time()).isoformat(sep=" ", timespec="seconds")
    if isinstance(valor, str) and valor.strip():
        texto = valor.strip()
        try:
            parsed = datetime.fromisoformat(texto.replace("Z", "+00:00"))
            return parsed.replace(tzinfo=None).isoformat(sep=" ", timespec="seconds")
        except ValueError:
            return texto
    raise ValueError("La marca no contiene una fecha/hora válida.")


def normalizar_usuario(usuario: Any) -> dict[str, Any]:
    uid = _entero_o_none(_obtener(usuario, "uid"))
    id_usuario = _obtener(usuario, "user_id", "userid", default="")
    return {
        "uid_dispositivo": uid,
        "id_usuario": str(id_usuario).strip(),
        "nombre": str(_obtener(usuario, "name", default="") or "").strip(),
        "privilegio_codigo": _entero_o_none(_obtener(usuario, "privilege")),
        "grupo": str(_obtener(usuario, "group_id", default="") or "").strip(),
        "tarjeta": str(_obtener(usuario, "card", default="") or "").strip(),
    }


def normalizar_asistencia(marca: Any, nombre_usuario: str | None = None) -> dict[str, Any]:
    uid = _entero_o_none(_obtener(marca, "uid"))
    id_usuario = _obtener(marca, "user_id", "userid", default="")
    fecha_hora = _fecha_hora_iso(_obtener(marca, "timestamp", "time"))
    verificacion = _entero_o_none(_obtener(marca, "status"))
    tipo_codigo = _entero_o_none(_obtener(marca, "punch"))

    return {
        "uid_dispositivo": uid,
        "id_usuario": str(id_usuario).strip(),
        "nombre_usuario": nombre_usuario or "",
        "fecha_hora": fecha_hora,
        "verificacion_codigo": verificacion,
        "tipo_marca_codigo": tipo_codigo,
        "tipo_marca": TIPOS_MARCA.get(tipo_codigo, "sin_clasificar"),
    }

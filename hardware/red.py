"""Diagnóstico de conectividad IP y del puerto TCP del protocolo ZKTeco."""

import platform
import socket
import subprocess
from typing import Any


def comprobar_ping(ip: str, timeout_ms: int = 1200) -> dict[str, Any]:
    """Prueba ICMP. Algunos equipos bloquean ping; el puerto TCP es la prueba clave."""
    if platform.system().lower() == "windows":
        comando = ["ping", "-n", "1", "-w", str(timeout_ms), ip]
    else:
        comando = ["ping", "-c", "1", "-W", str(max(1, timeout_ms // 1000)), ip]

    try:
        resultado = subprocess.run(
            comando,
            capture_output=True,
            text=True,
            timeout=max(3, timeout_ms / 1000 + 1),
            check=False,
        )
        return {
            "ip": ip,
            "disponible": resultado.returncode == 0,
            "detalle": (resultado.stdout or resultado.stderr).strip()[-500:],
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"ip": ip, "disponible": False, "detalle": str(exc)}


def comprobar_puerto(ip: str, puerto: int = 4370, timeout: float = 3.0) -> dict[str, Any]:
    """Prueba una conexión TCP real al puerto del servicio ZKTeco."""
    try:
        with socket.create_connection((ip, puerto), timeout=timeout):
            return {"ip": ip, "puerto": puerto, "disponible": True, "detalle": "Puerto TCP accesible"}
    except OSError as exc:
        return {"ip": ip, "puerto": puerto, "disponible": False, "detalle": str(exc)}


def diagnosticar(ip: str, puerto: int = 4370, timeout: float = 3.0) -> dict[str, Any]:
    ping = comprobar_ping(ip)
    tcp = comprobar_puerto(ip, puerto, timeout)
    return {
        "ip": ip,
        "ping_icmp": ping,
        "puerto_tcp": tcp,
        "listo_para_pyzk": tcp["disponible"],
    }

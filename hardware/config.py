"""Configuración del módulo ZKTeco. Lee variables desde hardware/.env."""

from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv

HARDWARE_DIR = Path(__file__).resolve().parent
load_dotenv(HARDWARE_DIR / ".env")


def _int_env(nombre: str, valor: int) -> int:
    try:
        return int(os.getenv(nombre, str(valor)))
    except (TypeError, ValueError) as exc:
        raise ValueError(f"La variable {nombre} debe ser un entero.") from exc


def _bool_env(nombre: str, valor: bool = False) -> bool:
    texto = os.getenv(nombre, str(valor)).strip().lower()
    return texto in {"1", "true", "yes", "si", "sí", "on"}


@dataclass(frozen=True)
class Settings:
    zk_ip: str
    zk_port: int
    zk_timeout: int
    zk_password: int
    zk_retries: int
    zk_retry_delay: float
    device_serial: str
    mysql_host: str
    mysql_port: int
    mysql_user: str
    mysql_password: str
    mysql_database: str
    mysql_connection_timeout: int

    @classmethod
    def from_env(cls) -> "Settings":
        try:
            retry_delay = float(os.getenv("ZK_RETRY_DELAY", "2"))
        except ValueError as exc:
            raise ValueError("ZK_RETRY_DELAY debe ser un número.") from exc

        return cls(
            zk_ip=os.getenv("ZK_IP", "").strip(),
            zk_port=_int_env("ZK_PORT", 4370),
            zk_timeout=_int_env("ZK_TIMEOUT", 8),
            zk_password=_int_env("ZK_PASSWORD", 0),
            zk_retries=_int_env("ZK_RETRIES", 3),
            zk_retry_delay=retry_delay,
            device_serial=os.getenv("ZK_DEVICE_SERIAL", "CLXQ2221060108").strip(),
            mysql_host=os.getenv("MYSQL_HOST", "127.0.0.1").strip(),
            mysql_port=_int_env("MYSQL_PORT", 3306),
            mysql_user=os.getenv("MYSQL_USER", "root").strip(),
            mysql_password=os.getenv("MYSQL_PASSWORD", ""),
            mysql_database=os.getenv("MYSQL_DATABASE", "checador_digital").strip(),
            mysql_connection_timeout=_int_env("MYSQL_CONNECTION_TIMEOUT", 8),
        )

    def validar_para_terminal(self) -> None:
        if not self.zk_ip:
            raise ValueError(
                "Falta ZK_IP. Configura la IP fija del reloj en hardware/.env."
            )
        if not 1 <= self.zk_port <= 65535:
            raise ValueError("ZK_PORT debe estar entre 1 y 65535.")
        if self.zk_retries < 1:
            raise ValueError("ZK_RETRIES debe ser al menos 1.")
        if not self.device_serial:
            raise ValueError("Falta ZK_DEVICE_SERIAL en hardware/.env.")

    def validar_para_mysql(self) -> None:
        if not self.mysql_host or not self.mysql_user or not self.mysql_database:
            raise ValueError(
                "Completa MYSQL_HOST, MYSQL_USER y MYSQL_DATABASE en hardware/.env."
            )

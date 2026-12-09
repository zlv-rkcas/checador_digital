"""Punto de entrada. Ejecutar desde la raíz del proyecto: python -m hardware.main."""

import argparse
import json
import logging
import sys

from .config import Settings
from .red import diagnosticar
from .sincronizador import sincronizar


def configurar_logs() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def main() -> int:
    configurar_logs()
    parser = argparse.ArgumentParser(
        description="Conector de checadas ZKTeco por red usando pyzk."
    )
    acciones = parser.add_mutually_exclusive_group(required=True)
    acciones.add_argument("--diagnostico", action="store_true", help="Probar ping y puerto TCP 4370.")
    acciones.add_argument("--sincronizar", action="store_true", help="Descargar usuarios/marcas y guardar en MySQL.")
    args = parser.parse_args()

    try:
        settings = Settings.from_env()
        settings.validar_para_terminal()

        if args.diagnostico:
            resultado = diagnosticar(
                settings.zk_ip,
                settings.zk_port,
                timeout=settings.zk_timeout,
            )
            print(json.dumps(resultado, ensure_ascii=False, indent=2))
            if not resultado["listo_para_pyzk"]:
                print("El puerto TCP no está disponible. Revisa IP, cable, red y puerto del reloj.")
                return 2
            print("Puerto accesible. Ya puedes probar la conexión pyzk.")
            return 0

        resultado = sincronizar(settings)
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
        print("SINCRONIZACIÓN CONFIRMADA EN MYSQL. No se borró ninguna marca del reloj.")
        return 0

    except Exception as exc:
        logging.getLogger(__name__).exception("El proceso no terminó correctamente: %s", exc)
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

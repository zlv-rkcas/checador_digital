import unittest
from datetime import datetime
from types import SimpleNamespace

from hardware.normalizador import normalizar_asistencia, normalizar_usuario


class TestNormalizadorHardware(unittest.TestCase):
    def test_normalizar_usuario(self):
        usuario = SimpleNamespace(
            uid=12, user_id="EMP012", name="Ana", privilege=0,
            group_id="A", card=12345,
        )
        resultado = normalizar_usuario(usuario)
        self.assertEqual(resultado["uid_dispositivo"], 12)
        self.assertEqual(resultado["id_usuario"], "EMP012")
        self.assertEqual(resultado["nombre"], "Ana")

    def test_normalizar_asistencia_entrada(self):
        marca = SimpleNamespace(
            uid=12,
            user_id="EMP012",
            timestamp=datetime(2026, 12, 9, 7, 30, 15),
            status=1,
            punch=0,
        )
        resultado = normalizar_asistencia(marca, "Ana")
        self.assertEqual(resultado["id_usuario"], "EMP012")
        self.assertEqual(resultado["fecha_hora"], "2026-12-09 07:30:15")
        self.assertEqual(resultado["tipo_marca"], "entrada")
        self.assertEqual(resultado["verificacion_codigo"], 1)

    def test_codigo_desconocido_se_conserva(self):
        marca = {
            "uid": 8,
            "user_id": "8",
            "timestamp": "2026-12-09 08:00:00",
            "status": 9,
            "punch": 99,
        }
        resultado = normalizar_asistencia(marca)
        self.assertEqual(resultado["tipo_marca_codigo"], 99)
        self.assertEqual(resultado["tipo_marca"], "sin_clasificar")


if __name__ == "__main__":
    unittest.main()


class LectorHuella:
    def __init__(self, sdk=None):
        self.sdk = sdk

    def registrar(self, id_usuario):
        if self.sdk is None:
            raise RuntimeError(
                "SDK del lector no configurado"
            )

        return self.sdk.registrar(id_usuario)

    def verificar(self):
        if self.sdk is None:
            raise RuntimeError(
                "SDK del lector no configurado"
            )

        return self.sdk.verificar()


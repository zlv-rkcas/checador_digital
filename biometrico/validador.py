
from .face_id import extraer_rostro, comparar_rostros


def registrar_rostro(imagen_bytes):
    """Genera la plantilla numérica para guardar en la BD."""

    vector = extraer_rostro(imagen_bytes)

    return vector.tolist()


def verificar_rostro(imagen_bytes, usuarios):
    """
    usuarios:
    [
        {
            "id_usuario": 15,
            "plantilla": [valores del vector]
        }
    ]
    """

    try:
        vector = extraer_rostro(imagen_bytes)

        for usuario in usuarios:
            coincide = comparar_rostros(
                usuario["plantilla"],
                vector
            )

            if coincide:
                return {
                    "reconocido": True,
                    "id_usuario": usuario["id_usuario"]
                }

        return {"reconocido": False}

    except Exception:
        return {"reconocido": False}

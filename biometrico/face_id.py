
import cv2
import numpy as np
import face_recognition


def extraer_rostro(imagen_bytes):
    """Obtiene el vector numérico de un rostro."""

    buffer = np.frombuffer(imagen_bytes, dtype=np.uint8)
    imagen = cv2.imdecode(buffer, cv2.IMREAD_COLOR)

    if imagen is None:
        raise ValueError("Imagen inválida")

    rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

    ubicaciones = face_recognition.face_locations(rgb)

    if len(ubicaciones) != 1:
        raise ValueError("Debe existir exactamente un rostro")

    vectores = face_recognition.face_encodings(
        rgb, ubicaciones
    )

    if not vectores:
        raise ValueError("No se pudo extraer el rostro")

    return vectores[0]


def comparar_rostros(vector_guardado, vector_capturado,
                     tolerancia=0.48):
    distancia = np.linalg.norm(
        np.asarray(vector_guardado) -
        np.asarray(vector_capturado)
    )

    return bool(distancia <= tolerancia)


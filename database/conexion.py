import mysql.connector
from mysql.connector import Error


def crear_conexion():
    """Establece y devuelve la conexión a la base de datos MySQL."""
    conexion = None
    try:
        conexion = mysql.connector.connect(
            host="localhost",  # Cambia si tu servidor no es local
            user="root",  # Tu usuario de MySQL (por defecto 'root' en XAMPP)
            password="",  # Tu contraseña de MySQL (vacía por defecto en XAMPP)
            database="control_asistencia",
        )
        if conexion.is_connected():
            print("Conexión exitosa a la base de datos MySQL.")
            return conexion

    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
        return None


# Bloque de prueba para verificar que funciona al ejecutar este archivo directamente
if __name__ == "__main__":
    db = crear_conexion()
    if db:
        db.close()
        print("Conexión cerrada.")
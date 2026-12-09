import mysql.connector
from mysql.connector import Error


def crear_conexion():
    """Establece y devuelve la conexión a la base de datos MySQL."""
    conexion = None
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="control_asistencia"
        )
        if conexion.is_connected():
            print("Conexión exitosa a la base de datos MySQL.")
            return conexion
    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
        return None


if __name__ == "__main__":
    db = crear_conexion()
    if db:
        db.close()
        print("Conexión cerrada.")

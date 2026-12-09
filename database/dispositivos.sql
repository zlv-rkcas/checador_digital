USE control_asistencia;

CREATE TABLE IF NOT EXISTS dispositivos (
    id_dispositivo INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    marca VARCHAR(50) NOT NULL,
    modelo VARCHAR(100),
    numero_serie VARCHAR(100),
    direccion_ip VARCHAR(45),
    puerto INT DEFAULT 4370,
    ubicacion VARCHAR(150),
    estado ENUM('Conectado', 'Desconectado') DEFAULT 'Desconectado',
    ultima_sincronizacion DATETIME NULL
);\n
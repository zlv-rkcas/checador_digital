CREATE DATABASE IF NOT EXISTS control_asistencia;
USE control_asistencia;

-- 1. Tabla de Personal
CREATE TABLE personal (
    id_personal INT AUTO_INCREMENT PRIMARY KEY,
    nombre_completo VARCHAR(150) NOT NULL,
    numero_identificacion VARCHAR(50) NOT NULL UNIQUE,
    puesto ENUM('Docente', 'Administrativo') NOT NULL
);

-- 2. Tabla de Horarios (relacionada con el personal)
CREATE TABLE horarios (
    id_horario INT AUTO_INCREMENT PRIMARY KEY,
    id_personal INT NOT NULL,
    dia_semana ENUM('Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado') NOT NULL,
    hora_entrada TIME NOT NULL,
    hora_salida TIME NOT NULL,
    FOREIGN KEY (id_personal) REFERENCES personal(id_personal) ON DELETE CASCADE
);

-- 3. Tabla de Asistencias
CREATE TABLE asistencias (
    id_asistencia INT AUTO_INCREMENT PRIMARY KEY,
    id_personal INT NOT NULL,
    nombre VARCHAR(150) NOT NULL,
    fecha DATE NOT NULL,
    hora TIME NOT NULL,
    movimiento ENUM('Entrada', 'Salida') NOT NULL,
    FOREIGN KEY (id_personal) REFERENCES personal(id_personal) ON DELETE CASCADE

    -- 4. Tabla de dispositivos biométricos
CREATE TABLE IF NOT EXISTS dispositivos (
    id_dispositivo INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    marca VARCHAR(50) NOT NULL,
    modelo VARCHAR(100),
    numero_serie VARCHAR(100),
    direccion_ip VARCHAR(45),
    puerto INT DEFAULT 4370,
    ubicacion VARCHAR(150),
    estado ENUM('Conectado', 'Desconectado') 
        DEFAULT 'Desconectado',
    ultima_sincronizacion DATETIME NULL
);

);
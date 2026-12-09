-- Ejecuta este archivo dentro de la base de datos que utilizará el checador.
-- No elimina ni modifica tablas existentes.

CREATE TABLE IF NOT EXISTS zk_usuarios (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    dispositivo_serie VARCHAR(80) NOT NULL,
    uid_dispositivo INT UNSIGNED NOT NULL,
    id_usuario VARCHAR(80) NOT NULL DEFAULT '',
    nombre VARCHAR(150) NOT NULL DEFAULT '',
    privilegio_codigo SMALLINT NULL,
    grupo VARCHAR(40) NOT NULL DEFAULT '',
    tarjeta VARCHAR(80) NOT NULL DEFAULT '',
    actualizado_en TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_zk_usuario_dispositivo (dispositivo_serie, uid_dispositivo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS zk_asistencias (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    dispositivo_serie VARCHAR(80) NOT NULL,
    uid_dispositivo INT UNSIGNED NOT NULL,
    id_usuario VARCHAR(80) NOT NULL DEFAULT '',
    nombre_usuario VARCHAR(150) NOT NULL DEFAULT '',
    fecha_hora DATETIME NOT NULL,
    verificacion_codigo SMALLINT NOT NULL DEFAULT -1 COMMENT 'Código original pyzk status; -1 significa no informado',
    tipo_marca_codigo SMALLINT NOT NULL DEFAULT -1 COMMENT 'Código original pyzk punch; -1 significa no informado',
    tipo_marca VARCHAR(40) NOT NULL DEFAULT 'sin_clasificar',
    datos_originales JSON NOT NULL,
    descargado_en TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_zk_marca (dispositivo_serie, uid_dispositivo, fecha_hora, verificacion_codigo, tipo_marca_codigo),
    KEY idx_zk_marca_usuario_fecha (id_usuario, fecha_hora),
    KEY idx_zk_marca_fecha (fecha_hora)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

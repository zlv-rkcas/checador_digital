# Módulo de hardware ZKTeco (`pyzk`)

Este módulo se coloca en la raíz del proyecto `checador_digital/`, al mismo nivel que `biometrico/`, `config/`, `database/`, `frontend/`, `tests/`, `main.py` y `requirements.txt`.

## Qué hace

- Diagnostica la IP del reloj mediante ping ICMP y comprueba el puerto TCP 4370.
- Se conecta por TCP con `pyzk` (`from zk import ZK`).
- Descarga usuarios (`get_users`) y registros de asistencia (`get_attendance`).
- Normaliza UID, ID visible, nombre, fecha/hora, código de verificación y tipo de marca.
- Reintenta cuando hay fallos de red o el terminal no responde.
- Guarda primero un respaldo JSON local y después confirma el guardado del lote en MySQL mediante `COMMIT`.
- No contiene llamadas a `clear_attendance`, `clear_data`, `delete_user` ni `disable_device`.

> La compatibilidad final depende del modelo/firmware exacto y de que el protocolo ZK esté habilitado. La etiqueta de tu equipo identifica marca ZKTeco y funciones de cara/tarjeta/huella, pero no muestra claramente el modelo comercial; por eso se debe probar la conexión con el equipo real.

## Estructura que debes copiar

```text
checador_digital/
├── hardware/
│   ├── __init__.py
│   ├── config.py
│   ├── red.py
│   ├── zk_client.py
│   ├── normalizador.py
│   ├── mysql_repository.py
│   ├── sincronizador.py
│   ├── main.py
│   ├── schema.sql
│   ├── .env.example
│   ├── requirements-hardware.txt
│   └── exports/
└── tests/
    └── test_hardware_normalizador.py
```

## Instalación en Windows / Python 3.13

Abre CMD en la carpeta raíz `checador_digital` y activa el entorno virtual que usa el proyecto (si todavía no tienes uno, créalo):

```bat
py -3.13 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r hardware\requirements-hardware.txt
```

Estas dependencias son para ZKTeco + MySQL. Este módulo **no necesita `dlib` ni `face-recognition`**; no instales esas librerías para esta tarea de hardware.

## Configuración del reloj

1. Conecta el reloj y la computadora a la misma red local, preferentemente al mismo switch/router.
2. En el reloj entra al menú de comunicación/red (el nombre exacto cambia por modelo), abre Ethernet/TCP-IP y configura una IP fija disponible en la misma subred que la PC, máscara correcta y gateway de la red.
3. Evita una dirección que ya use otro equipo. Lo ideal es reservar la IP en el router o asignar una IP fuera del rango DHCP, coordinado con quien administra la red.
4. Confirma que el puerto de comunicación TCP sea `4370` y que la clave de comunicación (Comm Key) coincida con `ZK_PASSWORD`.
5. En la PC ejecuta `ipconfig` para conocer su IPv4, máscara y puerta de enlace. No copies la IP de ejemplo sin revisar la red.

**Importante:** `ping` no tiene puertos. El programa hace dos comprobaciones distintas: ping ICMP a la IP y una conexión TCP real al puerto 4370.

## Configuración del módulo

Copia `hardware/.env.example` como `hardware/.env` y edita los valores:

```bat
copy hardware\.env.example hardware\.env
```

Ajusta `ZK_IP` a la IP fija real del reloj. Confirma que `ZK_DEVICE_SERIAL` coincide con el número de serie que muestra el menú de información del dispositivo. Completa también el usuario, contraseña y base de datos MySQL.

## Preparar MySQL

1. Crea o selecciona la base de datos indicada en `MYSQL_DATABASE`.
2. Abre `hardware/schema.sql` en MySQL Workbench o phpMyAdmin y ejecútalo dentro de esa base. Solo crea las tablas `zk_usuarios` y `zk_asistencias` si no existen; no borra tablas.
3. Verifica que `MYSQL_USER` tenga permisos `SELECT`, `INSERT` y `UPDATE` sobre esas tablas.

## Ejecutar

Desde la raíz `checador_digital`:

```bat
python -m hardware.main --diagnostico
```

Si aparece `listo_para_pyzk: true`, prueba la descarga completa:

```bat
python -m hardware.main --sincronizar
```

El resumen final debe incluir `mysql_confirmado: true`. Se genera también un respaldo `hardware/exports/descarga_zkteco_*.json`.

## Probar normalizador sin conectar el reloj

```bat
python -m unittest discover -s tests -p "test_hardware_normalizador.py" -v
```

## Seguridad de los datos

- Los respaldos JSON y el archivo `.env` están excluidos de Git mediante `hardware/.gitignore`.
- Los registros son datos personales de asistencia: limita permisos y no publiques los respaldos.
- La descarga es de solo lectura. El programa no limpia ni borra la memoria del reloj, incluso después de guardar en MySQL. Conserva esta protección durante pruebas; la limpieza debe ser un procedimiento separado, autorizado y respaldado.
- El campo `status` de pyzk se conserva como `verificacion_codigo`; el campo `punch` se conserva como `tipo_marca_codigo`. Se mantiene el código original para que el significado pueda validarse con el modelo/firmware concreto.

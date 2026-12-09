# checador_digital

Proyecto del checador digital. La carpeta `hardware/` contiene la integracion de red con el reloj ZKTeco mediante `pyzk` (ROL 2). Se conserva la estructura existente del proyecto; el modulo `hardware/` queda al mismo nivel que `biometrico/`, `config/`, `database/`, `frontend/` y `tests/`.

## Estructura relevante

```text
checador_digital/
├── .venv/                 # entorno local (no se comparte en ZIP/Git)
├── backend/
├── biometrico/
├── config/
├── database/
├── frontend/
├── hardware/              # integracion ZKTeco (ROL 2)
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

## Instalar dependencias

Desde esta carpeta, con el entorno virtual activado:

```bat
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Configurar el reloj

1. Copia `hardware/.env.example` a `hardware/.env`.
2. Cambia `ZK_IP` por la IP fija real asignada en el reloj. `192.168.1.201` es solo un ejemplo.
3. Confirma que el puerto sea `4370` y que `ZK_PASSWORD` coincida con la Comm Key configurada en el equipo.
4. El número de serie de la etiqueta compartida se dejó como `CLXQ2221060108`; confirma el valor en el menú de información del reloj.
5. Configura los datos de MySQL en el mismo archivo `hardware/.env`.

No compartas `hardware/.env` ni los JSON de `hardware/exports/`: pueden contener credenciales o datos personales de asistencia.

## Preparar la base de datos

Crea/selecciona la base indicada en `MYSQL_DATABASE` y ejecuta `hardware/schema.sql` en MySQL/MariaDB. El script solo crea las tablas `zk_usuarios` y `zk_asistencias` si todavía no existen.

## Diagnosticar red

```bat
python -m hardware.main --diagnostico
```

El diagnóstico prueba ping ICMP y conexión TCP al puerto 4370. El ping puede estar bloqueado por la red; la comprobación TCP es la que determina si `pyzk` puede intentar conectarse.

## Descargar usuarios y checadas

```bat
python -m hardware.main --sincronizar
```

La sincronización descarga usuarios y marcas, las normaliza, guarda un respaldo JSON y confirma la transacción de MySQL. El módulo no limpia ni elimina registros del reloj. No llama a `disable_device()`, para no bloquear las checadas mientras se ejecuta.

## Pruebas locales

```bat
python -m unittest discover -s tests -p "test_hardware_normalizador.py" -v
```

La prueba unitaria valida la normalización sin requerir conexión al dispositivo. La prueba final de comunicación y descarga debe realizarse en la misma red que el reloj físico.

# Rol 4 – Frontend y reportes del checador

## Integración
- Se reutiliza `database/conexion.py` y `crear_conexion()` existente.
- La base debe ser `control_asistencia`.
- No se crea otra conexión ni otra base de datos.
- Se agregan consultas para `personal`, `horarios`, `asistencias` y `dispositivos`.

## Requisitos de schema
Se espera que `personal` tenga: `id_personal`, `nombre_completo`, `numero_identificacion`, `puesto`.
`horarios`: `id_horario`, `id_personal`, `dia_semana`, `hora_entrada`, `hora_salida`.
`asistencias`: `id_asistencia`, `id_personal`, `nombre`, `fecha`, `hora`, `movimiento`.
`dispositivos`: la tabla adicional propuesta con `id_dispositivo`, `nombre`, `marca`,
`modelo`, `numero_serie`, `direccion_ip`, `puerto`, `ubicacion`, `estado`,
`ultima_sincronizacion`.

## Instalación
1. Inicia MySQL desde XAMPP.
2. Conserva tu `database/conexion.py`.
3. Ejecuta `pip install -r requirements.txt`.
4. Ejecuta `python main.py`.

## Nota sobre ZKTeco
El botón prueba la comunicación con el equipo por IP/puerto usando `pyzk`.
Para importar marcaciones reales hay que confirmar el modelo exacto, IP,
protocolo habilitado y formato que entrega el firmware. La foto identifica
marca y número de serie, pero no muestra la IP. El botón no simula huellas.

## Nota sobre reportes
Asistencia/retardo se calcula comparando la primera entrada registrada con
la hora programada. Falta se calcula cuando existe horario y no hay entrada.
Se consideran los días configurados en `horarios`; no se inventan horarios.\n
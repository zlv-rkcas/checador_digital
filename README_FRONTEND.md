# Frontend del sistema de checador (PyQt6)

## Archivos
- `main.py`: inicia la aplicación y contiene el menú principal.
- `frontend/checador.py`: pantalla del checador y simulación de acceso.
- `frontend/panel_admin.py`: registro de personal con número de identificación, horarios y asistencias.
- `frontend/estilos.py`: colores y estilos visuales.
- `frontend/reloj.py`: reloj que se actualiza cada segundo.
- `frontend/__init__.py`: identifica `frontend` como paquete de Python.

## Instalación
Desde la terminal, en la carpeta raíz del proyecto:

```bash
py -m pip install -r requirements.txt
```

## Ejecución
```bash
py main.py
```

## Nota
El formulario solicita nombre, número de identificación y puesto; no solicita correo electrónico. El número de identificación debe ser único. La cámara y la huella son elementos visuales de demostración. Los datos se mantienen en memoria mientras la aplicación está abierta; todavía no se conectan a la base de datos ni al backend del equipo.

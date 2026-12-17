# Gestor de Tareas

Aplicación de consola en Python para gestionar tareas. Las tareas se guardan
en un archivo CSV, y el programa permite crear copias de seguridad (backups)
con fecha y hora.

Trabajo Final de Programación 1, carrera de Infraestructura.

## Funcionalidades

- **Ver tareas** en una tabla con colores según prioridad y estado.
- **Agregar tareas** con título, descripción y prioridad (Alta, Media o Baja).
  El ID y la fecha de creación se asignan automáticamente.
- **Completar tareas** a partir de su ID.
- **Eliminar tareas** a partir de su ID.
- **Crear backups** del archivo de tareas en la carpeta `backup/`, con un
  nombre que incluye la fecha y la hora (no se pisan entre sí).
- **Registro de actividad** en `gestor_tareas.log` (qué se agregó, completó,
  eliminó y cuándo, además de los errores).

## Estructura del proyecto

```
Proyecto_Final_Python/
├── main.py            # Interfaz de consola: menú y diálogo con el usuario
├── tareas.py          # Módulo propio: lógica y manejo del archivo CSV
├── requirements.txt   # Librerías externas necesarias
├── README.md          # Este archivo
└── .gitignore         # Archivos que no se suben a GitHub
```

Al usar el programa se generan automáticamente:

- `tareas.csv`: los datos de las tareas.
- `backup/`: las copias de seguridad.
- `gestor_tareas.log`: el registro de actividad.

## Requisitos

- Python 3.10 o superior (se usa `match`/`case`).
- Las librerías externas de `requirements.txt`:
  - [colorama](https://pypi.org/project/colorama/): colores en la consola,
    compatible con Windows, Linux y macOS.
  - [tabulate](https://pypi.org/project/tabulate/): muestra las tareas
    como tabla.

Módulos de la librería estándar utilizados: `csv`, `logging`, `shutil`,
`datetime` y `pathlib`.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/Iancho45/Proyecto_Final_Python.git
cd Proyecto_Final_Python
```

### 2. Crear el entorno virtual

El entorno virtual (`venv`) es una carpeta aislada con su propia copia de
Python y sus propias librerías. Así las dependencias de este proyecto no se
mezclan con las de otros proyectos ni con las del sistema, y cualquier
persona que clone el repositorio instala exactamente las mismas versiones.

```bash
python -m venv .venv
```

> En Linux o macOS puede ser necesario usar `python3` en lugar de `python`.

### 3. Activar el entorno virtual

| Sistema | Comando |
|---|---|
| Windows (CMD) | `.venv\Scripts\activate` |
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Linux / macOS | `source .venv/bin/activate` |

Cuando está activo, el nombre `(.venv)` aparece al comienzo de la línea de
la terminal.

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Ejecutar el programa

```bash
python main.py
```

Para salir del entorno virtual al terminar: `deactivate`.

## Ejemplo de uso

```
--- MENÚ PRINCIPAL ---
1) Ver tareas
2) Agregar tarea
3) Eliminar tarea
4) Completar tarea
5) Crear backup
6) Salir
----------------------
Seleccione una opción: 2

Título: Comprar cables
Descripción: UTP cat 6, 20 metros
Prioridad (Alta, Media, Baja): alta
Tarea agregada con ID 1.
```

Ver las tareas (opción 1):

```
╭──────┬───────────────────┬──────────────────────┬─────────────┬────────────┬──────────────────╮
│   ID │ Título            │ Descripción          │ Prioridad   │ Estado     │ Creada           │
├──────┼───────────────────┼──────────────────────┼─────────────┼────────────┼──────────────────┤
│    1 │ Comprar cables    │ UTP cat 6, 20 metros │ Alta        │ Completada │ 16/12/2026 13:23 │
│    2 │ Configurar router │ VLAN de invitados    │ Media       │ Pendiente  │ 16/12/2026 13:23 │
╰──────┴───────────────────┴──────────────────────┴─────────────┴────────────┴──────────────────╯
```

Crear un backup (opción 5):

```
Backup creado en: .../Proyecto_Final_Python/backup/tareas_backup_20261216_132356.csv
```

La prioridad se puede escribir en mayúsculas o minúsculas (`alta`, `ALTA` o
`Alta`). Si se ingresa una opción, prioridad o ID inválido, el programa
avisa y vuelve al menú sin cerrarse.

## Formato del archivo de datos

`tareas.csv` tiene una fila de encabezado y una fila por tarea:

```csv
id,titulo,descripcion,prioridad,estado,fecha_creacion
1,Comprar cables,"UTP cat 6, 20 metros",Alta,Completada,16/12/2026 13:23
```

Se usa el módulo `csv`, que agrega comillas cuando un texto contiene comas,
así una descripción con comas no rompe el archivo.

## Buenas prácticas aplicadas

- **PEP 8:** nombres en `snake_case`, constantes en MAYÚSCULAS, líneas de
  menos de 80 caracteres e imports ordenados.
- **PEP 257:** cada módulo y cada función tiene su docstring.
- **Modularización:** `tareas.py` trabaja solo con los datos y `main.py`
  solo con el usuario.
- **Manejo de errores:** validaciones con `ValueError` y errores de archivo
  con `OSError`, sin que el programa se cierre.
- **Entorno virtual y `requirements.txt`** para que el proyecto se pueda
  instalar igual en cualquier computadora.

## Autor

Ian Osses · Programación 1 (jueves) · Profesor Juan Pablo Sosa

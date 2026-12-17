"""Módulo de gestión de tareas.

Contiene la lógica para leer, guardar, agregar, eliminar y completar
tareas almacenadas en un archivo CSV, y para crear copias de seguridad
(backups) de ese archivo.

Este módulo no interactúa con el usuario (no usa input ni print):
solo trabaja con los datos. La interfaz de consola está en main.py.
"""

import csv
import logging
import shutil
from datetime import datetime
from pathlib import Path

# Las rutas se calculan a partir de la ubicación de este archivo, así el
# programa funciona sin importar desde qué carpeta se lo ejecute.
CARPETA_BASE = Path(__file__).resolve().parent
ARCHIVO_TAREAS = CARPETA_BASE / "tareas.csv"
CARPETA_BACKUP = CARPETA_BASE / "backup"

# Tuplas: valores fijos que no deben cambiar durante la ejecución.
CAMPOS = ("id", "titulo", "descripcion", "prioridad", "estado",
          "fecha_creacion")
PRIORIDADES = ("Alta", "Media", "Baja")

ESTADO_PENDIENTE = "Pendiente"
ESTADO_COMPLETADA = "Completada"
FORMATO_FECHA = "%d/%m/%Y %H:%M"

logger = logging.getLogger(__name__)


def asegurar_archivo():
    """Crea el archivo de tareas con su encabezado si todavía no existe."""
    if not ARCHIVO_TAREAS.exists():
        guardar_tareas([])
        logger.info("Se creó el archivo %s", ARCHIVO_TAREAS.name)


def cargar_tareas():
    """Lee todas las tareas del archivo CSV.

    Returns:
        list[dict]: Lista de tareas. Cada tarea es un diccionario cuyas
        claves son los nombres definidos en CAMPOS.
    """
    asegurar_archivo()
    with open(ARCHIVO_TAREAS, "r", encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def guardar_tareas(tareas):
    """Sobrescribe el archivo CSV con la lista de tareas recibida.

    Args:
        tareas (list[dict]): Tareas a guardar.
    """
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(tareas)


def generar_id(tareas):
    """Calcula el próximo ID libre: el mayor ID existente más uno.

    Args:
        tareas (list[dict]): Tareas cargadas actualmente.

    Returns:
        str: El nuevo ID, como texto.
    """
    ids = [int(tarea["id"]) for tarea in tareas if tarea["id"].isdigit()]
    return str(max(ids, default=0) + 1)


def normalizar_opcion(valor, opciones_validas):
    """Valida un texto contra las opciones permitidas, sin importar mayúsculas.

    Args:
        valor (str): Texto ingresado por el usuario.
        opciones_validas (tuple[str]): Opciones permitidas.

    Returns:
        str: La opción tal como está escrita en opciones_validas.

    Raises:
        ValueError: Si el valor no coincide con ninguna opción.
    """
    for opcion in opciones_validas:
        if valor.strip().lower() == opcion.lower():
            return opcion
    raise ValueError(
        f"'{valor}' no es válido. Opciones: {', '.join(opciones_validas)}."
    )


def buscar_tarea(tareas, id_tarea):
    """Busca una tarea por su ID.

    Args:
        tareas (list[dict]): Lista donde buscar.
        id_tarea (str): ID de la tarea buscada.

    Returns:
        dict | None: La tarea encontrada, o None si no existe.
    """
    for tarea in tareas:
        if tarea["id"] == id_tarea.strip():
            return tarea
    return None


def agregar_tarea(titulo, descripcion, prioridad):
    """Agrega una tarea nueva en estado 'Pendiente'.

    El ID y la fecha de creación se generan automáticamente.

    Args:
        titulo (str): Título de la tarea (obligatorio).
        descripcion (str): Descripción de la tarea.
        prioridad (str): 'Alta', 'Media' o 'Baja' (sin importar mayúsculas).

    Returns:
        dict: La tarea creada.

    Raises:
        ValueError: Si el título está vacío o la prioridad no es válida.
    """
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("El título no puede estar vacío.")
    prioridad = normalizar_opcion(prioridad, PRIORIDADES)

    tareas = cargar_tareas()
    nueva_tarea = {
        "id": generar_id(tareas),
        "titulo": titulo,
        "descripcion": descripcion.strip(),
        "prioridad": prioridad,
        "estado": ESTADO_PENDIENTE,
        "fecha_creacion": datetime.now().strftime(FORMATO_FECHA),
    }
    tareas.append(nueva_tarea)
    guardar_tareas(tareas)
    logger.info("Tarea %s agregada: %s", nueva_tarea["id"], titulo)
    return nueva_tarea


def eliminar_tarea(id_tarea):
    """Elimina la tarea con el ID indicado.

    Args:
        id_tarea (str): ID de la tarea a eliminar.

    Returns:
        bool: True si se eliminó, False si no existía.
    """
    tareas = cargar_tareas()
    tarea = buscar_tarea(tareas, id_tarea)
    if tarea is None:
        return False

    tareas.remove(tarea)
    guardar_tareas(tareas)
    logger.info("Tarea %s eliminada", tarea["id"])
    return True


def completar_tarea(id_tarea):
    """Marca como 'Completada' la tarea con el ID indicado.

    Args:
        id_tarea (str): ID de la tarea a completar.

    Returns:
        bool: True si se marcó, False si no existía.
    """
    tareas = cargar_tareas()
    tarea = buscar_tarea(tareas, id_tarea)
    if tarea is None:
        return False

    tarea["estado"] = ESTADO_COMPLETADA
    guardar_tareas(tareas)
    logger.info("Tarea %s completada", tarea["id"])
    return True


def crear_backup():
    """Copia el archivo de tareas a la carpeta 'backup'.

    El nombre de la copia incluye la fecha y la hora, por ejemplo
    tareas_backup_20261216_131500.csv, así nunca se pisa un backup anterior.

    Returns:
        Path: Ruta del archivo de backup creado.
    """
    asegurar_archivo()
    CARPETA_BACKUP.mkdir(exist_ok=True)

    fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta_backup = CARPETA_BACKUP / f"tareas_backup_{fecha_hora}.csv"
    shutil.copy2(ARCHIVO_TAREAS, ruta_backup)

    logger.info("Backup creado: %s", ruta_backup.name)
    return ruta_backup

"""Gestor de Tareas: programa principal.

Muestra el menú en la consola y, según la opción elegida, llama a las
funciones del módulo propio ``tareas``.

Módulos externos utilizados:
    - colorama: colores en la consola (funciona en Windows, Linux y macOS).
    - tabulate: muestra las tareas en forma de tabla.
"""

import logging

from colorama import Fore, Style, init
from tabulate import tabulate

import tareas

ARCHIVO_LOG = tareas.CARPETA_BASE / "gestor_tareas.log"

# Diccionario: cada opción del menú con su descripción.
OPCIONES_MENU = {
    "1": "Ver tareas",
    "2": "Agregar tarea",
    "3": "Eliminar tarea",
    "4": "Completar tarea",
    "5": "Crear backup",
    "6": "Salir",
}

COLORES_PRIORIDAD = {"Alta": Fore.RED, "Media": Fore.YELLOW,
                     "Baja": Fore.GREEN}
COLORES_ESTADO = {"Pendiente": Fore.YELLOW, "Completada": Fore.GREEN}


def mostrar_exito(mensaje):
    """Muestra un mensaje en verde."""
    print(Fore.GREEN + mensaje)


def mostrar_error(mensaje):
    """Muestra un mensaje en rojo."""
    print(Fore.RED + mensaje)


def colorear(texto, colores):
    """Devuelve el texto con el color que le corresponde según el diccionario.

    Args:
        texto (str): Texto a colorear.
        colores (dict): Diccionario {texto: color de colorama}.

    Returns:
        str: El texto coloreado (o sin color si no está en el diccionario).
    """
    return colores.get(texto, "") + texto + Style.RESET_ALL


def mostrar_menu():
    """Imprime el menú principal a partir de OPCIONES_MENU."""
    print(Style.BRIGHT + "\n--- MENÚ PRINCIPAL ---")
    for numero, descripcion in OPCIONES_MENU.items():
        print(f"{numero}) {descripcion}")
    print("----------------------")


def opcion_ver_tareas():
    """Muestra todas las tareas en una tabla."""
    lista_tareas = tareas.cargar_tareas()
    if not lista_tareas:
        print(Fore.YELLOW + "No hay tareas cargadas.")
        return

    encabezados = ("ID", "Título", "Descripción", "Prioridad", "Estado",
                   "Creada")
    filas = [
        (
            tarea["id"],
            tarea["titulo"],
            tarea["descripcion"],
            colorear(tarea["prioridad"], COLORES_PRIORIDAD),
            colorear(tarea["estado"], COLORES_ESTADO),
            tarea["fecha_creacion"],
        )
        for tarea in lista_tareas
    ]
    print(tabulate(filas, headers=encabezados, tablefmt="rounded_outline"))


def opcion_agregar_tarea():
    """Pide los datos de una tarea nueva y la guarda."""
    titulo = input("Título: ")
    descripcion = input("Descripción: ")
    prioridad = input(f"Prioridad ({', '.join(tareas.PRIORIDADES)}): ")

    try:
        nueva_tarea = tareas.agregar_tarea(titulo, descripcion, prioridad)
    except ValueError as error:
        mostrar_error(str(error))
    else:
        mostrar_exito(f"Tarea agregada con ID {nueva_tarea['id']}.")


def opcion_eliminar_tarea():
    """Pide un ID y elimina esa tarea."""
    id_tarea = input("ID de la tarea a eliminar: ")
    if tareas.eliminar_tarea(id_tarea):
        mostrar_exito("Tarea eliminada correctamente.")
    else:
        mostrar_error(f"No existe una tarea con ID '{id_tarea}'.")


def opcion_completar_tarea():
    """Pide un ID y marca esa tarea como completada."""
    id_tarea = input("ID de la tarea a completar: ")
    if tareas.completar_tarea(id_tarea):
        mostrar_exito("Tarea marcada como completada.")
    else:
        mostrar_error(f"No existe una tarea con ID '{id_tarea}'.")


def opcion_crear_backup():
    """Crea un backup del archivo de tareas e informa dónde quedó."""
    ruta_backup = tareas.crear_backup()
    mostrar_exito(f"Backup creado en: {ruta_backup}")


def main():
    """Configura la consola y el registro, y ejecuta el menú principal."""
    init(autoreset=True)  # colorama: resetea el color después de cada print
    logging.basicConfig(
        filename=ARCHIVO_LOG,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
    )

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        print()

        try:
            match opcion:
                case "1":
                    opcion_ver_tareas()
                case "2":
                    opcion_agregar_tarea()
                case "3":
                    opcion_eliminar_tarea()
                case "4":
                    opcion_completar_tarea()
                case "5":
                    opcion_crear_backup()
                case "6":
                    print("Saliendo del programa...")
                    break
                case _:
                    mostrar_error("Opción no válida. Intente de nuevo.")
        except OSError as error:
            # Problemas de archivos: permisos, disco lleno, archivo abierto
            # en otro programa, etc.
            logging.exception("Error al acceder a los archivos")
            mostrar_error(f"Error al acceder a los archivos: {error}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma interrumpido por el usuario.")

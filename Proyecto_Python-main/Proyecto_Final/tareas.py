import csv
import logging
import os
from datetime import datetime



def AgregarTarea(id, titulo, descripcion, prioridad, estado):
    # cargamos el archivo tareas.csv 
    # y agregamos una nueva tarea al final del archivo

    archivo = 'Proyecto_Final/tareas.csv'
    fecha_creacion = datetime.now().strftime("%d/%m/%Y %H:%M")

    try:
        with open(archivo, "at", encoding='utf-8') as stream:
            print("Agregando tarea...")
            stream.write(f"{id},{titulo},{descripcion},{prioridad},{estado},{fecha_creacion}\n")

            print("Tarea agregada correctamente.")
            print("Cerrando archivo...")
    
    except Exception as e:
        print("Ocurrió un error al agregar la tarea:", e)




def EliminarTarea(id):
    # cargamos el archivo tareas.csv
    # y eliminamos la tarea con el id especificado
    # si no existe, no se hace nada

    archivo = 'Proyecto_Final/tareas.csv'
    tareas = []

    try:
        with open(archivo, "rt", encoding='utf-8') as stream:
            for linea in stream:
                tarea = linea.strip().split(',')
                if (tarea[0]) != id:
                    tareas.append(linea.strip())

        with open(archivo, "wt", encoding='utf-8') as stream:
            for tarea in tareas:
                stream.write(f"{tarea}\n")

        print("Tarea eliminada correctamente.")
    
    except Exception as e:
        print("Ocurrió un error al eliminar la tarea:", e)



def VerTareas():
    # cargamos el archivo tareas.csv
    # y mostramos todas las tareas

    archivo = 'Proyecto_Final/tareas.csv'

    try:
        with open(archivo, "rt", encoding='utf-8') as stream:
            print("-----TAREAS-----\n\n")
            
            for linea in stream:
                tarea = linea.strip().split(',')
                print(f"ID: {tarea[0]}")
                print(f"Título: {tarea[1]}")
                print(f"Descripción: {tarea[2]}")
                print(f"Prioridad: {tarea[3]}")
                print(f"Estado: {tarea[4]}")
                fecha = tarea[5] if len(tarea) > 5 else "N/D"
                print(f"Fecha de creación: {fecha}")
                print("---------------------")

    except Exception as e:
        print("Ocurrió un error al leer las tareas:", e)



def CompletarTarea(id):
    # cargamos el archivo tareas.csv
    # cambiamos el estado de la tarea con el id especificado a "Completada"
    # si no existe, no se hace nada

    archivo = 'Proyecto_Final/tareas.csv'
    tareas = []

    try:
        with open(archivo, "rt", encoding='utf-8') as stream:
            for linea in stream:
                tarea = linea.strip().split(',')
                if (tarea[0]) == id:
                    tarea[4] = "Completada"
                tareas.append(','.join(tarea))

        with open(archivo, "wt", encoding='utf-8') as stream:
            for tarea in tareas:
                stream.write(f"{tarea}\n")
        
        print("Tarea completada correctamente.")
    
    except Exception as e:
        print("Ocurrió un error al completar la tarea:", e)



def CrearBackup():
    # creamos (si no existe) una carpeta "backup"
    # y copiamos el contenido actual de tareas.csv
    # con un nombre que incluye la fecha y hora del backup

    archivo = 'Proyecto_Final/tareas.csv'
    carpeta_backup = 'Proyecto_Final/backup'

    try:
        # os.path.exists verifica si la carpeta ya existe
        if not os.path.exists(carpeta_backup):
            os.makedirs(carpeta_backup)  # crea la carpeta (y subcarpetas si hicieran falta)
            print("Carpeta 'backup' creada.")

        # armamos un nombre de archivo único con fecha y hora
        fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_backup = f"tareas_backup_{fecha_hora}.csv"
        ruta_backup = os.path.join(carpeta_backup, nombre_backup)

        with open(archivo, "rt", encoding='utf-8') as origen:
            contenido = origen.read()

        with open(ruta_backup, "wt", encoding='utf-8') as destino:
            destino.write(contenido)

        print(f"Backup creado correctamente en: {ruta_backup}")

    except Exception as e:
        print("Ocurrió un error al crear el backup:", e)
#importamos las funciones del módulo tareas
from tareas import AgregarTarea, EliminarTarea, VerTareas, CompletarTarea, CrearBackup


#Menu principal del programa
while True:
    print("\n---MENU PRINCIPAL---")
    print("1) Ver Tareas")
    print("2) Agregar Tarea")
    print("3) Eliminar Tarea")
    print("4) Completar Tarea")
    print("5) Crear Backup")
    print("6) Salir")
    print("---------------------")
    opcion = input("Seleccione una opción: ")
    print("")

    match opcion:
        # Utilizamos un case para cada opción del menú
        case "1":
            VerTareas()

        case "2":
            id = input("Ingrese el ID de la tarea: ")
            titulo = input("Ingrese el título de la tarea: ")
            descripcion = input("Ingrese la descripción de la tarea: ")
            prioridad = input("Ingrese la prioridad de la tarea (Alta, Media, Baja): ")
            estado = input("Ingrese el estado de la tarea (Pendiente, Completada): ")
            AgregarTarea(id, titulo, descripcion, prioridad, estado)

        case "3":
            id = input("Ingrese el ID de la tarea a eliminar: ")
            EliminarTarea(id)

        case "4":
            id = input("Ingrese el ID de la tarea a completar: ")
            CompletarTarea(id)


        case "5":
            CrearBackup()

        case "6":
            print("Saliendo del programa...")
            break

        case _:
            print("Opción no válida. Por favor, intente de nuevo.")
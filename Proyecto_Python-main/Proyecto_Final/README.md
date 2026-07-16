# Gestor de Tareas

Este proyecto es una aplicación de consola para gestionar tareas, con almacenamiento en un archivo CSV. Permite ver, agregar, eliminar y completar tareas, además de generar backups del archivo de datos. Cada archivo estara guardado con su fecha y horario en el que se subio, permitiendo un seguimiento seguro de trabajo, al igual que el BackUp.

El programa Permite:

- Agregar tareas con prioridad
- Marcar como completadas
- Eliminar
- Ver listado
- Permitir realizar un BackUp de tareas

Para seleccionar una opcion, marque el numero correspondiente a la opcion que muestra en pantalla (en caso de error, se volvera a mostrar las opciones)

Respete las Mayusculas en la opcion "Prioridades" y "Estados"


# Requisitos

- Python 3.10 o superior 
- No requiere librerías externas, solo módulos estándar (csv, os, datetime, logging)

blinker==1.9.0
certifi==2026.6.17
charset-normalizer==3.4.9
click==8.4.2
colorama==0.4.6
Flask==3.1.3
idna==3.18
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.3
numpy==2.5.1
requests==2.34.2
urllib3==2.7.0
Werkzeug==3.1.8

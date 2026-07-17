import json


def cargar_proyectos():
    try:
        with open("proyectos.json", "r") as archivo:
            return json.load(archivo)

    except FileNotFoundError:
        return {}


def guardar_proyectos(datos):
    with open("proyectos.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)


def crear_proyecto(nombre):

    proyectos = cargar_proyectos()

    proyectos[nombre] = {
        "estado": "activo",
        "tareas": [],
        "ultima_sesion": ""
    }

    guardar_proyectos(proyectos)

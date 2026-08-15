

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


def crear_proyectos(nombre):
    proyectos = cargar_proyectos()

    if nombre in proyectos:
        return False

    proyectos[nombre] = {
        "estado": "activo",
        "tareas": [],
        "ultima_sesion": ""
    }

    guardar_proyectos(proyectos)
    return True


def abrir_proyecto(nombre):
    proyectos = cargar_proyectos()

    if nombre not in proyectos:
        return False

    proyectos[nombre]["ultima_sesion"] = "activo"

    guardar_proyectos(proyectos)
    return True


def listar_proyectos():
    proyectos = cargar_proyectos()
    return list(proyectos.keys())


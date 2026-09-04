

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
def cargar_proyecto_activo():
    try:
        with open("proyecto_activo.json", "r") as archivo:
            return json.load(archivo)

    except FileNotFoundError:
        return {"activo": ""}


def guardar_proyecto_activo(nombre):
    datos = {
        "activo": nombre
    }

    with open("proyecto_activo.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)
def obtener_proyecto_activo():
    datos = cargar_proyecto_activo()
    return datos.get("activo", "")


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

   
    return True


def listar_proyectos():
    proyectos = cargar_proyectos()
    return list(proyectos.keys())

def agregar_tarea(nombre_proyecto, tarea):
    proyectos = cargar_proyectos()

    if nombre_proyecto not in proyectos:
        return False

    proyectos[nombre_proyecto]["tareas"].append(tarea)
    guardar_proyectos(proyectos)
    return True


def listar_tareas(nombre_proyecto):
    proyectos = cargar_proyectos()

    if nombre_proyecto not in proyectos:
        return None

    return proyectos[nombre_proyecto]["tareas"]


def completar_tarea(nombre_proyecto, indice):
    proyectos = cargar_proyectos()

    if nombre_proyecto not in proyectos:
        return False

    tareas = proyectos[nombre_proyecto]["tareas"]

    if indice < 0 or indice >= len(tareas):
        return False

    tareas.pop(indice)
    guardar_proyectos(proyectos)
    return True

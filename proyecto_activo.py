import json


def guardar_proyecto_activo(nombre):
    with open("proyecto_activo.json", "w") as archivo:
        json.dump({"activo": nombre}, archivo, indent=4)


def obtener_proyecto_activo():
    try:
        with open("proyecto_activo.json", "r") as archivo:
            datos = json.load(archivo)
            return datos.get("activo")
    except FileNotFoundError:
        return None


def limpiar_proyecto_activo():
    with open("proyecto_activo.json", "w") as archivo:
        json.dump({"activo": None}, archivo, indent=4)

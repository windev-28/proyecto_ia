import json


def cargar_usuario():
    try:
        with open("usuario.json", "r") as archivo:
            return json.load(archivo)

    except FileNotFoundError:
        return {}


def guardar_usuario(datos):
    with open("usuario.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)

def guardar_dato(clave, valor):
    datos = cargar_usuario()
    datos[clave] = valor
    guardar_usuario(datos)


def obtener_dato(clave):
    datos = cargar_usuario()
    return datos.get(clave)

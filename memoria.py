import json


def cargar_memoria():
    try:
        with open("memoria.json", "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []


def guardar_memoria(historial):

    archivo = open("memoria.json", "w")

    json.dump(historial, archivo)

    archivo.close()


def limpiar_memoria():

    historial = []

    historial.append({
        "role": "system",
        "content": """
Eres ArchAI.
Tu misión es ayudar a Felipe.
Responde siempre en español.
Eres experto en Linux Arch, programación Python e inteligencia artificial.
"""
    })

    return historial

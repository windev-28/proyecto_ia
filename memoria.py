import json


def cargar_memoria():
    try:
        with open("memoria.json", "r") as archivo:
            historial = json.load(archivo)
    except FileNotFoundError:
        return []

    # Ignoramos los mensajes "system" viejos que ya estén guardados
    return [m for m in historial if m["role"] != "system"]


def guardar_memoria(historial):
    # Guardamos solo la conversación, sin los mensajes "system"
    conversacion = [m for m in historial if m["role"] != "system"]

    with open("memoria.json", "w") as archivo:
        json.dump(conversacion, archivo, ensure_ascii=False, indent=2)


def limpiar_memoria():
    return []

import httpx
from ollama import chat, ResponseError
from memoria import cargar_memoria, guardar_memoria, limpiar_memoria
from config import NOMBRE, MODELO, MAX_HISTORIAL
from proyecto_activo import obtener_proyecto_activo

historial = cargar_memoria()


def crear_prompt_sistema(proyecto):
    if proyecto:
        contexto_proyecto = (
            f"Actualmente el usuario está trabajando "
            f"en el proyecto: {proyecto}."
        )
    else:
        contexto_proyecto = "Actualmente el usuario no tiene ningún proyecto activo."

    return {
        "role": "system",
        "content": f"""
Eres {NOMBRE}.
Eres un asistente personal.
Responde siempre en español.

Eres experto en:

* Arch Linux
* Python
* Inteligencia Artificial
* Git
* Desarrollo de software

Tu objetivo es ayudar al usuario a aprender, programar y construir proyectos.

{contexto_proyecto}
"""
    }


def cantidad_mensajes():
    return len(historial)


def reiniciar_memoria():
    global historial
    historial = limpiar_memoria()


def responder(pregunta):
    """Genera la respuesta en pedacitos (yield)."""
    proyecto = obtener_proyecto_activo()

    historial.append({"role": "user", "content": pregunta})

    if proyecto:
        nota = f"[Proyecto activo del usuario: {proyecto}]"
    else:
        nota = "[El usuario no tiene proyecto activo]"

    recientes = historial[-MAX_HISTORIAL:]
    ultimo = {"role": "user", "content": nota + "\n" + pregunta}
    mensajes = [crear_prompt_sistema(proyecto)] + recientes[:-1] + [ultimo]

    texto = ""

    try:
        flujo = chat(model=MODELO, messages=mensajes, stream=True)

        for trozo in flujo:
            parte = trozo["message"]["content"]
            texto += parte
            yield parte

    except (ConnectionError, httpx.RequestError):
        historial.pop()
        yield "No puedo conectarme con Ollama. ¿Está corriendo? Prueba: sudo systemctl start ollama"
        return
    except ResponseError as error:
        historial.pop()
        yield f"Ollama devolvió un error: {error}. ¿Descargaste el modelo? Prueba: ollama pull {MODELO}"
        return

    historial.append({"role": "assistant", "content": texto})
    guardar_memoria(historial)

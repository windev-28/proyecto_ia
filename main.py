from ollama import chat, ResponseError
from memoria import cargar_memoria, guardar_memoria, limpiar_memoria
from config import NOMBRE, VERSION, MODELO, MAX_HISTORIAL
from comandos import ejecutar_comando
from proyecto_activo import obtener_proyecto_activo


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


historial = cargar_memoria()

print("==================================")
print(f"         {NOMBRE} V{VERSION}")
print("==================================")
print(f"Memoria cargada: {len(historial)} mensajes")

while True:
    pregunta = input("\nTú: ")

    if pregunta.lower() == "/memoria":
        print(f"\nTengo {len(historial)} mensajes guardados.")
        continue

    if pregunta.lower() == "/ayuda":
        print("\n📖 Comandos disponibles:")
        print("")
        print("  /ayuda                 Mostrar esta ayuda")
        print("  /memoria               Ver mensajes guardados")
        print("  /limpiar               Reiniciar memoria")
        print("  /modelo                Ver modelo actual")
        print("  /version               Ver versión de ArchWin")
        print("  /editor                Ver editor favorito")
        print("")
        print("📂 PROYECTOS")
        print("  /proyectos             Listar proyectos")
        print("  /nuevo nombre          Crear un proyecto")
        print("  /abrir nombre          Abrir un proyecto")
        print("  /activo                Ver proyecto activo")
        print("")
        print("📋 TAREAS")
        print("  /tarea descripción     Agregar una tarea")
        print("  /tareas                Ver tareas del proyecto activo")
        print("  /completar número      Completar una tarea")
        print("")
        print("  salir                  Cerrar ArchWin")
        continue

    if pregunta.lower() == "/limpiar":
        historial = limpiar_memoria()
        print("\nMemoria reiniciada.")
        continue

    if pregunta.lower() == "salir":
        guardar_memoria(historial)
        break

    if ejecutar_comando(pregunta.lower()):
        continue

    proyecto_activo = obtener_proyecto_activo()

    historial.append({
        "role": "user",
        "content": pregunta
    })

    print(f"Enviando a {MODELO}...")

    mensajes = [crear_prompt_sistema(proyecto_activo)] + historial[-MAX_HISTORIAL:]

    try:
        respuesta = chat(
            model=MODELO,
            messages=mensajes
        )
    except ConnectionError:
        print("\nIA:\nNo puedo conectarme con Ollama. ¿Está corriendo?")
        print("Prueba: sudo systemctl start ollama")
        historial.pop()
        continue
    except ResponseError as error:
        print(f"\nIA:\nOllama devolvió un error: {error}")
        print(f"¿Descargaste el modelo? Prueba: ollama pull {MODELO}")
        historial.pop()
        continue

    texto = respuesta["message"]["content"]

    historial.append({
        "role": "assistant",
        "content": texto
    })

    guardar_memoria(historial)

    print("\nIA:")
    print(texto)

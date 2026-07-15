from ollama import chat
from memoria import cargar_memoria, guardar_memoria, limpiar_memoria
from config import NOMBRE, VERSION, MODELO, MAX_HISTORIAL
from usuario import obtener_dato
from comandos import ejecutar_comando

historial = cargar_memoria()

print("==================================")
print(f"         {NOMBRE} V{VERSION}")
print("==================================")
print(f"Memoria cargada: {len(historial)} mensajes")

historial.append({
    "role": "system",
    "content": """
Eres ArchWin.
Eres un asistente personal desarrollado por ArchWin.
Responde siempre en español.
Eres experto:

- Arch Linux
- Python
- Inteligencia Artificial
- Git
- Desarrollo de software

Tu objetivo es ayudar al usuario a aprender, programar y construir proyrctos.
"""
})

while True:
    pregunta = input("\nTú: ")

    if pregunta.lower() == "/memoria":
        print(f"\nTengo {len(historial)} mensajes guardados.")
        continue

    if pregunta.lower() == "/ayuda":
        print("\nComandos disponibles:")
        print("/ayuda")
        print("/memoria")
        print("salir")
        continue

    if pregunta.lower() == "/limpiar":
        historial = limpiar_memoria()

        historial.append({
            "role": "system",
            "content": """
Eres ArchWin.
Eres un asistente personal desarrollado por ArchWin.
Responde siempre en español.
Eres experto en:

- Arch Linux
- Python
- Inteligencia Artificial
- Git
- Desarrollo de software

"""
        })

        print("\nMemoria reiniciada.")
        continue


    if pregunta.lower() == "salir":
        guardar_memoria(historial)
        break

    historial.append({
        "role": "user",
        "content": pregunta
    })

    if ejecutar_comando(pregunta.lower()):
        continue

    print("Enviando a llama3...")

    respuesta = chat(
        model=MODELO,
        messages=historial[-MAX_HISTORIAL:]
    )

    texto = respuesta["message"]["content"]

    historial.append({
        "role": "assistant",
        "content": texto
    })

    print("\nIA:")
    print(texto)       

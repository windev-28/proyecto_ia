from ollama import chat
from memoria import cargar_memoria, guardar_memoria, limpiar_memoria

historial = cargar_memoria()

print("==================================")
print("         ArchAI v1.0")
print("==================================")
print(f"Memoria cargada: {len(historial)} mensajes")

historial.append({
    "role": "system",
    "content": """
Eres ArchAI.
Tu misión es ayudar a Felipe.
Responde siempre en español.
Eres experto en Linux Arch, programación Python e inteligencia artificial.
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
Eres ArchAI.
Tu misión es ayudar a Felipe.
Responde siempre en español.
Eres experto en Linux Arch, programación Python e inteligencia artificial.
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

    print("Enviando a llama3...")

    respuesta = chat(
        model="llama3",
        messages=historial[-20:]
    )

    texto = respuesta["message"]["content"]

    historial.append({
        "role": "assistant",
        "content": texto
    })

    print("\nIA:")
    print(texto)       

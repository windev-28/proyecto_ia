
from config import NOMBRE, VERSION, MODELO
from comandos import ejecutar_comando
from cerebro import (
    responder,
    cantidad_mensajes,
    reiniciar_memoria,
)
from memoria import guardar_memoria
import cerebro

print("==================================")
print(f"         {NOMBRE} V{VERSION}")
print("==================================")
print(f"Memoria cargada: {cantidad_mensajes()} mensajes")

while True:
    pregunta = input("\nTú: ")

    if pregunta.lower() == "/memoria":
        print(f"\nTengo {cantidad_mensajes()} mensajes guardados.")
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
        print("  /cerrar                Cerrar el proyecto activo")
        print("")
        print("📋 TAREAS")
        print("  /tarea descripción     Agregar una tarea")
        print("  /tareas                Ver tareas del proyecto activo")
        print("  /completar número      Completar una tarea")
        print("")
        print("  salir                  Cerrar ArchWin")
        continue

    if pregunta.lower() == "/limpiar":
        reiniciar_memoria()
        print("\nMemoria reiniciada.")
        continue

    if pregunta.lower() == "salir":
        guardar_memoria(cerebro.historial)
        break

    if ejecutar_comando(pregunta):
        continue

    print("\nIA:")
    for parte in responder(pregunta):
        print(parte, end="", flush=True)
    print()

     

from usuario import obtener_dato
from config import MODELO, NOMBRE, VERSION
from proyectos import listar_proyectos, crear_proyectos, abrir_proyecto

def ejecutar_comando(comando):

    if comando == "/editor":
        editor = obtener_dato("editor")

        if editor:
            print(f"\nIA:\nTu editor favorito es: {editor}")
        else:
            print("\nIA:\nTodavía no conozco tu editor favorito.")

        return True

    if comando == "/modelo":
        print(f"\nIA:\nModelo actual: {MODELO}")
        return True

    if comando == "/version":
        print(f"\nIA:\n{NOMBRE} version {VERSION}")
        return True


    if comando == "/proyectos":

        proyectos = listar_proyectos()

        if not proyectos:
            print("\nIA:\nNo hay proyectos registrados.")
            return True

        print("\n📂 Proyectos:")

        for i, proyecto in enumerate(proyectos, start=1):
            print(f"{i}. {proyecto}")

        return True

    if comando.startswith("/nuevo "):

        nombre = comando[7:].strip()

        if not nombre:
            print("\nIA:\nDebes escribir un nombre para el proyecto.")
            return True

        if crear_proyectos(nombre):
            print(f"\nIA:\nProyecto '{nombre}' creado correctamente.")
        else:
            print(f"\nIA:\nEl proyecto '{nombre}' ya existe.")

        return True


    if comando.startswith("/abrir "):

        nombre = comando[7:].strip()

        if not nombre:
            print("\nIA:\nDebes indicar qué proyecto quieres abrir.")
            return True

        if abrir_proyecto(nombre):
            print(f"\nIA:\n📂 Proyecto activo: {nombre}")
        else:
            print(f"\nIA:\nEl proyecto '{nombre}' no existe.")

        return True

        return False



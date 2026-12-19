from usuario import obtener_dato
from config import MODELO, NOMBRE, VERSION

from proyectos import (
    listar_proyectos,
    crear_proyectos,
    abrir_proyecto,
    agregar_tarea,
    listar_tareas,
    completar_tarea
)

from proyecto_activo import (
    guardar_proyecto_activo,
    obtener_proyecto_activo,
    limpiar_proyecto_activo
)


def ejecutar_comando(comando):

    original = comando.strip()
    comando = original.lower()

    if comando == "/editor":
        editor = obtener_dato("editor")

        if editor:
            print(f"\nIA:\nTu editor favorito es: {editor}")
        else:
            print("\nIA:\nNo tienes un editor favorito configurado.")

        return True

    if comando == "/modelo":
        print(f"\nIA:\nModelo actual: {MODELO}")
        return True

    if comando == "/version":
        print(f"\nIA:\n{NOMBRE} V{VERSION}")
        return True

    if comando == "/activo":
        activo = obtener_proyecto_activo()

        if activo:
            print(f"\nIA:\n📂 Proyecto activo: {activo}")
        else:
            print("\nIA:\nNo hay ningún proyecto activo.")

        return True

    if comando == "/cerrar":
        activo = obtener_proyecto_activo()

        if not activo:
            print("\nIA:\nNo hay ningún proyecto activo.")
            return True

        limpiar_proyecto_activo()

        print(f"\nIA:\n📂 Proyecto '{activo}' cerrado.")
        return True

    if comando == "/proyectos":
        proyectos = listar_proyectos()

        print("\nIA:")

        if not proyectos:
            print("No hay proyectos creados.")
        else:
            for proyecto in proyectos:
                print(f"  📁 {proyecto}")

        return True

    if comando.startswith("/nuevo "):
        nombre = original[7:].strip()

        if not nombre:
            print("\nIA:\nDebes indicar un nombre para el proyecto.")
            return True

        if crear_proyectos(nombre):
            print(f"\nIA:\n📁 Proyecto '{nombre}' creado.")
        else:
            print(f"\nIA:\nEl proyecto '{nombre}' ya existe.")

        return True

    if comando.startswith("/abrir "):
        nombre = original[7:].strip()

        if not nombre:
            print("\nIA:\nDebes indicar el nombre del proyecto.")
            return True

        if abrir_proyecto(nombre):
            guardar_proyecto_activo(nombre)
            print(f"\nIA:\n📂 Proyecto '{nombre}' abierto.")
        else:
            print(f"\nIA:\nEl proyecto '{nombre}' no existe.")

        return True

    if comando.startswith("/tarea "):
        tarea = original[7:].strip()
        activo = obtener_proyecto_activo()

        if not activo:
            print("\nIA:\nNo hay ningún proyecto activo.")
            return True

        if agregar_tarea(activo, tarea):
            print(f"\nIA:\n✅ Tarea agregada al proyecto '{activo}'.")
        else:
            print("\nIA:\nNo se pudo agregar la tarea.")

        return True

    if comando == "/tareas":
        activo = obtener_proyecto_activo()

        if not activo:
            print("\nIA:\nNo hay ningún proyecto activo.")
            return True

        tareas = listar_tareas(activo)

        print(f"\nIA:\n📋 Tareas de '{activo}':")

        if not tareas:
            print("No hay tareas todavía.")
        else:
            for i, tarea in enumerate(tareas, 1):
                print(f"  {i}. {tarea}")

        return True

    if comando.startswith("/completar "):
        activo = obtener_proyecto_activo()

        if not activo:
            print("\nIA:\nNo hay ningún proyecto activo.")
            return True

        try:
            numero = int(comando[11:]) - 1
        except ValueError:
            print("\nIA:\nDebes indicar un número de tarea.")
            return True

        if completar_tarea(activo, numero):
            print("\nIA:\n✅ Tarea completada.")
        else:
            print("\nIA:\nNo existe esa tarea.")

        return True

    return False



        



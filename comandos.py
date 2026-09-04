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
    obtener_proyecto_activo

)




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

    if comando == "/activo": 
        activo = obtener_proyecto_activo() 

        if activo: 
            print(f"\nIA:\n📂 Proyecto activo actualmente: {activo}") 
        else: 
            print("\nIA:\nNo hay ningún proyecto activo.") 

        return True 


    if comando.startswith("/tarea "):

        proyecto = obtener_proyecto_activo()

        if not proyecto:
            print("\nIA:\nNo tienes ningún proyecto activo. Usa /abrir primero.")
            return True

        texto_tarea = comando[7:].strip()

        if not texto_tarea:
            print("\nIA:\nDebes escribir el texto de la tarea.")
            return True

        agregar_tarea(proyecto, texto_tarea)

        print(f"\nIA:\n✅ Tarea agregada a '{proyecto}'.")
        return True


    if comando == "/tareas":

        proyecto = obtener_proyecto_activo()

        if not proyecto:
            print("\nIA:\nNo tienes ningún proyecto activo. Usa /abrir primero.")
            return True

        tareas = listar_tareas(proyecto)

        if not tareas:
            print(f"\nIA:\nEl proyecto '{proyecto}' no tiene tareas todavía.")
            return True

        print(f"\n📋 Tareas de '{proyecto}':")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}. {tarea}")

        return True


    if comando.startswith("/completar "):

        proyecto = obtener_proyecto_activo()

        if not proyecto:
            print("\nIA:\nNo tienes ningún proyecto activo. Usa /abrir primero.")
            return True

        numero = comando[11:].strip()

        if not numero.isdigit():
            print("\nIA:\nDebes indicar el número de la tarea a completar.")
            return True

        indice = int(numero) - 1

        if completar_tarea(proyecto, indice):
            print(f"\nIA:\n✅ Tarea completada en '{proyecto}'.")
        else:
            print("\nIA:\nNo encontré esa tarea.")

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



        



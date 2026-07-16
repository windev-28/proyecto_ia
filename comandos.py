from usuario import obtener_dato
from config import MODELO, NOMBRE, VERSION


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

    return False

from usuario import obtener_dato


def ejecutar_comando(comando):

    if comando == "/editor":
        editor = obtener_dato("editor")

        if editor:
            print(f"\nIA:\nTu editor favorito es: {editor}")
        else:
            print("\nIA:\nTodavía no conozco tu editor favorito.")

        return True

    return False

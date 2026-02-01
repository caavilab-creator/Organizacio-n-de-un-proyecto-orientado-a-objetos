import os
import subprocess

def leer_script(ruta):
    ruta_completa = os.path.abspath(ruta)

    try:
        archivo = open(ruta_completa, "r", encoding="utf-8")
        contenido = archivo.read()
        archivo.close()

        print("\n========================================")
        print("Mostrando contenido del script:")
        print("========================================\n")
        print(contenido)

        return contenido

    except FileNotFoundError:
        print("Error: No se pudo encontrar el archivo seleccionado.")
        return None

    except Exception as error:
        print("Error al intentar abrir el archivo:", error)
        return None


def ejecutar_script(ruta):
    try:
        if os.name == "nt":
            subprocess.Popen(["cmd", "/k", "python", ruta])
        else:
            subprocess.Popen(["xterm", "-hold", "-e", "python3", ruta])

    except Exception as error:
        print("No se pudo ejecutar el script:", error)


def menu_principal():
    print("\n========================================")
    print("      DASHBOARD - CARLOS AVILA")
    print("   Programación Orientada a Objetos")
    print("========================================")

    directorio_base = os.path.dirname(__file__)

    unidades = {
        "1": "Unidad 1",
        "2": "Unidad 2"
    }

    while True:
        print("\nSeleccione una opción:")
        for clave in unidades:
            print(f"{clave} - {unidades[clave]}")

        print("0 - Salir")

        opcion = input("Ingrese la unidad: ")

        if opcion == "0":
            print("Cerrando dashboard...")
            break

        elif opcion in unidades:
            ruta = os.path.join(directorio_base, unidades[opcion])
            menu_unidad(ruta)

        else:
            print("Opción incorrecta, intente nuevamente.")


def menu_unidad(ruta_unidad):
    carpetas = []

    for elemento in os.scandir(ruta_unidad):
        if elemento.is_dir():
            carpetas.append(elemento.name)

    while True:
        print("\n---- Seleccione una carpeta ----")

        for i in range(len(carpetas)):
            print(f"{i + 1} - {carpetas[i]}")

        print("0 - Volver al menú principal")

        eleccion = input("Seleccione una carpeta: ")

        if eleccion == "0":
            return

        try:
            indice = int(eleccion) - 1

            if indice >= 0 and indice < len(carpetas):
                ruta = os.path.join(ruta_unidad, carpetas[indice])
                menu_scripts(ruta)
            else:
                print("Selección inválida.")

        except ValueError:
            print("Debe ingresar un número válido.")


def menu_scripts(ruta):
    archivos = []

    for elemento in os.scandir(ruta):
        if elemento.is_file() and elemento.name.endswith(".py"):
            archivos.append(elemento.name)

    while True:
        print("\n---- Scripts disponibles ----")

        for i in range(len(archivos)):
            print(f"{i + 1} - {archivos[i]}")

        print("0 - Regresar")
        print("9 - Menú principal")

        opcion = input("Seleccione un script: ")

        if opcion == "0":
            return

        if opcion == "9":
            return

        try:
            indice = int(opcion) - 1

            if indice >= 0 and indice < len(archivos):
                ruta_script = os.path.join(ruta, archivos[indice])

                contenido = leer_script(ruta_script)

                if contenido:
                    ejecutar = input("\n¿Desea ejecutar este script? (s/n): ")

                    if ejecutar.lower() == "s":
                        ejecutar_script(ruta_script)
                    else:
                        print("Ejecución cancelada.")

                input("\nPresione ENTER para continuar...")

            else:
                print("Opción fuera de rango.")

        except ValueError:
            print("Entrada inválida.")


if __name__ == "__main__":
    menu_principal()

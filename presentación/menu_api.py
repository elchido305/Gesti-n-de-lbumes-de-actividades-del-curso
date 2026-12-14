"""Menú del proyecto y submenú del recurso albums."""

import requests
from auxiliares import grupos
from .presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
)


def menu_albums():
    acciones = {
        "1": ("Listar todos los álbumes (GET)", obtener_albums),
        "2": ("Buscar un álbum por ID (GET)", obtener_album_por_id),
        "3": ("Crear un álbum (POST)", crear_album),
        "4": ("Modificar un álbum (PUT)", actualizar_album),
        "5": ("Eliminar un álbum (DELETE)", eliminar_album),
    }
    while True:
        print("\n=== Álbumes de actividades del curso ===")
        for numero, (texto, funcion) in acciones.items():
            print(f"{numero}. {texto}")
        print("6. Volver al menú principal")

        opcion = input("Elige una operación [1-6]: ").strip()
        if opcion == "6":
            return
        if opcion not in acciones:
            print("Opción no válida.")
            continue

        texto, funcion = acciones[opcion]
        try:
            funcion()
        except requests.exceptions.RequestException:
            print("No se pudo conectar con la API. Revisa Internet e inténtalo otra vez.")
        except ValueError as error:
            print(error)
        except (KeyError, TypeError):
            print("La respuesta no tiene los campos de un álbum.")


def menu_principal():
    while True:
        print("\n=== Menú principal ===")
        print("1.", grupos["1"])
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            menu_albums()
        elif opcion == "0":
            return
        else:
            print("Opción no válida.")

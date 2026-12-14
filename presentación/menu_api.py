"""Menú principal y operaciones de cada grupo de JSONPlaceholder."""

import requests

from auxiliares import grupos
from . import presentacion_posts as posts
from . import presentacion_comments as comments
from . import presentacion_albums as albums
from . import presentacion_photos as photos
from . import presentacion_todos as todos
from . import presentacion_users as users


def _mostrar_submenu(grupo, acciones):
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for numero, (texto, _) in acciones.items():
            print(f"{numero}. {texto}")
        print("6. Volver al menú principal")
        opcion = input("Selecciona una operación [1-6]: ").strip()
        if opcion == "6":
            return
        if opcion not in acciones:
            print("Opción no válida.")
            continue

        _, funcion = acciones[opcion]
        try:
            funcion()
        except requests.exceptions.Timeout:
            print("La API tardó demasiado. Vuelve a intentarlo.")
        except requests.exceptions.RequestException:
            print("Error de conexión. Revisa tu acceso a Internet e inténtalo otra vez.")
        except ValueError as error:
            print(error)
        except (TypeError, KeyError):
            print(f"La respuesta no contiene los campos esperados de {grupo}.")


def menu_posts():
    acciones = {
        "1": ("GET (listar todos)", posts.obtener_posts),
        "2": ("GET por ID", posts.obtener_post_por_id),
        "3": ("POST", posts.crear_post),
        "4": ("PUT", posts.actualizar_post),
        "5": ("DELETE", posts.eliminar_post),
    }
    _mostrar_submenu("posts", acciones)


def menu_comments():
    acciones = {
        "1": ("GET (listar todos)", comments.obtener_comments),
        "2": ("GET por ID", comments.obtener_comment_por_id),
        "3": ("POST", comments.crear_comment),
        "4": ("PUT", comments.actualizar_comment),
        "5": ("DELETE", comments.eliminar_comment),
    }
    _mostrar_submenu("comments", acciones)


def menu_albums():
    acciones = {
        "1": ("GET (listar todos)", albums.obtener_albums),
        "2": ("GET por ID", albums.obtener_album_por_id),
        "3": ("POST", albums.crear_album),
        "4": ("PUT", albums.actualizar_album),
        "5": ("DELETE", albums.eliminar_album),
    }
    _mostrar_submenu("albums", acciones)


def menu_photos():
    acciones = {
        "1": ("GET (listar todos)", photos.obtener_photos),
        "2": ("GET por ID", photos.obtener_photo_por_id),
        "3": ("POST", photos.crear_photo),
        "4": ("PUT", photos.actualizar_photo),
        "5": ("DELETE", photos.eliminar_photo),
    }
    _mostrar_submenu("photos", acciones)


def menu_todos():
    acciones = {
        "1": ("GET (listar todos)", todos.obtener_todos),
        "2": ("GET por ID", todos.obtener_todo_por_id),
        "3": ("POST", todos.crear_todo),
        "4": ("PUT", todos.actualizar_todo),
        "5": ("DELETE", todos.eliminar_todo),
    }
    _mostrar_submenu("todos", acciones)


def menu_users():
    acciones = {
        "1": ("GET (listar todos)", users.obtener_users),
        "2": ("GET por ID", users.obtener_user_por_id),
        "3": ("POST", users.crear_user),
        "4": ("PUT", users.actualizar_user),
        "5": ("DELETE", users.eliminar_user),
    }
    _mostrar_submenu("users", acciones)


def menu_principal():
    submenus = {
        "posts": menu_posts,
        "comments": menu_comments,
        "albums": menu_albums,
        "photos": menu_photos,
        "todos": menu_todos,
        "users": menu_users,
    }
    while True:
        print("\n=== Menú principal ===")
        for numero, grupo in grupos.items():
            print(f"{numero}. {grupo}")
        print("0. Salir")
        opcion = input("Selecciona un grupo [0-6]: ").strip()
        if opcion == "0":
            return
        if opcion in grupos:
            grupo = grupos[opcion]
            print(f"Grupo seleccionado: {grupo}")
            submenus[grupo]()
        else:
            print("Opción no válida.")

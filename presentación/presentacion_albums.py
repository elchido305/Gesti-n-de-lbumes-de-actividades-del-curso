"""Datos que se solicitan al usuario y resultados que se muestran en pantalla."""

from prettytable import PrettyTable
from negocio import get_albums, get_album_by_id, post_albums, update_album, delete_album


def pedir_id(nombre, maximo):
    while True:
        try:
            numero = int(input(f"ID del {nombre} [1-{maximo}]: "))
            if 1 <= numero <= maximo:
                return numero
            print(f"El ID debe estar entre 1 y {maximo}.")
        except ValueError:
            print("Escribe un número entero.")


def pedir_titulo():
    while True:
        titulo = input("Título del álbum: ").strip()
        if titulo:
            return titulo
        print("El título no puede estar vacío.")


def mostrar_albumes(albumes):
    if not albumes:
        print("La API no devolvió álbumes.")
        return
    tabla = PrettyTable(["ID del álbum", "ID del responsable", "Título"])
    tabla.align["Título"] = "l"
    tabla.max_width = {"Título": 44}
    for album in albumes:
        tabla.add_row([album["id"], album["userId"], album["title"]])
    print(tabla)


def obtener_albums():
    albumes = get_albums()
    mostrar_albumes(albumes)


def obtener_album_por_id():
    album_id = pedir_id("álbum", 100)
    album = get_album_by_id(album_id)
    # Una consulta por ID devuelve un solo objeto. La tabla recibe una lista.
    mostrar_albumes([album] if album else [])


def crear_album():
    user_id = pedir_id("responsable", 10)
    titulo = pedir_titulo()
    resultado = post_albums(user_id, titulo)
    print("Creación simulada. El cambio no queda guardado.")
    if resultado:
        mostrar_albumes([resultado])


def actualizar_album():
    album_id = pedir_id("álbum", 100)
    user_id = pedir_id("responsable", 10)
    titulo = pedir_titulo()
    resultado = update_album(album_id, user_id, titulo)
    print("Actualización simulada. El cambio no queda guardado.")
    if resultado:
        mostrar_albumes([resultado])


def eliminar_album():
    album_id = pedir_id("álbum", 100)
    delete_album(album_id)
    print(f"Eliminación simulada del álbum {album_id}. El cambio no queda guardado.")

"""Entrada de datos y resultados de photos."""

from negocio import (
    get_photos, get_photo_by_id, post_photos, update_photo, delete_photo,
)
from .ayudas import (
    pedir_id, pedir_texto, pedir_url, mostrar_tabla, mostrar_cambio,
)

COLUMNAS = {
    "id": "ID",
    "albumId": "Álbum",
    "title": "Título",
    "url": "URL",
    "thumbnailUrl": "Miniatura",
}


def _solicitar_datos():
    return {
        "albumId": pedir_id("albums"),
        "title": pedir_texto("Título de la foto"),
        "url": pedir_url("URL de la foto"),
        "thumbnailUrl": pedir_url("URL de la miniatura"),
    }


def obtener_photos():
    registros = get_photos()
    mostrar_tabla(registros, COLUMNAS)


def obtener_photo_por_id():
    identificador = pedir_id("photos")
    registro = get_photo_by_id(identificador)
    mostrar_tabla(registro, COLUMNAS)


def crear_photo():
    datos = _solicitar_datos()
    resultado = post_photos(datos)
    mostrar_cambio("Foto creada.", resultado)


def actualizar_photo():
    identificador = pedir_id("photos")
    datos = _solicitar_datos()
    resultado = update_photo(identificador, datos)
    mostrar_cambio(f"Foto {identificador} actualizada.", resultado)


def eliminar_photo():
    identificador = pedir_id("photos")
    resultado = delete_photo(identificador)
    mostrar_cambio(f"Foto {identificador} eliminada.", resultado)

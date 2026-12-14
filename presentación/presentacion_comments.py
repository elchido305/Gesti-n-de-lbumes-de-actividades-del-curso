"""Entrada de datos y resultados de comments."""

from negocio import (
    get_comments, get_comment_by_id, post_comments, update_comment, delete_comment,
)
from .ayudas import (
    pedir_id, pedir_texto, pedir_correo, mostrar_tabla, mostrar_cambio,
)

COLUMNAS = {
    "id": "ID",
    "postId": "Publicación",
    "name": "Nombre",
    "email": "Correo",
    "body": "Comentario",
}


def _solicitar_datos():
    return {
        "postId": pedir_id("posts"),
        "name": pedir_texto("Nombre"),
        "email": pedir_correo(),
        "body": pedir_texto("Comentario"),
    }


def obtener_comments():
    registros = get_comments()
    mostrar_tabla(registros, COLUMNAS)


def obtener_comment_por_id():
    identificador = pedir_id("comments")
    registro = get_comment_by_id(identificador)
    mostrar_tabla(registro, COLUMNAS)


def crear_comment():
    datos = _solicitar_datos()
    resultado = post_comments(datos)
    mostrar_cambio("Comentario creado.", resultado)


def actualizar_comment():
    identificador = pedir_id("comments")
    datos = _solicitar_datos()
    resultado = update_comment(identificador, datos)
    mostrar_cambio(f"Comentario {identificador} actualizado.", resultado)


def eliminar_comment():
    identificador = pedir_id("comments")
    resultado = delete_comment(identificador)
    mostrar_cambio(f"Comentario {identificador} eliminado.", resultado)

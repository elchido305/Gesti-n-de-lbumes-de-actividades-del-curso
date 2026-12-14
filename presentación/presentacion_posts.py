"""Ingreso y consulta de publicaciones del curso."""

from negocio import get_posts, get_post_by_id, post_posts, update_post, delete_post
from .ayudas import pedir_id, pedir_texto, mostrar_tabla, mostrar_cambio

COLUMNAS = {
    "id": "ID",
    "userId": "Autor",
    "title": "Título",
    "body": "Contenido",
}


def _leer_publicacion():
    autor = pedir_id("users")
    titulo = pedir_texto("Título de la publicación")
    contenido = pedir_texto("Contenido de la publicación")
    return autor, titulo, contenido


def obtener_posts():
    publicaciones = get_posts()
    mostrar_tabla(publicaciones, COLUMNAS)


def obtener_post_por_id():
    post_id = pedir_id("posts")
    publicacion = get_post_by_id(post_id)
    mostrar_tabla(publicacion, COLUMNAS)


def crear_post():
    autor, titulo, contenido = _leer_publicacion()
    resultado = post_posts(autor, titulo, contenido)
    mostrar_cambio("Publicación creada.", resultado)


def actualizar_post():
    post_id = pedir_id("posts")
    autor, titulo, contenido = _leer_publicacion()
    resultado = update_post(post_id, autor, titulo, contenido)
    mostrar_cambio(f"Publicación {post_id} actualizada.", resultado)


def eliminar_post():
    post_id = pedir_id("posts")
    resultado = delete_post(post_id)
    mostrar_cambio(f"Publicación {post_id} eliminada.", resultado)

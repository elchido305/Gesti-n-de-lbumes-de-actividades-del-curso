"""Publicaciones de las actividades del curso."""

import requests

from auxiliares.urls import posts_url
from .respuestas import TIEMPO_ESPERA, procesar_respuesta


def get_posts():
    respuesta = requests.get(posts_url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def get_post_by_id(post_id):
    url = f"{posts_url}/{post_id}"
    respuesta = requests.get(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def _datos_publicacion(user_id, titulo, contenido):
    """El ID de la publicación se genera en POST o va en la URL de PUT."""
    return {"userId": user_id, "title": titulo, "body": contenido}


def post_posts(user_id, titulo, contenido):
    datos = _datos_publicacion(user_id, titulo, contenido)
    respuesta = requests.post(posts_url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def update_post(post_id, user_id, titulo, contenido):
    url = f"{posts_url}/{post_id}"
    datos = _datos_publicacion(user_id, titulo, contenido)
    respuesta = requests.put(url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def delete_post(post_id):
    url = f"{posts_url}/{post_id}"
    respuesta = requests.delete(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)

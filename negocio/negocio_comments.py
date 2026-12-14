"""Solicitudes HTTP para el recurso comments."""

import requests

from auxiliares.urls import comments_url
from .respuestas import TIEMPO_ESPERA, procesar_respuesta


def get_comments():
    respuesta = requests.get(comments_url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def get_comment_by_id(comment_id):
    url = f"{comments_url}/{comment_id}"
    respuesta = requests.get(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def post_comments(datos):
    respuesta = requests.post(comments_url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def update_comment(comment_id, datos):
    url = f"{comments_url}/{comment_id}"
    respuesta = requests.put(url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def delete_comment(comment_id):
    url = f"{comments_url}/{comment_id}"
    respuesta = requests.delete(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)

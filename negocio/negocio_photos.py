"""Solicitudes HTTP para el recurso photos."""

import requests

from auxiliares.urls import photos_url
from .respuestas import TIEMPO_ESPERA, procesar_respuesta


def get_photos():
    respuesta = requests.get(photos_url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def get_photo_by_id(photo_id):
    url = f"{photos_url}/{photo_id}"
    respuesta = requests.get(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def post_photos(datos):
    respuesta = requests.post(photos_url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def update_photo(photo_id, datos):
    url = f"{photos_url}/{photo_id}"
    respuesta = requests.put(url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def delete_photo(photo_id):
    url = f"{photos_url}/{photo_id}"
    respuesta = requests.delete(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)

"""Solicitudes HTTP para el recurso users."""

import requests

from auxiliares.urls import users_url
from .respuestas import TIEMPO_ESPERA, procesar_respuesta


def get_users():
    respuesta = requests.get(users_url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def get_user_by_id(user_id):
    url = f"{users_url}/{user_id}"
    respuesta = requests.get(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def post_users(datos):
    respuesta = requests.post(users_url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def update_user(user_id, datos):
    url = f"{users_url}/{user_id}"
    respuesta = requests.put(url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def delete_user(user_id):
    url = f"{users_url}/{user_id}"
    respuesta = requests.delete(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)

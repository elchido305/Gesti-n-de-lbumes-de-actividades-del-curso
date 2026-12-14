"""Solicitudes HTTP para el recurso todos."""

import requests

from auxiliares.urls import todos_url
from .respuestas import TIEMPO_ESPERA, procesar_respuesta


def get_todos():
    respuesta = requests.get(todos_url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def get_todo_by_id(todo_id):
    url = f"{todos_url}/{todo_id}"
    respuesta = requests.get(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def post_todos(datos):
    respuesta = requests.post(todos_url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def update_todo(todo_id, datos):
    url = f"{todos_url}/{todo_id}"
    respuesta = requests.put(url, json=datos, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)


def delete_todo(todo_id):
    url = f"{todos_url}/{todo_id}"
    respuesta = requests.delete(url, timeout=TIEMPO_ESPERA)
    return procesar_respuesta(respuesta)

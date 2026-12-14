"""Comunicación con el recurso albums de JSONPlaceholder."""

import requests
from auxiliares.urls import albums_url


def procesar_respuesta(respuesta):
    # GET puede devolver 200 y POST puede devolver 201. Ambos son éxitos.
    if not 200 <= respuesta.status_code < 300:
        raise ValueError(f"Error HTTP {respuesta.status_code}. Revisa la solicitud.")

    print(f"HTTP {respuesta.status_code}")
    if not respuesta.content.strip():
        return None
    try:
        return respuesta.json()
    except ValueError:
        raise ValueError("La respuesta no contiene JSON válido.") from None


def get_albums():
    respuesta = requests.get(albums_url, timeout=20)
    return procesar_respuesta(respuesta)


def get_album_by_id(album_id):
    url = f"{albums_url}/{album_id}"
    respuesta = requests.get(url, timeout=20)
    return procesar_respuesta(respuesta)


def post_albums(user_id, titulo):
    # Al crear el álbum, la API genera su id.
    datos = {"userId": user_id, "title": titulo}
    respuesta = requests.post(albums_url, json=datos, timeout=20)
    return procesar_respuesta(respuesta)


def update_album(album_id, user_id, titulo):
    url = f"{albums_url}/{album_id}"
    datos = {"userId": user_id, "title": titulo}
    respuesta = requests.put(url, json=datos, timeout=20)
    return procesar_respuesta(respuesta)


def delete_album(album_id):
    url = f"{albums_url}/{album_id}"
    respuesta = requests.delete(url, timeout=20)
    return procesar_respuesta(respuesta)

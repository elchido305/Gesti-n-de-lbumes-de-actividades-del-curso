"""Entrada de datos y resultados de users."""

from negocio import (
    get_users, get_user_by_id, post_users, update_user, delete_user,
)
from .ayudas import (
    pedir_id, pedir_texto, pedir_correo, mostrar_tabla, mostrar_cambio,
)

COLUMNAS = {
    "id": "ID",
    "name": "Nombre",
    "username": "Usuario",
    "email": "Correo",
    "address": "Dirección",
    "phone": "Teléfono",
    "website": "Sitio web",
    "company": "Empresa",
}


def _solicitar_datos():
    nombre = pedir_texto("Nombre completo")
    usuario = pedir_texto("Nombre de usuario")
    correo = pedir_correo()

    print("Dirección")
    direccion = {
        "street": pedir_texto("Calle"),
        "suite": pedir_texto("Departamento u oficina"),
        "city": pedir_texto("Ciudad"),
        "zipcode": pedir_texto("Código postal"),
        "geo": {
            "lat": pedir_texto("Latitud"),
            "lng": pedir_texto("Longitud"),
        },
    }
    telefono = pedir_texto("Teléfono")
    sitio = pedir_texto("Sitio web")

    print("Empresa")
    empresa = {
        "name": pedir_texto("Nombre de la empresa"),
        "catchPhrase": pedir_texto("Lema"),
        "bs": pedir_texto("Actividad"),
    }
    return {
        "name": nombre,
        "username": usuario,
        "email": correo,
        "address": direccion,
        "phone": telefono,
        "website": sitio,
        "company": empresa,
    }


def obtener_users():
    registros = get_users()
    mostrar_tabla(registros, COLUMNAS)


def obtener_user_por_id():
    identificador = pedir_id("users")
    registro = get_user_by_id(identificador)
    mostrar_tabla(registro, COLUMNAS)


def crear_user():
    datos = _solicitar_datos()
    resultado = post_users(datos)
    mostrar_cambio("Usuario creado.", resultado)


def actualizar_user():
    identificador = pedir_id("users")
    datos = _solicitar_datos()
    resultado = update_user(identificador, datos)
    mostrar_cambio(f"Usuario {identificador} actualizado.", resultado)


def eliminar_user():
    identificador = pedir_id("users")
    resultado = delete_user(identificador)
    mostrar_cambio(f"Usuario {identificador} eliminado.", resultado)

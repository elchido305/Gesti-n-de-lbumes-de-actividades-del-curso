"""Entrada de datos y resultados de users."""

import re
from decimal import Decimal
from urllib.parse import urlsplit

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


def pedir_coordenada(campo, limite):
    """Acepta decimales con punto o coma. Conserva el formato de texto de la API."""
    while True:
        texto = pedir_texto(campo).replace(",", ".")
        if re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)", texto):
            numero = Decimal(texto)
            if -limite <= numero <= limite:
                return texto
        print(f"{campo} debe ser un número entre {-limite} y {limite}.")


def pedir_telefono():
    """Admite un prefijo internacional, separadores y un anexo opcional."""
    while True:
        telefono = pedir_texto("Teléfono")
        # El anexo, por ejemplo x123, no cuenta como parte del número principal.
        numero = re.sub(r" *(?:x|ext\.?) *[0-9]{1,6}$", "", telefono, flags=re.I)
        digitos = re.sub(r"[^0-9]", "", numero)

        # Prefijo opcional, código de área opcional y grupos de dígitos.
        patron = (
            r"\+?(?:[0-9]{1,3}[ .-]?)?"
            r"(?:\([0-9]{1,5}\)[ .-]?)?"
            r"[0-9]+(?:[ .-][0-9]+)*"
        )
        if 7 <= len(digitos) <= 15 and re.fullmatch(patron, numero):
            return telefono
        print("Usa de 7 a 15 dígitos. Ejemplo: +56 9 1234 5678.")


def pedir_sitio_web():
    """Verifica el formato del dominio sin visitar el sitio."""
    # Cada parte del dominio puede incluir guiones internos, como mi-curso.cl.
    etiqueta = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
    patron = rf"(?:{etiqueta}\.)+[a-z]{{2,63}}"

    while True:
        sitio = pedir_texto("Sitio web")
        # JSONPlaceholder también usa dominios sin https://.
        direccion = sitio if "://" in sitio else "https://" + sitio
        try:
            partes = urlsplit(direccion)
            dominio = (partes.hostname or "").encode("idna").decode("ascii")
            puerto = partes.port
        except ValueError:
            print("Revisa el dominio y el puerto del sitio web.")
            continue

        if (
            partes.scheme in ("http", "https")
            and partes.username is None
            and not partes.netloc.endswith(":")
            and puerto != 0
            and len(dominio) <= 253
            and re.fullmatch(patron, dominio)
            and not any(c.isspace() for c in sitio)
            and "\\" not in sitio
        ):
            return sitio
        print("Escribe un dominio como ejemplo.cl o una URL como https://ejemplo.cl.")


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
            "lat": pedir_coordenada("Latitud", 90),
            "lng": pedir_coordenada("Longitud", 180),
        },
    }
    telefono = pedir_telefono()
    sitio = pedir_sitio_web()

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

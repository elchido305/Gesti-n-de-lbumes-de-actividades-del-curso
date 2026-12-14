"""Funciones compartidas para pedir datos y presentar respuestas."""

import json
from urllib.parse import urlparse

from prettytable import PrettyTable

from auxiliares import limites


def pedir_id(recurso):
    maximo = limites[recurso]
    while True:
        try:
            numero = int(input(f"ID de {recurso} [1-{maximo}]: "))
            if 1 <= numero <= maximo:
                return numero
        except ValueError:
            print("El ID debe ser un número entero.")
            continue
        print(f"El ID debe estar entre 1 y {maximo}.")


def pedir_texto(campo):
    while True:
        texto = input(f"{campo}: ").strip()
        if texto:
            return texto
        print("Este campo no puede quedar vacío.")


def pedir_correo():
    while True:
        correo = pedir_texto("Correo electrónico")
        usuario, _, dominio = correo.partition("@")
        if (usuario and correo.count("@") == 1
                and "." in dominio and all(dominio.split("."))
                and not any(letra.isspace() for letra in correo)):
            return correo
        print("Usa un correo como ejemplo@correo.cl.")


def pedir_url(campo):
    while True:
        texto = pedir_texto(campo)
        try:
            partes = urlparse(texto)
            if (partes.scheme in ("http", "https") and partes.hostname
                    and not any(letra.isspace() for letra in texto)):
                return texto
        except ValueError:
            pass
        print("Escribe una URL completa que comience con http:// o https://.")


def pedir_estado():
    while True:
        valor = input("¿Tarea completada? [s/n]: ").strip().lower()
        if valor in ("s", "si", "sí", "true", "1"):
            return True
        if valor in ("n", "no", "false", "0"):
            return False
        print("Responde s o n.")


def formatear(valor):
    if isinstance(valor, bool):
        return "Sí (true)" if valor else "No (false)"
    if isinstance(valor, dict):
        lineas = []
        for clave, dato in valor.items():
            if isinstance(dato, dict):
                for campo, contenido in dato.items():
                    lineas.append(f"{clave}.{campo}: {contenido}")
            else:
                lineas.append(f"{clave}: {dato}")
        return "\n".join(lineas)
    return str(valor)


def mostrar_tabla(datos, columnas):
    if not datos:
        print("La consulta no devolvió registros.")
        return

    # GET por ID devuelve un diccionario y GET general devuelve una lista.
    if isinstance(datos, dict):
        datos = [datos]
    if not isinstance(datos, list):
        print("La respuesta no tiene el formato esperado.")
        return

    total = len(datos)
    print(f"Registros recibidos: {total}")
    # Los objetos anidados de users se leen mejor en formato vertical.
    if "address" in columnas:
        for registro in datos:
            if not isinstance(registro, dict):
                print("La API devolvió un usuario con formato inesperado.")
                return
            tabla = PrettyTable(["Campo", "Valor"])
            tabla.align = "l"
            tabla.max_width = {"Valor": 56}
            for campo, etiqueta in columnas.items():
                tabla.add_row([etiqueta, formatear(registro.get(campo, ""))])
            print(tabla)
        return

    mostrar_resto = False
    for inicio in range(0, total, 20):
        tabla = PrettyTable()
        tabla.field_names = list(columnas.values())
        tabla.align = "l"
        tabla.max_width = {titulo: 28 for titulo in columnas.values()}
        for registro in datos[inicio:inicio + 20]:
            if not isinstance(registro, dict):
                print("La API devolvió un registro con formato inesperado.")
                return
            tabla.add_row([formatear(registro.get(campo, "")) for campo in columnas])
        print(tabla)

        # Se consulta toda la colección. En pantalla se lee en bloques de 20.
        if inicio + 20 < total and not mostrar_resto:
            opcion = input("Enter: ver 20 más | t: ver el resto | v: volver > ").strip().lower()
            while opcion not in ("", "t", "v"):
                opcion = input("Elige Enter, t o v: ").strip().lower()
            if opcion == "v":
                return
            if opcion == "t":
                mostrar_resto = True


def mostrar_cambio(mensaje, datos):
    print(mensaje)
    if datos:
        print(json.dumps(datos, ensure_ascii=False, indent=2))
    print("JSONPlaceholder simula el cambio. No queda guardado.")

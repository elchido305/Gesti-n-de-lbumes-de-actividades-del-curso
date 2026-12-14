"""Todas las operaciones comprueban el mismo rango de códigos HTTP."""

TIEMPO_ESPERA = 20


def procesar_respuesta(respuesta):
    codigo = respuesta.status_code
    if not 200 <= codigo < 300:
        if codigo == 404:
            raise ValueError("HTTP 404. No se encontró el registro solicitado.")
        raise ValueError(f"HTTP {codigo}. La API rechazó la solicitud.")

    print(f"HTTP {codigo}")
    # Un DELETE puede tener éxito aunque el servidor no envíe un cuerpo.
    if not respuesta.content.strip():
        return None
    try:
        return respuesta.json()
    except ValueError:
        raise ValueError("La respuesta recibida no contiene JSON válido.") from None

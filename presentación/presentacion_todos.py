"""Entrada de datos y resultados de todos."""

from negocio import (
    get_todos, get_todo_by_id, post_todos, update_todo, delete_todo,
)
from .ayudas import (
    pedir_id, pedir_texto, pedir_estado, mostrar_tabla, mostrar_cambio,
)

COLUMNAS = {
    "id": "ID",
    "userId": "Usuario",
    "title": "Tarea",
    "completed": "Completada",
}


def _solicitar_datos():
    return {
        "userId": pedir_id("users"),
        "title": pedir_texto("Título de la tarea"),
        "completed": pedir_estado(),
    }


def obtener_todos():
    registros = get_todos()
    mostrar_tabla(registros, COLUMNAS)


def obtener_todo_por_id():
    identificador = pedir_id("todos")
    registro = get_todo_by_id(identificador)
    mostrar_tabla(registro, COLUMNAS)


def crear_todo():
    datos = _solicitar_datos()
    resultado = post_todos(datos)
    mostrar_cambio("Tarea creada.", resultado)


def actualizar_todo():
    identificador = pedir_id("todos")
    datos = _solicitar_datos()
    resultado = update_todo(identificador, datos)
    mostrar_cambio(f"Tarea {identificador} actualizada.", resultado)


def eliminar_todo():
    identificador = pedir_id("todos")
    resultado = delete_todo(identificador)
    mostrar_cambio(f"Tarea {identificador} eliminada.", resultado)

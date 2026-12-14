# Actividades del curso con JSONPlaceholder

Aplicación de consola en Python para consultar y gestionar publicaciones, comentarios, álbumes, fotos, tareas y usuarios. Los ejemplos de entrada proponen una feria tecnológica del curso. Los registros que se leen provienen de [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

## Ejecutar en VS Code

1. Abre la carpeta que contiene `main.py`, `auxiliares`, `negocio` y `presentación`.
2. Abre **Terminal → Nueva terminal**. Necesitas Python 3 y conexión a Internet.
3. Instala las dependencias y ejecuta el programa. Presiona Enter al final de cada línea.

```powershell
python -m pip install requests prettytable
python main.py
```

Si en Windows usas el lanzador `py`, reemplaza `python` por `py` en ambos comandos.

## Recursos disponibles

| Menú | Recurso | ID del registro | Datos solicitados al crear o actualizar |
| --- | --- | --- | --- |
| 1 | posts | 1–100 | Usuario, título y contenido |
| 2 | comments | 1–500 | Publicación, nombre, correo y comentario |
| 3 | albums | 1–100 | Responsable y título del álbum |
| 4 | photos | 1–5000 | Álbum, título, URL de la foto y URL de la miniatura |
| 5 | todos | 1–200 | Usuario, título de la tarea y estado |
| 6 | users | 1–10 | Nombre, usuario, correo, dirección, teléfono, sitio web y empresa |

En el menú principal, usa 0 para salir. Dentro de cada recurso, la opción 6 vuelve al menú principal.

Al consultar colecciones largas de publicaciones, comentarios, fotos o tareas, el programa solicita el conjunto completo y muestra los datos en bloques de 20. Pulsa Enter para avanzar, escribe `t` para ver el resto o `v` para volver. En álbumes se muestra la tabla completa. En usuarios se muestran fichas con los datos anidados.

## Pruebas manuales

Desde el menú principal selecciona **1** para abrir publicaciones. Prueba cada fila desde el submenú y presiona Enter después de cada valor.

| Operación | Valores en orden | Qué comprobar |
| --- | --- | --- |
| GET general | 1 → v | Recibe 100 publicaciones y permite volver desde el primer bloque. |
| GET por ID | 2 → abc → 0 → 101 → 1 | Rechaza los tres primeros valores y muestra solo la publicación 1. |
| POST | 3 → 1 → Feria tecnológica → Traer materiales | Se recibe un objeto con un ID generado. |
| PUT | 4 → 1 → 1 → Feria del curso → Inicio a las 10 | Se actualiza la publicación 1 del usuario 1 en la respuesta. |
| DELETE | 5 → 1 | Se informa la eliminación simulada del registro 1. |
| Volver | 6 | Se vuelven a mostrar los seis grupos. |

### Comprobar los demás grupos

En cada grupo prueba también las opciones 1, 2, 4 y 5. Usa el ID 1 para consultar, actualizar o eliminar. En la opción 4 escribe primero el ID del registro y después los datos de la siguiente tabla. Usa datos ficticios para las pruebas.

| Recurso | Ejemplo de datos para POST, en orden |
| --- | --- |
| comments | 1 → Ejemplo → curso@example.org → Llevar materiales |
| albums | 1 → Feria tecnológica |
| photos | 1 → Feria → https://example.org/foto.jpg → https://example.org/mini.jpg |
| todos | 1 → Preparar la sala → n |
| users | Nombre Prueba → ejemplo → ejemplo@example.org → Calle Uno → Dpto 1 → Santiago → 00000 → -33.2 → -70.1 → 123 → example.org → Empresa de prueba → Aprendemos → Educación |

Para comprobar las fotos, desde el menú principal escribe **4 → 2 → 1**. La tabla muestra el ID de la foto, el álbum, el título, la URL y la miniatura. En tareas, la respuesta `n` se envía como el booleano `false`. En usuarios, `address` incluye `geo`, y `company` es otro objeto.

### Respuestas y errores

- El servidor suele responder 200 al consultar, actualizar o eliminar, y 201 al crear. Se acepta como éxito todo código entre 200 y 299.
- Las escrituras son simuladas. Usa un ID original para PUT y DELETE, porque el servidor no guarda el objeto que crea POST.
- Para comprobar las validaciones, prueba una opción de menú inválida, un título vacío o una letra en un campo de ID. Para comprobar un fallo de conexión, intenta una consulta sin Internet y verifica que puedas seguir usando el menú.

## Organización del código

- `main.py` inicia la aplicación.
- `auxiliares/menus.py` define opciones y rangos. `auxiliares/urls.py` define las direcciones de la API.
- `negocio/negocio_*.py` envía las solicitudes de cada recurso con requests. `negocio/respuestas.py` controla el código HTTP y procesa el JSON.
- `presentación/menu_api.py` conecta el menú principal con los seis submenús. Cada módulo `presentacion_*.py` recoge los datos específicos del grupo y muestra los resultados. Las utilidades compartidas de entrada y tablas se encuentran en `presentación/ayudas.py`.
- Los archivos `__init__.py` permiten importar las funciones de los paquetes.

La estructura toma como referencia el [ejemplo de clase](https://github.com/baileytorch/IEC_N2_C1_API).

# Álbumes de actividades del curso

Una directiva de curso quiere identificar los álbumes de sus actividades y quién es responsable de cada uno. La aplicación permite listar, buscar, crear, actualizar y eliminar registros de álbumes desde una consola de Python. Algunos títulos de ejemplo son «Feria tecnológica», «Aniversario del curso» y «Paseo de fin de año».

## Alcance

Esta versión trabaja con el recurso [albums de JSONPlaceholder](https://jsonplaceholder.typicode.com/albums) descrito en la página 4 de Indicaciones_Eva04. Usa como referencia la organización del [proyecto de clase](https://github.com/baileytorch/IEC_N2_C1_API). El programa gestiona el título y el responsable de cada álbum. No se cargan imágenes. Las consultas muestran los datos de demostración de la API, cuyos títulos ya vienen definidos.

| Campo de la API | Significado en el proyecto | Cómo se obtiene |
| --- | --- | --- |
| id | Identificador del álbum | La API lo genera al crear. Para los álbumes existentes se usa del 1 al 100. |
| userId | Identificador del responsable | Se escribe un entero del 1 al 10. |
| title | Título del álbum | Se escribe un texto que no esté vacío. |

## Cómo ejecutar en Windows con VS Code

1. Abre la carpeta que contiene las carpetas auxiliares, negocio y presentación, junto con main.py.
2. Comprueba que Python 3 esté instalado. Para elegir el intérprete en VS Code puedes usar Ctrl + Mayús + P y buscar «Python: Seleccionar intérprete» con la extensión Python de Microsoft instalada.
3. Abre Terminal → Nueva terminal. Comprueba que aparezca main.py al ejecutar `dir`.
4. Ejecuta las siguientes líneas en orden, con acceso a Internet. Si Windows solo reconoce el comando `py`, úsalo en las tres líneas en lugar de `python`.

```powershell
python --version
python -m pip install requests prettytable
python main.py
```

## Cómo probar el programa

En el menú principal selecciona 1 para gestionar álbumes. Desde el submenú, prueba una fila cada vez. Pulsa Enter después de cada dato.

| Operación | Valores de entrada en orden | Resultado esperado |
| --- | --- | --- |
| Listar | 1 | Se muestran los 100 álbumes en una tabla. |
| Buscar por ID | 2 → 1 | Aparece únicamente el álbum con ID 1. |
| Probar ID inválido | 2 → abc → 101 → 1 | El programa rechaza las dos primeras entradas y acepta 1. |
| Crear | 3 → 1 → Feria tecnológica | La API simula un alta y entrega un ID de prueba. |
| Actualizar | 4 → 1 → 1 → Paseo de fin de año | Se muestra el álbum 1 con el título actualizado. |
| Eliminar | 5 → 1 | Se informa la eliminación simulada del álbum 1. |
| Volver y salir | 6 → 0 | El programa vuelve al menú principal y finaliza. |

Cada respuesta con código HTTP entre 200 y 299 se considera exitosa. La API simula POST, PUT y DELETE. Los cambios no se guardan en el servidor. Para probar PUT y DELETE utiliza un álbum original, por ejemplo el 1. Si vuelves a buscar ese álbum después de eliminarlo, aparecerán los datos originales.

## Recorrido de una consulta

1. `main.py` abre el menú principal.
2. `presentación/menu_api.py` conecta las opciones del submenú con sus funciones.
3. `presentación/presentacion_albums.py` solicita y valida el ID. Por ejemplo, el número 1.
4. `negocio/negocio_albums.py` usa la ruta definida en `auxiliares/urls.py`, agrega el ID y consulta [el álbum 1](https://jsonplaceholder.typicode.com/albums/1) con requests.
5. La función procesar_respuesta comprueba el código HTTP e interpreta el JSON. La presentación organiza los datos en una tabla con PrettyTable.

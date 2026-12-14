from .presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post,
)
from .presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment,
)
from .presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
)
from .presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo,
)
from .presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo,
)
from .presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user,
)

from .menu_api import menu_principal

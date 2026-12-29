from data.database.database import engine, Base

from data.models.usuario import Usuario
from data.models.proyecto import Proyecto
from data.models.categoria import Categoria
from data.models.etiqueta import Etiqueta
from data.models.tarea import Tarea
from data.models.subtarea import Subtarea
from data.models.comentario import Comentario
from data.models.tarea_etiqueta import TareaEtiqueta
from data.models.recordatorio import Recordatorio
from data.models.archivo_adjunto import ArchivoAdjunto
from data.models.sesion import Sesion


# Crear las tablas registradas
Base.metadata.create_all(bind=engine)

print("¡Tablas creadas correctamente!")
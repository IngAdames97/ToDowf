from data.database.database import engine, Base

from data.models.usuario import Usuario
from data.models.proyecto import Proyecto
from data.models.categoria import Categoria
from data.models.etiqueta import Etiqueta
from data.models.tarea import Tarea


# Crear las tablas registradas
Base.metadata.create_all(bind=engine)

print("¡Tablas creadas correctamente!")

from data.database.database import engine, Base

# Importamos el modelo para registrarlo en Base.metadata
from data.models.usuario import Usuario


# Crear las tablas registradas
Base.metadata.create_all(bind=engine)

print("¡Tabla de usuarios creada correctamente!")


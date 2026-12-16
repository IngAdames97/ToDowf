from data.database.database import engine

try:
    with engine.connect() as connection:
        print("¡Conexión exitosa con SQLite!")
except Exception as error:
    print(f"Error de conexión: {error}")

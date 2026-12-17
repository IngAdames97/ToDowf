from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine, event


# ==========================================
# CONFIGURACIÓN DE LA BASE DE DATOS
# ==========================================

# Ubicación raíz del proyecto ToDoWF
BASE_DIR = Path(__file__).resolve().parents[2]

# Ruta absoluta del archivo de base de datos
DATABASE_PATH = BASE_DIR / "todowf.db"

# URL de conexión
DATABASE_URL = URL.create(
    "sqlite",
    database=str(DATABASE_PATH)
)


# ==========================================
# MOTOR DE CONEXIÓN
# ==========================================

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True
)


# ==========================================
# CLASE BASE DE LOS MODELOS
# ==========================================

class Base(DeclarativeBase):
    pass


# ==========================================
# FÁBRICA DE SESIONES
# ==========================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


# ==========================================
# GENERADOR DE SESIONES
# ==========================================

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

# ==========================================
# ACTIVAR CLAVES FORÁNEAS EN SQLITE
# ==========================================

@event.listens_for(engine, "connect")
def activar_claves_foraneas(dbapi_connection, connection_record):

    dbapi_connection.execute("PRAGMA foreign_keys=ON")
# database.py — configura la conexión a SQLite y la fábrica de sesiones
# SQLAlchemy usa un "engine" para hablar con la BD y una "session" para ejecutar consultas

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# SQLite guarda la BD como un archivo local (tasks.db aparecerá en este directorio)
# check_same_thread=False es necesario para SQLite con FastAPI,
# porque FastAPI puede manejar múltiples peticiones en el mismo hilo
DATABASE_URL = "sqlite:///./tasks.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# SessionLocal es una fábrica: llamar SessionLocal() devuelve una sesión de BD
# autocommit=False significa que confirmamos manualmente; autoflush=False nos da control sobre cuándo se sincronizan los cambios
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Clase base de la que heredarán todos los modelos ORM
# SQLAlchemy la usa para rastrear qué clases Python corresponden a qué tablas en la BD
class Base(DeclarativeBase):
    pass


# Función de dependencia inyectada en los manejadores de rutas vía Depends() de FastAPI
# Abre una sesión, la cede a la ruta y luego la cierra — incluso si ocurre un error
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

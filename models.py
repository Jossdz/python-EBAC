# models.py — define la estructura de la tabla en la BD usando el ORM de SQLAlchemy
# Cada clase = una tabla; cada Column = una columna en esa tabla

from sqlalchemy import Column, Integer, String, Boolean
from database import Base


class Task(Base):
    # __tablename__ le dice a SQLAlchemy cómo nombrar la tabla en SQLite
    __tablename__ = "tasks"

    # Llave primaria — SQLite la auto-incrementa con cada nuevo registro
    id = Column(Integer, primary_key=True, index=True)

    # title es obligatorio (nullable=False significa que la BD no acepta NULL)
    title = Column(String, nullable=False)

    # description es opcional — se permite NULL
    description = Column(String, nullable=True)

    # done rastrea si la tarea está completada; por defecto False al crearla
    done = Column(Boolean, default=False)

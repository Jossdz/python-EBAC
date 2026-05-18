# schemas.py — modelos Pydantic que definen qué datos ENTRAN y SALEN de la API
# Son distintos a los modelos de SQLAlchemy: manejan validación y serialización,
# no almacenamiento en BD. Piénsalos como la "forma" del cuerpo de petición/respuesta.

from pydantic import BaseModel, ConfigDict
from typing import Optional


# Campos compartidos entre los esquemas de creación y lectura
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    done: bool = False


# Esquema para POST /tasks — lo que el cliente envía para crear una tarea
# Hereda todos los campos de TaskBase; sin id porque la BD lo genera
class TaskCreate(TaskBase):
    pass


# Esquema para PUT /tasks/{id} — todos los campos son opcionales para actualizaciones parciales
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    done: Optional[bool] = None


# Esquema para respuestas — incluye id para que el cliente sepa qué tarea fue creada/devuelta
# model_config con from_attributes=True permite que Pydantic lea datos desde objetos ORM
# de SQLAlchemy (que usan acceso por atributo) en lugar de diccionarios planos
class TaskRead(TaskBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

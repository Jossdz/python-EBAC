# crud.py — lógica pura de BD, sin lógica HTTP
# Cada función recibe una sesión de SQLAlchemy y hace exactamente una cosa.
# Separar esto del router facilita pruebas y reutilización.

from typing import Optional
from sqlalchemy.orm import Session
from models import Task
from schemas import TaskCreate, TaskUpdate


def create_task(db: Session, task_in: TaskCreate) -> Task:
    # Convierte el esquema Pydantic a una instancia del modelo SQLAlchemy
    task = Task(**task_in.model_dump())
    db.add(task)       # registra el nuevo renglón en la sesión
    db.commit()        # escribe en la BD
    db.refresh(task)   # recarga desde la BD para que task.id esté disponible
    return task


def get_tasks(db: Session) -> list[Task]:
    # .all() trae todos los registros; válido para un POC (agrega paginación en apps reales)
    return db.query(Task).all()


def get_task(db: Session, task_id: int) -> Optional[Task]:
    # .first() devuelve el registro encontrado o None si no existe
    return db.query(Task).filter(Task.id == task_id).first()


def update_task(db: Session, task_id: int, task_in: TaskUpdate) -> Optional[Task]:
    task = get_task(db, task_id)
    if task is None:
        return None

    # exclude_unset=True omite los campos que el cliente no envió,
    # así solo sobreescribimos lo que realmente se proporcionó
    for field, value in task_in.model_dump(exclude_unset=True).items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> bool:
    task = get_task(db, task_id)
    if task is None:
        return False

    db.delete(task)
    db.commit()
    return True

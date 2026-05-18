# routers/tasks.py — capa HTTP del recurso tasks
# Este archivo solo maneja petición/respuesta; todo el trabajo de BD se delega a crud.py
# APIRouter agrupa rutas relacionadas y las registra en main.py con un prefijo

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import crud
from schemas import TaskCreate, TaskRead, TaskUpdate

# prefix="/tasks" significa que todas las rutas aquí empiezan con /tasks
# tags=["tasks"] las agrupa visualmente en la interfaz /docs
router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(task_in: TaskCreate, db: Session = Depends(get_db)):
    # Depends(get_db) inyecta una sesión de BD fresca; FastAPI la cierra después de la respuesta
    return crud.create_task(db, task_in)


@router.get("/", response_model=list[TaskRead])
def list_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db)


@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if task is None:
        # HTTPException le dice a FastAPI que devuelva una respuesta JSON 404 correcta
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=TaskRead)
def update_task(task_id: int, task_in: TaskUpdate, db: Session = Depends(get_db)):
    task = crud.update_task(db, task_id, task_in)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    # 204 = éxito sin cuerpo de respuesta

from fastapi import APIRouter, HTTPException
from typing import List
from app.models.schemas import TaskCreate, TaskUpdate, TaskOut

router = APIRouter()

# In-memory "DB" (suficiente para despliegue local del ejercicio)
tasks_db: List[dict] = []
next_id: int = 1

def _reset_state_for_tests():
    """Helper solo para pruebas unitarias."""
    global tasks_db, next_id
    tasks_db = []
    next_id = 1

@router.post("/tasks", response_model=TaskOut, status_code=201)
def create_task(payload: TaskCreate):
    global next_id
    task = {"id": next_id, "title": payload.title, "description": payload.description}
    tasks_db.append(task)
    next_id += 1
    return task

@router.get("/tasks", response_model=List[TaskOut])
def list_tasks():
    return tasks_db

@router.get("/tasks/{task_id}", response_model=TaskOut)
def get_task(task_id: int):
    for t in tasks_db:
        if t["id"] == task_id:
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@router.patch("/tasks/{task_id}", response_model=TaskOut)
def update_task(task_id: int, payload: TaskUpdate):
    for t in tasks_db:
        if t["id"] == task_id:
            if payload.title is not None:
                t["title"] = payload.title
            if payload.description is not None:
                t["description"] = payload.description
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for i, t in enumerate(tasks_db):
        if t["id"] == task_id:
            tasks_db.pop(i)
            return
    raise HTTPException(status_code=404, detail="Task not found")

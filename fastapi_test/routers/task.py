from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..schemas import task as task_schema
from ..db import get_db
from ..cruds import task as task_crud


router = APIRouter()


@router.get("/tasks")
def list_tasks(db: Session = Depends(get_db)) -> List[task_schema.Task]:
    return task_crud.get_tasks_with_done(db)


@router.post("/tasks")
def create_task(
        task_body: task_schema.TaskCreate,
        db: Session = Depends(get_db)
    ) -> task_schema.TaskCreateResponse:
    return task_crud.create_task(db, task_body)


@router.put("/tasks/{task_id}", response_model=task_schema.TaskCreateResponse)
def update_task(
    task_id: int, 
    task_body: task_schema.TaskCreate,
    db: Session=Depends(get_db)):
    task = task_crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task_crud.update_task(db, task_body, original=task)


@router.delete("/tasks/{task_id}", response_model=None)
def delete_task(task_id: int, db: Session=Depends(get_db)):
    task = task_crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task_crud.delete_task(db, original=task)


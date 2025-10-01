from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session


from ..db import get_db
from ..models import task as task_model
from ..cruds import done as done_crud
from ..schemas import done as done_schema


router = APIRouter()


@router.put("/tasks/{task_id}/done")
def mark_task_as_done(task_id: int, db: Session=Depends(get_db)) -> done_schema.DoneRespone:
    done: Optional[task_model.Done] = done_crud.get_done(db, task_id)
    if done is not None:
        raise HTTPException(status_code=404, detail="Done already exists")

    return done_crud.create_done(db, task_id)


@router.delete("/tasks/{task_id}/done")
def unmark_task_as_done(task_id: int, db: Session=Depends(get_db)) -> None:
    done: Optional[task_model.Done] = done_crud.get_done(db, task_id)
    if done is None:
        raise HTTPException(status_code=404, detail="Done not found")

    return done_crud.delete_done(db, original=done)


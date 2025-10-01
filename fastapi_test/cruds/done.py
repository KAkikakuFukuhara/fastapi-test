from typing import Tuple, Optional

from sqlalchemy.orm import Session
from sqlalchemy import select, Row
from sqlalchemy.engine import Result

from ..models import task as task_model


def get_done(db: Session, task_id: int) -> Optional[task_model.Done]:
    result: Result[Tuple[task_model.Done]] = db.execute(
        select(task_model.Done).filter(task_model.Done.id == task_id)
    )
    done: Optional[Row[Tuple[task_model.Done]]] = result.first()
    return done[0] if done is not None else None


def create_done(db: Session, task_id: int) -> task_model.Done:
    done = task_model.Done(id=task_id)
    db.add(done)
    db.commit()
    db.refresh(done)
    return done


def delete_done(db: Session, original: task_model.Done):
    db.delete(original)
    db.commit()

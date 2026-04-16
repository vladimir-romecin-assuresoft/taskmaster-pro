from sqlalchemy.orm import Session

from app.exceptions import TaskNotFoundError
from app.models import Task, TaskStatus
from app.schemas import TaskCreate, TaskUpdate


def get_all(db: Session, status: TaskStatus | None = None) -> list[Task]:
    query = db.query(Task)
    if status is not None:
        query = query.filter(Task.status == status)
    return query.all()


def get_by_id(db: Session, task_id: int) -> Task:
    task = db.query(Task).filter(Task.id == task_id).first()
    if task is None:
        raise TaskNotFoundError(task_id)
    return task


def create(db: Session, payload: TaskCreate) -> Task:
    task = Task(**payload.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def update(db: Session, task_id: int, payload: TaskUpdate) -> Task:
    task = get_by_id(db, task_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete(db: Session, task_id: int) -> None:
    task = get_by_id(db, task_id)
    db.delete(task)
    db.commit()

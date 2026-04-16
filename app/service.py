from sqlalchemy.orm import Session

from app import repository
from app.models import Task, TaskStatus
from app.schemas import TaskCreate, TaskUpdate


def get_all_tasks(db: Session, status: TaskStatus | None = None) -> list[Task]:
    return repository.get_all(db, status=status)


def get_task(db: Session, task_id: int) -> Task:
    return repository.get_by_id(db, task_id)


def create_task(db: Session, payload: TaskCreate) -> Task:
    return repository.create(db, payload)


def update_task(db: Session, task_id: int, payload: TaskUpdate) -> Task:
    return repository.update(db, task_id, payload)


def delete_task(db: Session, task_id: int) -> None:
    repository.delete(db, task_id)

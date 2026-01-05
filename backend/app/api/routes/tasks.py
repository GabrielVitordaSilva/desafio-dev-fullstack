from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.deps import get_db
from app.schemas.task import TaskOut, TaskCreate, TaskUpdate
from app.services import tasks_service


router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("", response_model=list[TaskOut])
def get_tasks(db: Session = Depends(get_db)):
    return tasks_service.list_tasks(db)


@router.post("", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def post_task(payload: TaskCreate, db: Session = Depends(get_db)):
    return tasks_service.create_task(db, payload)


@router.put("/{task_id}", response_model=TaskOut)
def put_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)):
    return tasks_service.update_task(db, task_id, payload)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    tasks_service.delete_task(db, task_id)
    return None

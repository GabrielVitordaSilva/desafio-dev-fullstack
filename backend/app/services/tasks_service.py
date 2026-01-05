from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


def list_tasks(db: Session) -> list[Task]:
    stmt = select(Task).order_by(Task.id.desc())
    return list(db.scalars(stmt).all())


def create_task(db: Session, payload: TaskCreate) -> Task:
    task = Task(
        titulo=payload.titulo.strip(),
        descricao=payload.descricao.strip(),
        status="pendente",
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task_or_404(db: Session, task_id: int) -> Task:
    task = db.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task


def update_task(db: Session, task_id: int, payload: TaskUpdate) -> Task:
    task = get_task_or_404(db, task_id)

    # atualiza só o que veio
    if payload.titulo is not None:
        task.titulo = payload.titulo.strip()
    if payload.descricao is not None:
        task.descricao = payload.descricao.strip()
    if payload.status is not None:
        task.status = payload.status

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> None:
    task = get_task_or_404(db, task_id)
    db.delete(task)
    db.commit()

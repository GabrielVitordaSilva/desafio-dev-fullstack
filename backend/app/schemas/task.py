from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal, Optional


StatusTask = Literal["pendente", "concluida"]


class TaskCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=120)
    descricao: str = Field(min_length=1, max_length=500)


class TaskUpdate(BaseModel):
    # update parcial, então tudo opcional
    titulo: Optional[str] = Field(default=None, min_length=1, max_length=120)
    descricao: Optional[str] = Field(default=None, min_length=1, max_length=500)
    status: Optional[StatusTask] = None


class TaskOut(BaseModel):
    id: int
    titulo: str
    descricao: str
    status: StatusTask
    data_criacao: datetime

    class Config:
        from_attributes = True

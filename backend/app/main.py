from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
from app.models.task import Task  # noqa: F401  (import garante que model é registrado)
from app.api.routes.tasks import router as tasks_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="To-do API",
        version="1.0.0",
        description="API simples para gerenciamento de tarefas",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(tasks_router)

    @app.get("/health")
    def health():
        return {"ok": True}

    return app


app = create_app()

# Cria as tabelas na inicialização (para o desafio é suficiente)
Base.metadata.create_all(bind=engine)

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # SQLite local por padrão (arquivo)
    database_url: str = "sqlite:///./tasks.db"

    # CORS: libera o frontend local (porta 3000 no docker e 5173 no dev)
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
    ]


settings = Settings()

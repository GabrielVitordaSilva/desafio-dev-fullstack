# desafio-dev-fullstack

To-do list simples (FastAPI + React), com Docker Compose.

## Requisitos do desafio atendidos
- API REST: GET/POST/PUT/DELETE em `/tasks`
- Modelo: id, titulo, descricao, status (pendente|concluida), data_criacao
- SQLite
- Swagger/OpenAPI (FastAPI)
- Frontend React: listar/criar/editar/concluir/deletar
- Docker + docker-compose
- Testes automatizados (pytest) - 6 testes

## Como rodar localmente (sem Docker)

### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Swagger:
- http://localhost:8000/docs

Rodar testes:
```bash
pytest -q
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Abrir:
- http://localhost:5173

## Como rodar com Docker

Na raiz do projeto:
```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Swagger: http://localhost:8000/docs

## Endpoints
- GET /tasks
- POST /tasks
- PUT /tasks/{id}
- DELETE /tasks/{id}

## Decisões técnicas
- FastAPI pela documentação automática e validação simples com Pydantic.
- SQLite por ser suficiente e rápido pro escopo.
- Camadas separadas (routes -> service -> db/models) pra manter leitura fácil.
- Testes com DB temporário pra não sujar o ambiente local.

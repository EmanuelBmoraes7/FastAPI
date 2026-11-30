# FastAPI — Cadastro de Usuários

API REST assíncrona construída com **FastAPI**, **SQLAlchemy (async)** e **SQLite**, organizada em camadas (controllers, repositories, views, validators) com injeção de dependência via *composers*.

## Funcionalidades

- `POST /users` — cadastra um usuário (`user_name`, `age`, `uf`)
- `GET /users/{user_name}` — busca usuários pelo nome
- Validação de entrada com Pydantic e regras de negócio (UF válida, idade entre 0 e 120)
- Tratamento de erros personalizado (`HttpBadRequestError`)
- Testes automatizados com `pytest` / `pytest-asyncio`

## Tecnologias

Python · FastAPI · Uvicorn · SQLAlchemy 2 (async) · aiosqlite · Pydantic · Pytest · Pylint

## Estrutura

```
.
├── run.py                  # Sobe o servidor (uvicorn, porta 3001)
├── init/schema.sql         # Criação da tabela users
├── requirements.txt
└── src/
    ├── main/               # server, rotas e composers
    ├── controllers/        # regras de negócio (+ interfaces e testes)
    ├── models/             # entidades, repositories e conexão com o banco
    ├── validators/         # schemas Pydantic de entrada
    ├── views/              # camada HTTP (request/response)
    └── errors/             # tratamento de erros
```

## Como rodar

```bash
# 1. Ambiente virtual e dependências
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2. Criar o banco SQLite (schema.db) a partir do script
sqlite3 schema.db < init/schema.sql

# 3. Subir a API
python run.py
```

A API fica em `http://127.0.0.1:3001` e a documentação interativa (Swagger) em `http://127.0.0.1:3001/docs`.

## Exemplos

```bash
# Cadastrar
curl -X POST http://127.0.0.1:3001/users \
  -H "Content-Type: application/json" \
  -d '{"user_name": "Emanuel", "age": 22, "uf": "TO"}'

# Buscar por nome
curl http://127.0.0.1:3001/users/Emanuel
```

## Testes

```bash
pytest
```

## Autor

**Emanuel Borges Moraes** — [@EmanuelBmoraes7](https://github.com/EmanuelBmoraes7)

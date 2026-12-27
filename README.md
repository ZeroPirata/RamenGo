# RamenGo

API para montar um pedido de ramen: a pessoa escolhe um caldo e uma proteína, e a API registra o pedido.

**Tecnologias:** Python 3.12, FastAPI, SQLAlchemy assíncrono com asyncpg, PostgreSQL, Alembic e Docker.

## Rotas

Todas as rotas pedem a chave no cabeçalho `x-api-key`. Sem ela, a resposta é `403`.

| Método | Rota | O que faz |
|---|---|---|
| `GET` | `/broths` | Lista os caldos |
| `GET` | `/proteins` | Lista as proteínas |
| `POST` | `/orders` | Cria um pedido com `brothId` e `proteinId` |
| `POST` | `/orders/generate-id` | Devolve o número do último pedido |

Exemplo:

```bash
curl -X POST http://localhost:8000/orders \
  -H "x-api-key: sua_chave" \
  -H "Content-Type: application/json" \
  -d '{"brothId": 1, "proteinId": 1}'
```

```json
{
  "id": 1,
  "description": "Salt and Chasu Ramen",
  "image": "https://example.com/ramenChasu.png"
}
```

## Configuração

Copie o arquivo de exemplo:

```bash
cp .example.env .env
```

Mantenha as linhas que já vêm preenchidas e complete as outras:

```env
X_API_KEY=sua_chave
PATH_LOGGER=loggers/log.log
POSTGRES_USER=ramengo
POSTGRES_PASSWORD=sua_senha
POSTGRES_DB=ramengo
POSTGRES_SCHEMA=public
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

## Como executar

### Com Docker

No `.env`, use `POSTGRES_HOST=db`. Depois:

```bash
docker compose up --build
```

O contêiner espera o banco, cria as tabelas e cadastra os caldos e as proteínas.

### Sem Docker

Com Python 3.12 e um PostgreSQL rodando, crie o ambiente e instale as dependências:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Crie as tabelas e cadastre os dados iniciais:

```bash
export PYTHONPATH=$(pwd)
alembic revision --autogenerate -m "Tabelas iniciais"
alembic upgrade head
python src/database/inserts.py
```

Inicie a API:

```bash
uvicorn src.main:app --reload
```

A documentação interativa fica em http://localhost:8000/docs.

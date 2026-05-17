# SQLAlchemy Patterns

Status: Em adoção / evolução arquitetural

## Estratégia preferida

Utilizar SQLAlchemy para:
- centralização de conexões
- pooling
- integração com pandas
- APIs
- services reutilizáveis
- FastAPI
- abstração de acesso ao banco

---

## Uso preferido

Preferimos inicialmente:
- SQLAlchemy Core
- engine reutilizável
- queries explícitas

ORM apenas quando fizer sentido.

---

## Engine centralizada

Preferimos:

```python
from sqlalchemy import create_engine

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)
```

---

## Integração com pandas

Preferimos:

```python
df = pd.read_sql(query, engine)
```

---

## Estrutura preferida

```text
db/
├── engine.py
├── session.py
├── repositories/
├── queries/
└── models/
```

---

## Queries

Preferimos:
- queries organizadas
- separação entre SQL e regra de negócio
- services reutilizáveis

---

## Pooling

Preferimos:
- connection pooling
- reutilização de conexões
- pool_pre_ping

Especialmente em:
- APIs
- automações longas
- ETL recorrente

---

## Transações

Preferimos:
- controle explícito
- rollback em erro
- sessões curtas

---

## Integração futura

Planejado para:
- FastAPI
- APIs internas
- automações
- serviços locais
- MCP services
- pipelines de dados

---

## Casos comuns esperados

Utilizar para:
- APIs operacionais
- integração PostgreSQL + FastAPI
- abstração de banco
- centralização de acesso
- pipelines reutilizáveis

---

## Evolução futura

Avaliar:
- async engine
- asyncpg
- alembic
- repository pattern
- dependency injection
- background jobs
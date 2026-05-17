# FastAPI + PostgreSQL

Status: Em adoção / estudo inicial

## Estratégia preferida

Preferimos:
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- async quando fizer sentido

---

## Objetivo principal

Utilizar FastAPI para:
- APIs internas
- integrações
- automações
- ETL APIs
- serviços operacionais
- endpoints para dashboards
- APIs locais
- futuros MCP services

---

## Estrutura preferida

```text
app/
├── api/
├── services/
├── repositories/
├── models/
├── schemas/
├── db/
└── core/
```

---

## Banco de dados

Preferimos:
- PostgreSQL
- SQLAlchemy
- connection pooling

---

## Queries

Preferimos:
- repository pattern
- queries isoladas
- services separados da camada HTTP

---

## Configuração

Preferimos:
- dotenv
- settings centralizados
- variáveis de ambiente

---

## Logs

Preferimos:
- logging estruturado
- tempo de execução
- status das integrações
- rastreabilidade de erros

---

## Casos de uso esperados

### APIs operacionais

Exemplos:
- processos
- containers
- invoices
- integrações

---

### APIs de automação

Exemplos:
- disparo de jobs
- processamento de arquivos
- sincronizações

---

### APIs locais

Exemplos:
- integração entre aplicações
- dashboards internos
- automações Python

---

## Padrões desejados

Preferimos:
- tipagem forte
- rotas pequenas
- services reutilizáveis
- separação entre regra de negócio e API

---

## Futuro

Avaliar:
- asyncpg
- background tasks
- Celery
- filas
- WebSockets
- cache
- autenticação JWT
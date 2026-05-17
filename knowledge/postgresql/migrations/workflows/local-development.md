# Local Development Workflow

## Estratégia preferida

Preferimos ambiente local isolado para:
- desenvolvimento
- testes
- validação de migrations
- experimentação

---

## Banco local

Preferimos:
- PostgreSQL local
- Docker quando possível
- banco separado de produção

---

## Fluxo preferido

```text
alteração local
    ↓
migration
    ↓
validação
    ↓
teste ETL/API
    ↓
commit
```

---

## Desenvolvimento

Preferimos:
- migrations pequenas
- alterações incrementais
- validação antes de aplicar

---

## Dados locais

Preferimos:
- datasets reduzidos
- dados anonimizados quando necessário
- staging local

---

## Estrutura local

Preferimos separar:
- banco operacional
- staging
- testes

---

## Testes

Sempre validar:
- constraints
- índices
- performance básica
- impacto em ETL
- impacto em APIs
- impacto em Power BI/parquet

---

## ETL

Validar:
- UPSERT
- incremental load
- timestamps
- batch processing

---

## APIs

Validar:
- queries
- tempo de resposta
- paginação
- payloads

---

## Logs

Preferimos logar:
- migrations executadas
- tempo de execução
- quantidade de registros
- erros SQL

---

## Backup

Antes de alterações críticas:
- backup local
- dump do schema
- exportação de tabelas importantes

---

## Casos comuns no ambiente

Utilizamos ambiente local para:
- automações
- ETL
- testes FastAPI
- geração parquet
- integrações
- consolidação operacional
- troubleshooting
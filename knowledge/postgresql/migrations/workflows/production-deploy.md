# Production Deploy Workflow

## Estratégia preferida

Fluxo baseado em:
- PostgreSQL containerizado localmente
- migrations versionadas com Alembic
- GitHub Flow
- ambientes separados
- deploy automatizado via GitHub Actions

---

## Fluxo preferido

```text
desenvolvimento local
    ↓
PostgreSQL Docker
    ↓
validação local
    ↓
alembic revision
    ↓
commit
    ↓
pull request
    ↓
merge development
    ↓
GitHub Actions homolog
    ↓
testes
    ↓
pull request produção
    ↓
merge production
    ↓
deploy automatizado
    ↓
validação final
```

---

## Ambiente local

Preferimos:
- PostgreSQL containerizado
- ambiente isolado
- migrations locais antes do commit
- validação completa antes do PR

---

## Alembic

Preferimos:
- migration por alteração lógica
- versões pequenas
- nomes descritivos
- revisão antes do commit

---

## Git Flow

### development

Branch principal de integração.

Recebe:
- novas features
- migrations
- ajustes estruturais

---

### homolog

Utilizada para:
- testes integrados
- validação de migrations
- validação ETL/API
- homologação

Deploy automatizado via GitHub Actions.

---

### production

Deploy produtivo.

Após merge:
- workflow automatizado
- execução Alembic
- validação final

---

## GitHub Actions

Preferimos automação para:
- execução de migrations
- validação de schema
- testes básicos
- deploy controlado

---

## Validação em homolog

Sempre validar:
- migrations
- integridade
- ETL
- APIs
- parquet generation
- dashboards
- performance básica

---

## Produção

Deploy produtivo apenas após:
- homolog validada
- migrations testadas
- aprovação final

---

## Rollback

Alterações críticas devem avaliar:
- rollback Alembic
- restore parcial
- backup antes do deploy

---

## Observabilidade

Preferimos logar:
- migration executada
- versão aplicada
- tempo de execução
- erros
- validação pós-deploy

---

## Casos comuns no ambiente

Fluxo utilizado para:
- APIs
- ETL
- automações
- integrações
- geração parquet
- consolidação operacional
- serviços FastAPI
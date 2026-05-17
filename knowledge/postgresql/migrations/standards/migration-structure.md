# Migration Structure

## Estratégia preferida

Preferimos migrations:
- pequenas
- isoladas
- reversíveis
- descritivas

Cada migration deve resolver:
- uma alteração específica
- um objetivo claro

---

## Estrutura preferida

Separar:
- criação de tabelas
- alterações estruturais
- índices
- backfills
- seeds

Evitar migrations gigantes.

---


## Organização preferida

```text
migrations/
├── schema/
├── indexes/
├── backfills/
├── seeds/
└── rollback/
```

---

## Schema migrations

Utilizar para:
- CREATE TABLE
- ALTER TABLE
- constraints
- relacionamentos

---

## Index migrations

Separar criação de índices quando:
- tabela grande
- operação pesada
- deploy controlado

---

## Backfills

Preferimos:
- batches
- commits controlados
- logs de progresso

Especialmente em:
- tabelas grandes
- ETL
- dados históricos

---

## Rollbacks

Sempre avaliar rollback para:
- alterações críticas
- mudanças destrutivas
- remoção de colunas
- constraints

---

## Ordem preferida

Fluxo recomendado:

1. criar estrutura
2. popular dados
3. validar
4. aplicar constraints
5. criar índices pesados

---

## Timestamps

Novas tabelas devem avaliar:

```sql
created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
```

---

## Índices

Preferimos:
- índices explícitos
- índices alinhados aos filtros reais
- validar EXPLAIN ANALYZE

---

## Produção

Preferimos:
- migrations idempotentes quando possível
- deploy incremental
- validação antes de aplicar
- backup antes de mudanças críticas

---

## Casos comuns no ambiente

Utilizamos migrations para:
- ETL
- APIs
- tabelas operacionais
- integrações
- consolidação de dados
- tracking operacional
## Estratégia preferida

Preferimos utilizar:

```sql
INSERT ... ON CONFLICT DO UPDATE
```

Evitar:
- SELECT antes do INSERT
- lógica duplicada na aplicação
- múltiplas queries desnecessárias

---

## Exemplo padrão

```sql
INSERT INTO containers (
    container_number,
    status,
    updated_at
)
VALUES (
    :container_number,
    :status,
    CURRENT_TIMESTAMP
)
ON CONFLICT (container_number)
DO UPDATE SET
    status = EXCLUDED.status,
    updated_at = CURRENT_TIMESTAMP;
```

---

## Chave de conflito

Preferimos conflito baseado em:
- chave natural
- identificador operacional
- identificador externo

Exemplos:
- container_number
- invoice_number
- process_number
- integration_id

Evitar:
- depender apenas de ID interno
- duplicidade lógica

---

## Quando utilizar

Utilizar em:
- sincronizações
- ETL incremental
- APIs externas
- integrações entre sistemas
- atualização operacional
- carga recorrente

---

## Quando evitar

Evitar quando:
- histórico completo é necessário
- mudanças precisam ser auditadas individualmente
- append-only faz mais sentido

Nesses casos avaliar:
- tabelas históricas
- event sourcing
- audit tables

---

## Atualização seletiva

Evitar atualizar colunas desnecessariamente.

Preferimos:

```sql
ON CONFLICT (container_number)
DO UPDATE SET
    status = EXCLUDED.status,
    updated_at = CURRENT_TIMESTAMP
WHERE
    containers.status IS DISTINCT FROM EXCLUDED.status;
```

Objetivo:
- reduzir escrita desnecessária
- evitar lock excessivo
- melhorar performance

---

## updated_at

Sempre atualizar:
- updated_at

Preferimos:
- CURRENT_TIMESTAMP
- trigger automática quando aplicável

---

## ETL incremental

UPSERT é padrão preferido em:
- sincronizações recorrentes
- ingestão operacional
- consolidação

Especialmente em:
- integrações com APIs
- processamento de arquivos
- sincronização entre sistemas

---

## Batch processing

Preferimos:
- inserts em lote
- executemany
- COPY + merge posterior

Evitar:
- upsert linha a linha em grandes volumes

---

## Concorrência

Avaliar impacto de:
- lock
- índice de conflito
- alta frequência de escrita

Especialmente em:
- jobs paralelos
- sincronizações simultâneas

---

## Índices

Toda coluna utilizada em:
- ON CONFLICT

deve possuir:
- UNIQUE
ou
- PRIMARY KEY

---

## Evitar

### SELECT antes do INSERT

ERRADO:

```sql
SELECT ...
IF NOT EXISTS ...
INSERT ...
```

Problemas:
- race condition
- múltiplas queries
- baixa performance

---

### Atualizar todas as colunas sem necessidade

Problema:
- escrita excessiva
- lock desnecessário
- WAL maior

---

### UPSERT sem chave consistente

Problemas:
- duplicidade lógica
- inconsistência operacional

---

## Casos comuns no ambiente

### Integração entre sistemas

Preferimos:
- chave natural externa
- updated_at
- source_system

---

### ETL incremental

Preferimos:
- UPSERT por identificador operacional
- batch processing
- staging table antes da consolidação

---

### APIs

Preferimos:
- sincronização idempotente
- UPSERT incremental

---

## Padrão recomendado para staging

Fluxo preferido:

```text
staging_table
    ↓
validação
    ↓
upsert tabela final
```

Evitar:
- inserir diretamente em tabela operacional sem validação

---
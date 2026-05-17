## Colunas padrão de auditoria

Preferimos:

```sql
created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
```

---

## Colunas adicionais recomendadas

Dependendo do contexto:

```sql
created_by TEXT,
updated_by TEXT,
source_system TEXT,
batch_id TEXT,
integration_id TEXT
```

---

## source_system

Usar quando os dados podem vir de múltiplos sistemas.

Exemplos:
- MDMS
- AEMS
- MERCPLUS
- SISTER
- API externa

Objetivo:
- rastrear origem
- facilitar troubleshooting
- identificar divergência

---

## batch_id

Utilizar em:
- ETL
- ingestão
- sincronização
- processamento em lote

Objetivo:
- rastrear execução
- rollback lógico
- reconciliação

---

## created_by / updated_by

Utilizar quando:
- houver usuário operacional
- ações manuais
- sistemas híbridos

Evitar preencher manualmente em múltiplos pontos da aplicação.

Preferimos:
- camada centralizada
- trigger
- contexto da sessão

---

## Trigger para updated_at

Preferimos trigger automática.

Exemplo:

```sql
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';
```

---

## Soft delete

Quando necessário:

```sql
deleted_at TIMESTAMPTZ
```

Evitar:
- exclusão física imediata
- perda de rastreabilidade

---

## Logs operacionais

Em processos críticos, avaliar:

```sql
status TEXT,
error_message TEXT,
processed_at TIMESTAMPTZ
```

Especialmente em:
- ETL
- automações
- integrações
- filas
- processamento de PDFs
- sincronizações

---

## Evitar

### Ausência de rastreabilidade

Problemas:
- debugging difícil
- inconsistência silenciosa
- reconciliação impossível

---

### Misturar timezone local

Preferimos:
- UTC no banco
- conversão apenas na aplicação

---

### Auditoria apenas em logs externos

Dados críticos devem manter rastreabilidade no próprio banco.

---

## Índices recomendados

Avaliar índices em:
- updated_at
- batch_id
- source_system
- processed_at

---

## Casos comuns no ambiente

### Integração entre sistemas

Utilizar:
- source_system
- integration_id
- updated_at

---

### ETL incremental

Utilizar:
- batch_id
- processed_at
- updated_at

---

### Reconciliação operacional

Importante manter:
- timestamps
- origem
- status
- identificador do lote

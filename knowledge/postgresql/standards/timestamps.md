## Convenções padrão

Preferimos utilizar:

```sql
created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
```

---

## Naming conventions

Sempre utilizar:

- created_at
- updated_at

Evitar:
- data_criacao
- dt_update
- created
- modified

---

## Timezone

Preferimos:

```sql
TIMESTAMP WITH TIME ZONE
```

ou:

```sql
TIMESTAMPTZ
```

Especialmente em:
- integrações
- APIs
- sistemas distribuídos
- sincronizações

---

## Atualização automática do updated_at

Preferimos triggers para atualização automática.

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

## Evitar

### Atualizar updated_at manualmente na aplicação

Problema:
- inconsistência
- esquecimento
- divergência entre sistemas

---

### Misturar timezone local

Preferimos:
- UTC no banco
- conversão apenas na camada de apresentação

---

### Ausência de timestamps

Toda tabela operacional deve avaliar:
- created_at
- updated_at

Especialmente:
- staging
- integração
- auditoria
- tracking

---

## Casos onde created_at pode ser suficiente

Tabelas:
- históricas
- append-only
- logs imutáveis

---

## ETL incremental

Preferimos:
- updated_at indexado
- filtros incrementais por timestamp

Exemplo:

```sql
WHERE updated_at >= :last_sync
```

---

## Índices

Avaliar índice em:
- updated_at
- created_at

Especialmente em:
- ETL incremental
- dashboards
- sincronizações

---
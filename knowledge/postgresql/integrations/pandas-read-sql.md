# Pandas Read SQL

## Estratégia preferida

Preferimos:

```python
df = pd.read_sql(query, conn)
```

ou:

```python
df = pd.read_sql_query(query, conn)
```

---

## Conexão

Preferimos:
- SQLAlchemy engine
- connection pooling
- context manager

---

## ETL incremental

Preferimos filtros por:
- updated_at
- created_at
- processed_at

Exemplo:

```python
query = """
SELECT *
FROM containers
WHERE updated_at >= %(last_sync)s
"""
```

---

## DataFrames grandes

Preferimos:

```python
chunksize=10000
```

Exemplo:

```python
for chunk in pd.read_sql(query, conn, chunksize=10000):
    process(chunk)
```

---

## Tipagem

Sempre validar:
- datetime
- numeric
- timezone
- nullability

Especialmente em:
- merges
- upserts
- exportações Excel
- Power BI

---

## Logging

Preferimos logar:
- tempo de execução
- quantidade de registros
- filtros utilizados

---

## Performance

Preferimos:
- queries específicas
- colunas explícitas
- filtros incrementais

---

## Uso comum no ambiente

Utilizamos para:
- ETL
- sincronização
- ingestão de APIs
- consolidação
- exportação Excel
- validação operacional
- automações
# Python + psycopg2

## Estratégia preferida

Utilizamos psycopg2 para:
- ETL
- automações
- integrações
- sincronizações
- cargas operacionais
- scripts administrativos

---

## Conexão

Preferimos:
- dotenv
- variáveis de ambiente
- context manager
- conexão centralizada

Exemplo:

```python
import psycopg2

conn = psycopg2.connect(
    host=HOST,
    database=DATABASE,
    user=USER,
    password=PASSWORD
)
```

---

## Queries parametrizadas

Preferimos:

```python
cursor.execute(
    """
    SELECT *
    FROM containers
    WHERE container_number = %s
    """,
    (container_number,)
)
```

---

## Inserts em lote

Preferimos:
- execute_batch
- execute_values

Especialmente em:
- ETL
- sincronização
- processamento de arquivos

---

## Transações

Preferimos:
- commit explícito
- rollback em erro
- controle transacional claro

---

## Pandas

Integração frequente com:
- pandas.read_sql
- DataFrames
- exportação parquet
- consolidação operacional

---

## Logging

Preferimos logar:
- tempo de execução
- quantidade de registros
- erros SQL
- queries críticas

---

## ETL incremental

Preferimos:
- batch processing
- UPSERT operacional

---

## Performance

Preferimos:
- queries específicas
- colunas explícitas
- inserts em lote
- índices adequados

---

## Estrutura preferida

Separar:
- conexão
- queries
- transformação
- persistência

---

## Casos comuns no ambiente

Utilizamos para:
- sincronização entre sistemas
- processamento de PDFs
- automações corporativas
- ingestão de APIs
- geração de datasets
- consolidação operacional
- exportação parquet
- integração Power BI

---

## Evolução futura

Avaliar:
- SQLAlchemy
- asyncpg
- FastAPI
- connection pooling
- services reutilizáveis
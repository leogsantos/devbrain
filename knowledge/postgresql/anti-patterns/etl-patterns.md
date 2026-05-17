# PostgreSQL ETL Anti-Patterns

## Evitar inserts linha a linha

Preferimos:
- COPY
- batch inserts

## Evitar transações gigantes

Problemas:
- lock
- rollback caro

## Evitar ausência de staging tables

## Evitar misturar transformação complexa na query final
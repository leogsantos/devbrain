# PostgreSQL Query Performance Anti-Patterns

## Evitar SELECT *

Problemas:
- tráfego desnecessário
- quebra silenciosa
- pior uso de índice

## Evitar subqueries profundas

Preferimos:
- CTE
- window functions

## Evitar funções em colunas indexadas

ERRADO:
WHERE LOWER(nome) = 'leo'

Problema:
- ignora índice

## Evitar LIKE '%texto%'

Problema:
- full scan

Preferimos:
- trigram index
- full text search
# PostgreSQL + Python Anti-Patterns

## Evitar abrir conexão por linha

Preferimos:
- pooling

## Evitar queries concatenadas

ERRADO:
f"SELECT * FROM users WHERE id = {id}"

Preferimos:
- parâmetros

## Evitar pandas.read_sql sem filtros

## Evitar ausência de retry
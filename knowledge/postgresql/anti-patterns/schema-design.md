# PostgreSQL Schema Design Anti-Patterns

## Evitar tabelas sem PK

## Evitar nomes inconsistentes

Preferimos:
- snake_case

## Evitar ausência de timestamps

Preferimos:
- created_at
- updated_at

## Evitar colunas genéricas demais

ERRADO:
data1
campo_extra
valor2
# DAX Performance Anti-Patterns

## Evitar FILTER dentro de FILTER

Impacto:
- degradação severa

Preferimos:
- variáveis
- contexto controlado

## Evitar relacionamento bidirecional desnecessário

Problemas:
- ambiguidade
- performance ruim

## Evitar SUMX desnecessário

Sempre avaliar:
- medida simples resolve?
- agregação já existe?

## Evitar medidas gigantes

Preferimos:
- medidas auxiliares
- reutilização
- naming claro
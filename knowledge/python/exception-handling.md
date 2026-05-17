# Python Exception Handling Anti-Patterns

## Evitar relançar exceções desnecessariamente

ERRADO:
- capturar Exception genérico
- apenas dar raise novamente
- quebrar pipelines inteiros

Preferimos:
- retornar DataFrame vazio quando aplicável
- logs estruturados
- continuar processamento em lote

## Evitar prints em automações

Preferimos:
- logging
- logs estruturados
- status claros

## Evitar caminhos hardcoded

Preferimos:
- pathlib
- variáveis de ambiente
- arquivos de configuração yml
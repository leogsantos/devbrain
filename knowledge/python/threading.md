# Threading Anti-Patterns

## Evitar travar interface PyQt6

Nunca:
- executar loops pesados na UI thread

Preferimos:
- QThread
- ThreadPoolExecutor

## Evitar múltiplas threads sem controle

Problemas:
- race conditions
- UI inconsistente
- memória

Preferimos:
- thread pools
- controle de fila
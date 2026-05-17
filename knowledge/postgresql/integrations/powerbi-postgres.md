# Power BI + PostgreSQL

## Estratégia atual

Preferimos evitar conexão direta entre:
- Power BI
- PostgreSQL operacional

Motivos:
- ausência de suporte corporativo ao Power BI Service
- evitar dependência de gateway
- reduzir carga no banco operacional
- desacoplar consumo analítico

---

## Estratégia preferida

Utilizar PostgreSQL como:
- camada operacional
- consolidação
- staging
- processamento

E distribuir dados via:
- arquivos parquet
- APIs
- datasets intermediários

---

## Distribuição via Parquet

Preferimos:
- exportação automatizada
- parquet por domínio
- parquet incremental quando possível

Exemplos:
- containers.parquet
- processes.parquet
- invoices.parquet

---

## Armazenamento

Preferimos:
- SharePoint
- pastas organizadas por domínio
- datasets desacoplados do banco operacional

---

## Estratégia de atualização

Fluxo preferido:

```text
PostgreSQL
    ↓
Python ETL
    ↓
Parquet
    ↓
SharePoint
    ↓
Power BI
```

---

## Benefícios

- menor carga no PostgreSQL
- desacoplamento
- datasets reutilizáveis
- refresh mais simples
- distribuição centralizada
- melhor controle operacional

---

## APIs

Avaliar FastAPI para:
- endpoints operacionais
- datasets específicos
- integrações internas
- consumo incremental

---

## Transformações

Preferimos:
- transformação pesada no PostgreSQL
- consolidação antes da exportação
- views específicas para analytics

---

## Casos comuns no ambiente

Utilizamos PostgreSQL para:
- consolidação operacional
- ETL
- integração entre sistemas
- geração de datasets analíticos
- exportação para BI

---

## Estratégia futura

Avaliar:
- FastAPI
- datasets incrementais
- lakehouse local
- DuckDB
- cache analítico
- automação de refresh
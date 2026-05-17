# ClaudeSkills

Base de conhecimento modular e versionada para gestão de contexto técnico.
Exposta via MCP server para Claude e GPT no VSCode e Claude Desktop.

---

## Estrutura

```
ClaudeSkills/
├── knowledge/               <- base de conhecimento
│   ├── postgresql/          <- patterns, anti-patterns, standards, integrations
│   ├── python/              <- convenções de código
│   ├── powerbi/             <- DAX, data modeling
│   ├── docker/              <- compose, desenvolvimento
│   ├── github/              <- actions, CI/CD
│   ├── architecture/        <- decisões arquiteturais
│   └── business/            <- stakeholders, processos, pain-points, decisões
├── mcp-server/
│   ├── main.py              <- utilitários compartilhados (paths, busca)
│   ├── mcp_server.py        <- MCP server (Claude + GPT no VSCode)
│   ├── requirements.txt
│   ├── README.md
│   └── DEVELOPMENT.md
├── .claude/                 <- contexto global (CLAUDE.md + commands/)
├── scripts/                 <- utilitários internos
├── install.ps1              <- setup inicial (rodar uma vez por máquina)
└── ARCHITECTURE.md
```

---

## Setup inicial

```powershell
cd D:\RepositoryGithub\ClaudeSkills
.\install.ps1
```

O script:
- Verifica Python >= 3.10
- Instala dependências (`mcp-server/requirements.txt`)
- Configura MCP no VSCode via `%APPDATA%\Code\User\mcp.json` — funciona com Claude e GPT no Copilot Chat — e habilita `chat.mcp.enabled` no `settings.json`
- Configura MCP no Claude Desktop (`%APPDATA%\Claude\claude_desktop_config.json`)
- Registra no Claude Code CLI (se disponível)

A lógica de merge do `mcp.json` e `settings.json` fica em `scripts/configure_vscode.py`,
que lida corretamente com o formato JSONC do VSCode.

Após o install:
1. Reinicie o VSCode e o Claude Desktop
2. No VSCode: `Ctrl+Shift+P` → `MCP: List Servers` → selecione `claudeskills` → clique em **Start**

---

## Como funciona

O MCP server expõe a pasta `knowledge/` como ferramentas para qualquer modelo
conectado via MCP. Tanto Claude quanto GPT (via GitHub Copilot Chat) consultam
o mesmo servidor.

Ferramentas disponíveis:

| Ferramenta | Descrição |
|------------|-----------|
| `list_areas` | lista as áreas disponíveis |
| `get_area_context` | retorna convenções de uma área (ex: postgresql, python) |
| `get_file` | retorna um arquivo específico |
| `search_context` | busca textual em todos os documentos |
| `get_full_context` | retorna tudo concatenado (usar com moderação) |

---

## Adicionar conteúdo

Crie um `.md` na pasta correspondente dentro de `knowledge/`:

```
knowledge/postgresql/patterns/novo-padrao.md
knowledge/business/decisions/decisao-2026.md
```

O arquivo fica disponível automaticamente na próxima sessão.
Nenhuma mudança de código necessária.
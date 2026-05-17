"""
ClaudeSkills MCP Server
=======================
Servidor MCP local que expõe o repositório ClaudeSkills como ferramentas
para o Claude Code. Em vez de importar arquivos estáticos no CLAUDE.md,
o Claude consulta este servidor dinamicamente conforme a necessidade.

Uso:
    python server.py

Configuração no Claude Code:
    claude mcp add claudeskills -- python /caminho/para/server.py
"""

from pathlib import Path
from mcp.server.fastmcp import FastMCP

# Raiz do repo ClaudeSkills (dois níveis acima de mcp-server/)
ROOT = Path(__file__).parent.parent.resolve()

# Pastas que não contêm contexto relevante para o Claude
EXCLUDE = {".claude", ".git", "scripts", "mcp-server", "professional", "repos"}

mcp = FastMCP(
    name="claudeskills",
    instructions=(
        "Use estas ferramentas para consultar convenções, padrões e preferências "
        "do desenvolvedor antes de gerar código, documentação ou qualquer entrega. "
        "Prefira buscar o contexto relevante em vez de assumir padrões genéricos."
    ),
)


# ---------------------------------------------------------------------------
# Helpers internos
# ---------------------------------------------------------------------------

def _is_excluded(path: Path) -> bool:
    """Verifica se o arquivo está em uma pasta excluída."""
    return any(part in EXCLUDE for part in path.parts)


def _read_md_files(folder: Path) -> str:
    """Lê todos os .md de uma pasta recursivamente e retorna o conteúdo concatenado."""
    if not folder.exists():
        return ""

    parts = []
    for md_file in sorted(folder.rglob("*.md")):
        if _is_excluded(md_file):
            continue
        relative = md_file.relative_to(ROOT)
        content = md_file.read_text(encoding="utf-8").strip()
        if content:
            parts.append(f"### {relative}\n\n{content}")

    return "\n\n---\n\n".join(parts)


# ---------------------------------------------------------------------------
# Ferramentas MCP
# ---------------------------------------------------------------------------

@mcp.tool()
def list_areas() -> str:
    """
    Lista todas as áreas de conhecimento disponíveis no ClaudeSkills.
    Use antes de buscar convenções para saber o que está disponível.
    """
    areas = []
    for item in sorted(ROOT.iterdir()):
        if item.is_dir() and item.name not in EXCLUDE and not item.name.startswith("."):
            md_count = sum(1 for _ in item.rglob("*.md"))
            if md_count > 0:
                areas.append(f"- {item.name}/ ({md_count} arquivo(s))")

    if not areas:
        return "Nenhuma área encontrada."

    return "Áreas disponíveis:\n" + "\n".join(areas)


@mcp.tool()
def get_area_context(area: str) -> str:
    """
    Retorna todas as convenções e padrões de uma área específica.

    Exemplos de área: postgresql, python, powerbi, docker, github, architecture, business.
    Use list_areas() para ver todas as áreas disponíveis.

    Args:
        area: Nome da pasta de nível raiz (ex: "postgresql", "python")
    """
    folder = ROOT / area
    if not folder.exists():
        available = [d.name for d in ROOT.iterdir() if d.is_dir() and d.name not in EXCLUDE]
        return f"Área '{area}' não encontrada. Disponíveis: {', '.join(sorted(available))}"

    content = _read_md_files(folder)
    if not content:
        return f"Nenhum conteúdo encontrado em '{area}'."

    return f"# Contexto: {area}\n\n{content}"


@mcp.tool()
def get_file(relative_path: str) -> str:
    """
    Retorna o conteúdo de um arquivo específico do ClaudeSkills.
    Use quando precisar de um padrão específico sem carregar a área inteira.

    Args:
        relative_path: Caminho relativo à raiz do repo
                       (ex: "postgresql/patterns/upsert-pattern.md")
    """
    target = ROOT / relative_path
    if not target.exists():
        return f"Arquivo não encontrado: {relative_path}"
    if not target.suffix == ".md":
        return "Apenas arquivos .md são suportados."

    return target.read_text(encoding="utf-8")


@mcp.tool()
def search_context(query: str) -> str:
    """
    Busca por uma palavra-chave em todos os arquivos do ClaudeSkills.
    Retorna os trechos relevantes encontrados.

    Args:
        query: Termo de busca (ex: "upsert", "exception", "DAX", "logging")
    """
    query_lower = query.lower()
    results = []

    for md_file in sorted(ROOT.rglob("*.md")):
        if _is_excluded(md_file):
            continue

        content = md_file.read_text(encoding="utf-8")
        if query_lower not in content.lower():
            continue

        # Retorna as linhas que contêm o termo com 2 linhas de contexto
        lines = content.splitlines()
        matches = []
        for i, line in enumerate(lines):
            if query_lower in line.lower():
                start = max(0, i - 2)
                end = min(len(lines), i + 3)
                snippet = "\n".join(lines[start:end])
                matches.append(snippet)

        if matches:
            relative = md_file.relative_to(ROOT)
            results.append(f"### {relative}\n\n" + "\n...\n".join(matches))

    if not results:
        return f"Nenhum resultado para '{query}'."

    header = f"# Resultados para '{query}' ({len(results)} arquivo(s))\n\n"
    return header + "\n\n---\n\n".join(results)


@mcp.tool()
def get_full_context() -> str:
    """
    Retorna todo o contexto do ClaudeSkills concatenado.
    Use com moderação — prefira get_area_context() para contextos específicos.
    Útil no início de sessões de planejamento ou arquitetura.
    """
    content = _read_md_files(ROOT)
    if not content:
        return "Nenhum conteúdo encontrado."

    return f"# Contexto completo — ClaudeSkills\n\n{content}"


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mcp.run()

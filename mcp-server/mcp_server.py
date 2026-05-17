"""
MCP Server — ClaudeSkills
Expõe a base de conhecimento como ferramentas para o Claude via protocolo MCP.

Uso:
    python mcp_server.py

Registrar no Claude Code (uma vez):
    claude mcp add claudeskills -- python D:\\RepositoryGithub\\ClaudeSkills\\mcp-server\\mcp_server.py

Ou via claude_desktop_config.json (gerado pelo install.ps1).
"""

import logging
import sys
from pathlib import Path

# Garante que main.py (mesmo diretório) seja importável independente do cwd
sys.path.insert(0, str(Path(__file__).parent))

from mcp.server.fastmcp import FastMCP
from main import (
    PROJECT_ROOT,
    EXCLUDE_DIRS,
    get_knowledge_root,
    is_excluded,
    read_md_files,
    search_docs,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(name)s:%(message)s",
)
logger = logging.getLogger(__name__)

mcp = FastMCP(
    name="claudeskills",
    instructions=(
        "Use estas ferramentas para consultar convenções, padrões e preferências "
        "do desenvolvedor antes de gerar código ou documentação. "
        "Prefira buscar contexto relevante em vez de assumir padrões genéricos. "
        "Comece com list_areas() para descobrir o que está disponível."
    ),
)


# ── Ferramentas ───────────────────────────────────────────────────────────────

@mcp.tool()
def list_areas() -> str:
    """
    Lista todas as áreas de conhecimento disponíveis.
    Use antes de buscar para saber o que está disponível.
    """
    root = get_knowledge_root()
    areas = []

    for item in sorted(root.iterdir()):
        if not item.is_dir():
            continue
        if item.name in EXCLUDE_DIRS or item.name.startswith("."):
            continue
        md_count = sum(1 for f in item.rglob("*.md") if not is_excluded(f))
        if md_count > 0:
            areas.append(f"- {item.name}/ ({md_count} arquivo(s))")

    if not areas:
        return "Nenhuma área encontrada."

    return "Areas disponíveis:\n" + "\n".join(areas)


@mcp.tool()
def get_area_context(area: str) -> str:
    """
    Retorna todas as convenções e padrões de uma área específica.

    Args:
        area: Nome da área (ex: postgresql, python, powerbi, docker, github, business)
    """
    root = get_knowledge_root()
    folder = root / area

    if not folder.exists():
        available = sorted(d.name for d in root.iterdir() if d.is_dir())
        return f"Area '{area}' não encontrada. Disponíveis: {', '.join(available)}"

    content = read_md_files(folder)
    if not content:
        return f"Nenhum conteúdo encontrado em '{area}'."

    return f"# Contexto: {area}\n\n{content}"


@mcp.tool()
def get_file(relative_path: str) -> str:
    """
    Retorna o conteúdo de um arquivo específico.

    Args:
        relative_path: Caminho relativo à raiz do repo
                       (ex: knowledge/postgresql/patterns/upsert-pattern.md)
    """
    target = PROJECT_ROOT / relative_path

    if not target.exists():
        return f"Arquivo não encontrado: {relative_path}"
    if target.suffix != ".md":
        return "Apenas arquivos .md são suportados."

    return target.read_text(encoding="utf-8")


@mcp.tool()
def search_context(query: str) -> str:
    """
    Busca por palavra-chave em todos os arquivos.
    Retorna trechos relevantes com contexto de 2 linhas ao redor do match.

    Args:
        query: Termo de busca (ex: upsert, exception, DAX, logging)
    """
    results = search_docs(query)

    if not results:
        return f"Nenhum resultado para '{query}'."

    parts = []
    for r in results:
        snippets_text = "\n...\n".join(r["snippets"])
        parts.append(f"### {r['file']}\n\n{snippets_text}")

    header = f"# Resultados para '{query}' ({len(results)} arquivo(s))\n\n"
    return header + "\n\n---\n\n".join(parts)


@mcp.tool()
def get_full_context() -> str:
    """
    Retorna todo o contexto do ClaudeSkills concatenado.
    Use com moderação — prefira get_area_context() para contextos específicos.
    Indicado para sessões de planejamento ou arquitetura ampla.
    """
    root = get_knowledge_root()
    content = read_md_files(root)

    if not content:
        return "Nenhum conteúdo encontrado."

    return f"# Contexto completo — ClaudeSkills\n\n{content}"


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    logger.info(f"Iniciando MCP Server — ClaudeSkills")
    logger.info(f"Raiz do projeto: {PROJECT_ROOT}")
    logger.info(f"Raiz do conhecimento: {get_knowledge_root()}")
    mcp.run()

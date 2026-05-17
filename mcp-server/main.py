"""
Utilitários compartilhados — ClaudeSkills
Módulo central usado pelo mcp_server.py e api_server.py.
Gerencia paths, leitura de arquivos e busca textual.
"""

import logging
from pathlib import Path

logger = logging.getLogger(__name__)

# Raiz do projeto (parent de mcp-server/)
PROJECT_ROOT = Path(__file__).parent.parent.resolve()

# Pasta de conhecimento (criada após rodar install.ps1)
KNOWLEDGE_ROOT = PROJECT_ROOT / "knowledge"

# Pastas excluídas da indexação
EXCLUDE_DIRS = {
    ".claude", ".git", "mcp-server", "scripts",
    "repos", "professional", "embeddings",
}


# ── Helpers ──────────────────────────────────────────────────────────────────

def get_knowledge_root() -> Path:
    """
    Retorna a raiz do conhecimento.
    Usa knowledge/ se existir (pós install.ps1), senão usa PROJECT_ROOT.
    """
    if KNOWLEDGE_ROOT.exists():
        return KNOWLEDGE_ROOT
    logger.warning("Pasta knowledge/ não encontrada. Usando raiz do projeto.")
    return PROJECT_ROOT


def is_excluded(path: Path) -> bool:
    """Retorna True se o arquivo está em diretório excluído."""
    return any(part in EXCLUDE_DIRS for part in path.parts)


def read_md_files(folder: Path) -> str:
    """
    Lê todos os .md de uma pasta recursivamente.
    Retorna conteúdo concatenado com separadores.
    """
    if not folder.exists():
        return ""

    parts = []
    for md_file in sorted(folder.rglob("*.md")):
        if is_excluded(md_file):
            continue
        relative = md_file.relative_to(PROJECT_ROOT)
        content = md_file.read_text(encoding="utf-8").strip()
        if content:
            parts.append(f"### {relative}\n\n{content}")

    return "\n\n---\n\n".join(parts)


def get_all_files() -> list[dict]:
    """
    Coleta todos os arquivos .md do projeto.
    Retorna lista de dicts com path e content.
    """
    root = get_knowledge_root()
    files = []

    for md_file in sorted(root.rglob("*.md")):
        if is_excluded(md_file):
            continue
        try:
            content = md_file.read_text(encoding="utf-8")
            files.append({
                "path": str(md_file.relative_to(PROJECT_ROOT)),
                "content": content,
            })
        except Exception as e:
            logger.warning(f"Erro ao ler {md_file}: {e}")

    return files


def search_docs(query: str) -> list[dict]:
    """
    Busca por termo em todos os documentos.
    Retorna lista de matches com file e snippets (2 linhas de contexto).
    """
    query_lower = query.lower()
    results = []
    root = get_knowledge_root()

    for md_file in sorted(root.rglob("*.md")):
        if is_excluded(md_file):
            continue

        try:
            content = md_file.read_text(encoding="utf-8")
        except Exception as e:
            logger.warning(f"Erro ao ler {md_file}: {e}")
            continue

        if query_lower not in content.lower():
            continue

        lines = content.splitlines()
        matches = []
        for i, line in enumerate(lines):
            if query_lower in line.lower():
                start = max(0, i - 2)
                end = min(len(lines), i + 3)
                matches.append("\n".join(lines[start:end]))

        if matches:
            results.append({
                "file": str(md_file.relative_to(PROJECT_ROOT)),
                "snippets": matches,
            })

    return results

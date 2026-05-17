"""
Configura o MCP server do ClaudeSkills nos arquivos de configuracao do VSCode.
Chamado pelo install.ps1 — nao rodar diretamente.

Uso:
    python configure_vscode.py <vscode_user_dir> <python_path> <mcp_script_path>
"""

import json
import re
import sys
from pathlib import Path


def load_jsonc(path: Path) -> dict:
    """Le e parseia um arquivo JSON/JSONC removendo comentarios."""
    raw = path.read_text(encoding="utf-8")
    cleaned = re.sub(r"(?m)^\s*//.*$", "", raw)
    cleaned = re.sub(r"/\*[\s\S]*?\*/", "", cleaned)
    cleaned = re.sub(r",(\s*[}\]])", r"\1", cleaned)
    return json.loads(cleaned)


def configure_mcp_json(vscode_user_dir: Path, python_path: str, mcp_script: str) -> None:
    """Escreve a configuracao do servidor em mcp.json (formato novo do VSCode)."""
    mcp_json_path = vscode_user_dir / "mcp.json"

    if mcp_json_path.exists():
        try:
            config = load_jsonc(mcp_json_path)
        except Exception as e:
            print(f"Aviso - nao foi possivel parsear mcp.json: {e}. Recriando.")
            config = {}
    else:
        config = {}

    config.setdefault("servers", {})["claudeskills"] = {
        "type":    "stdio",
        "command": python_path,
        "args":    [mcp_script],
    }

    mcp_json_path.write_text(
        json.dumps(config, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"mcp.json: {mcp_json_path}")


def configure_settings_json(vscode_user_dir: Path) -> None:
    """Garante chat.mcp.enabled no settings.json."""
    settings_path = vscode_user_dir / "settings.json"

    if settings_path.exists():
        try:
            settings = load_jsonc(settings_path)
        except Exception as e:
            print(f"Aviso - nao foi possivel parsear settings.json: {e}")
            return
    else:
        settings = {}

    if settings.get("chat.mcp.enabled") is True:
        return  # ja esta configurado

    settings["chat.mcp.enabled"] = True
    settings_path.write_text(
        json.dumps(settings, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )
    print("settings.json: chat.mcp.enabled = true")


def main() -> None:
    if len(sys.argv) != 4:
        print("Uso: configure_vscode.py <vscode_user_dir> <python_path> <mcp_script_path>")
        sys.exit(1)

    vscode_user_dir = Path(sys.argv[1])
    python_path     = sys.argv[2]
    mcp_script      = sys.argv[3]

    if not vscode_user_dir.exists():
        print(f"Diretorio nao encontrado: {vscode_user_dir}")
        sys.exit(1)

    configure_mcp_json(vscode_user_dir, python_path, mcp_script)
    configure_settings_json(vscode_user_dir)
    print("ok")


if __name__ == "__main__":
    main()

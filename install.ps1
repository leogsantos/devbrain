# install.ps1 - Setup do ClaudeSkills
# Instala dependencias e configura o MCP server no Claude Desktop e VSCode.
# Executar uma vez por maquina apos clonar o repositorio.
#
# Uso:
#   cd D:\RepositoryGithub\ClaudeSkills
#   .\install.ps1

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepoRoot   = Split-Path -Parent $MyInvocation.MyCommand.Path
$McpScript  = Join-Path $RepoRoot "mcp-server\mcp_server.py"
$PythonPath = (python -c "import sys; print(sys.executable)" 2>&1).Trim()

Write-Host ""
Write-Host "=== ClaudeSkills - Setup ==="
Write-Host ""


# --- 1. Verificar Python >= 3.10 ---------------------------------------------

Write-Host "[1/4] Verificando Python..."

try {
    $PythonVersion = python --version 2>&1
} catch {
    Write-Error "Python nao encontrado. Instale Python 3.10+ e adicione ao PATH."
    exit 1
}

if ($PythonVersion -notmatch "Python (\d+)\.(\d+)") {
    Write-Error "Nao foi possivel determinar a versao do Python."
    exit 1
}

if ([int]$Matches[1] -lt 3 -or ([int]$Matches[1] -eq 3 -and [int]$Matches[2] -lt 10)) {
    Write-Error "Python 3.10+ necessario. Encontrado: $PythonVersion"
    exit 1
}

Write-Host "    OK - $PythonVersion"


# --- 2. Instalar dependencias ------------------------------------------------

Write-Host ""
Write-Host "[2/4] Instalando dependencias..."

$RequirementsPath = Join-Path $RepoRoot "mcp-server\requirements.txt"

try {
    python -m pip install -r $RequirementsPath --quiet
    Write-Host "    OK - dependencias instaladas"
} catch {
    Write-Error "Erro ao instalar dependencias: $_"
    exit 1
}


# --- 3. Configurar VSCode (MCP para Copilot Chat) ----------------------------

Write-Host ""
Write-Host "[3/4] Configurando MCP server no VSCode..."

$VsCodeUserDir   = Join-Path $env:APPDATA "Code\User"
$ConfigureScript = Join-Path $RepoRoot "scripts\configure_vscode.py"

try {
    $Result = python $ConfigureScript $VsCodeUserDir $PythonPath $McpScript 2>&1
    if ($Result -match "ok") {
        Write-Host "    OK - mcp.json e settings.json atualizados"
        $Result | Where-Object { $_ -notmatch "^ok$" } | ForEach-Object { Write-Host "    $_" }
    } else {
        Write-Host "    Erro - $Result"
    }
} catch {
    Write-Host "    Erro ao configurar VSCode: $_"
}

Write-Host "    Caminho: $VsCodeUserDir"


# --- 4. Configurar Claude Desktop + Claude Code CLI --------------------------

Write-Host ""
Write-Host "[4/4] Configurando Claude Desktop e Claude Code CLI..."

$ClaudeConfigDir  = Join-Path $env:APPDATA "Claude"
$ClaudeConfigPath = Join-Path $ClaudeConfigDir "claude_desktop_config.json"
$ServerEntry      = [PSCustomObject]@{ command = $PythonPath; args = @($McpScript) }

if (Test-Path $ClaudeConfigPath) {
    $Cfg = Get-Content $ClaudeConfigPath -Raw | ConvertFrom-Json
    if (-not $Cfg.PSObject.Properties["mcpServers"]) {
        $Cfg | Add-Member -MemberType NoteProperty -Name "mcpServers" -Value ([PSCustomObject]@{})
    }
    $Cfg.mcpServers | Add-Member -MemberType NoteProperty -Name "claudeskills" -Value $ServerEntry -Force
    $Cfg | ConvertTo-Json -Depth 10 | Set-Content $ClaudeConfigPath -Encoding UTF8
    Write-Host "    OK - claude_desktop_config.json atualizado"
} else {
    if (-not (Test-Path $ClaudeConfigDir)) {
        New-Item -ItemType Directory -Path $ClaudeConfigDir | Out-Null
    }
    $NewCfg = [PSCustomObject]@{ mcpServers = [PSCustomObject]@{ claudeskills = $ServerEntry } }
    $NewCfg | ConvertTo-Json -Depth 10 | Set-Content $ClaudeConfigPath -Encoding UTF8
    Write-Host "    OK - claude_desktop_config.json criado"
}

$ClaudeCmd = Get-Command claude -ErrorAction SilentlyContinue
if ($ClaudeCmd) {
    try {
        claude mcp remove claudeskills 2>&1 | Out-Null
        claude mcp add claudeskills -- python $McpScript 2>&1 | Out-Null
        Write-Host "    OK - registrado no Claude Code CLI"
    } catch {
        Write-Host "    Aviso - Claude Code CLI: $_"
    }
}


# --- Resumo ------------------------------------------------------------------

Write-Host ""
Write-Host "=== Setup concluido ==="
Write-Host ""
Write-Host "VSCode (Copilot Chat):  $VsCodeSettingsPath"
Write-Host "Claude Desktop:         $ClaudeConfigPath"
Write-Host ""
Write-Host "Reinicie o VSCode e o Claude Desktop para o MCP ser reconhecido."
Write-Host ""

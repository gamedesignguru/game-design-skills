# Sync Four Brothers landing page, catalog manifest, skills, and MCP server to WSL staging
$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location (Join-Path $RepoRoot "site")

# Ensure root-relative build (base: /) for WSL/OCI hosting
Remove-Item Env:VITE_BASE -ErrorAction SilentlyContinue
npm run build
if ($LASTEXITCODE -ne 0) { throw "Vite build failed" }

wsl -e bash -lc @"
set -euo pipefail
TARGET="\$HOME/web_projects/skills.gamedesignguru.com"
mkdir -p "\$TARGET/site/dist" "\$TARGET/site/src/data" "\$TARGET/mcp-server" "\$TARGET/.skills" "\$TARGET/nginx"
rsync -a --delete "/mnt/c/_projects/game-design-skills/site/dist/" "\$TARGET/site/dist/"
cp "/mnt/c/_projects/game-design-skills/site/src/data/catalog.json" "\$TARGET/site/src/data/catalog.json"
rsync -a --delete --exclude '.env' --exclude 'data/' --exclude '__pycache__/' "/mnt/c/_projects/game-design-skills/mcp-server/" "\$TARGET/mcp-server/"
rsync -a --delete "/mnt/c/_projects/game-design-skills/.skills/" "\$TARGET/.skills/"
echo "Synced to \$TARGET"
"@

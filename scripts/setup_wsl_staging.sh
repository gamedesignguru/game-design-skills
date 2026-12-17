#!/usr/bin/env bash
set -euo pipefail

SRC="/mnt/c/_projects/game-design-skills"
TARGET="$HOME/web_projects/skills.gamedesignguru.com"

if [ -s "$HOME/.nvm/nvm.sh" ]; then
  # Load nvm for Node 22
  set +u
  source "$HOME/.nvm/nvm.sh"
  nvm use 22 || nvm use 20 || true
  set -u
fi

export PATH="$HOME/.bun/bin:$PATH"

mkdir -p "$TARGET/site" "$TARGET/mcp-server" "$TARGET/.skills" "$TARGET/nginx" "$TARGET/logs"

# 1. Sync site source cleanly (excluding Windows node_modules if any)
rsync -a --delete --exclude 'node_modules/' --exclude 'dist/' "$SRC/site/" "$TARGET/site/"

# 2. Build inside WSL (GitHub Pages base check first, then root '/' for staging & OCI)
cd "$TARGET/site"
if [ ! -d "node_modules/.bin" ]; then
  if command -v bun >/dev/null 2>&1; then
    bun install --no-save || npm install --no-audit --no-fund
  else
    npm install --no-audit --no-fund
  fi
fi

VITE_BASE=/game-design-skills/ npm run build
unset VITE_BASE
npm run build
test -f "$TARGET/site/dist/index.html"

# Mirror built dist/ back to Windows repo (gitignored)
mkdir -p "$SRC/site/dist"
rsync -a --delete "$TARGET/site/dist/" "$SRC/site/dist/"

# 3. Sync mcp-server and .skills
rsync -a --delete --exclude '.env' --exclude 'data/' --exclude '__pycache__/' "$SRC/mcp-server/" "$TARGET/mcp-server/"
rsync -a --delete "$SRC/.skills/" "$TARGET/.skills/"

# 4. Write staging Nginx vhost config
cat > "$TARGET/nginx/staging-skills.gamedesignguru.com.conf" <<'NGINX'
server {
    listen 80;
    server_name staging-skills.gamedesignguru.com;

    access_log /var/log/nginx/staging-skills.gamedesignguru.com.access.log;
    error_log /var/log/nginx/staging-skills.gamedesignguru.com.error.log;

    location /api/ {
        proxy_pass http://127.0.0.1:3020;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /mcp {
        proxy_pass http://127.0.0.1:3020;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location = /health {
        proxy_pass http://127.0.0.1:3020;
    }

    location / {
        proxy_pass http://127.0.0.1:3018;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}

# Localhost preview port for Windows browser without hosts/SSL edits
server {
    listen 8089;
    listen [::]:8089;
    server_name localhost 127.0.0.1;

    location /api/ {
        proxy_pass http://127.0.0.1:3020;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
    }

    location /mcp {
        proxy_pass http://127.0.0.1:3020;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
    }

    location = /health {
        proxy_pass http://127.0.0.1:3020;
    }

    location / {
        proxy_pass http://127.0.0.1:3018;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
    }
}
NGINX

# 5. Install Python venv & deps for mcp-server
if [ ! -d "$TARGET/venv" ]; then
  python3 -m venv "$TARGET/venv"
fi
"$TARGET/venv/bin/pip" install -q -r "$TARGET/mcp-server/requirements.txt"

# 6. Start staging web (3018) and API/MCP (3020) via PM2 if available, else nohup
if command -v pm2 >/dev/null 2>&1; then
  pm2 delete skills-web-staging skills-api-staging 2>/dev/null || true
  pm2 start "python3 -m http.server 3018 --bind 127.0.0.1 --directory $TARGET/site/dist" --name skills-web-staging
  pm2 start "$TARGET/venv/bin/python3" --name skills-api-staging --interpreter none --cwd "$TARGET/mcp-server" -- -m uvicorn http_server:app --host 127.0.0.1 --port 3020
  pm2 save || true
else
  pkill -f "http.server 3018" 2>/dev/null || true
  pkill -f "http_server:app.*3020" 2>/dev/null || true
  nohup python3 -m http.server 3018 --bind 127.0.0.1 --directory "$TARGET/site/dist" > "$TARGET/logs/web.log" 2>&1 &
  cd "$TARGET/mcp-server"
  nohup "$TARGET/venv/bin/uvicorn" http_server:app --host 127.0.0.1 --port 3020 > "$TARGET/logs/api.log" 2>&1 &
fi

# 7. Enable Nginx if passwordless sudo is configured
if sudo -n true 2>/dev/null; then
  sudo ln -sfn "$TARGET/nginx/staging-skills.gamedesignguru.com.conf" /etc/nginx/sites-enabled/staging-skills.gamedesignguru.com.conf
  sudo nginx -t
  sudo systemctl reload nginx || true
  echo "NGINX_ENABLED=1"
else
  echo "NGINX_ENABLED=0 (sudo requires password)"
fi

# 8. Health & MCP checks
for i in $(seq 1 15); do
  if curl -fsS http://127.0.0.1:3018/ >/dev/null 2>&1 && curl -fsS http://127.0.0.1:3020/health >/dev/null 2>&1; then
    break
  fi
  sleep 1
done

echo "=== WEB 3018 CHECK ==="
curl -fsS http://127.0.0.1:3018/ | grep -o "<title>.*</title>"
echo "=== API 3020 HEALTH ==="
curl -fsS http://127.0.0.1:3020/health
echo ""
echo "=== MCP TOOLS/LIST COUNT ==="
curl -fsS -X POST http://127.0.0.1:3020/mcp -H "Content-Type: application/json" -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | python3 -c "import sys,json; d=json.load(sys.stdin); print('tools_count:', len(d['result']['tools']))"

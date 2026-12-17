# Four Brothers Unified MCP Server & Public API (`mcp-server/`)

Supersedes legacy `pitch-brother` and unifies **Pitch**, **Pilot**, **Profit** (`emalie-mcp` v2 intelligence), and **Proto** behind a single MCP & REST gateway.

## Relationship to `emalie-mcp` (`emaillists.my`)
- **`four-brothers-mcp`** (this server) powers general-purpose solo game design and Unity 6 development (`gamedesignguru/game-design-skills`, `skills.gamedesignguru.com`).
- **`emalie-mcp`** (`emaillists.my/site/apis/emalie-mcp/`) remains **independent and untouched** as the dedicated product for **`emaillists.my`** (credit tiers, Google Sheets list sync, and email-list-specific workflows).
- **Shared Core**: Both products connect to the same **Strapi 5 + PostgreSQL** W.A.R. DNA & Steam intelligence backend (`https://strapi.gamedesignguru.com`) and the 3 canonical GDG Framework playbooks (`frameworks/`), so any game scored or upserted benefits both without duplicated databases.

## Exposed Tools (17)
- **Router**: `studio_route_task`, `studio_list_skills`, `studio_get_skill`
- **Pitch**: `pitch_evaluate_concept`, `pitch_scope_traps`
- **Pilot**: `pilot_scope_check`, `pilot_backward_plan`, `pilot_fellowship_triage`
- **Profit**: `profit_find_comps`, `profit_steam_positioning`, `profit_steam_search`, `profit_steam_sentiment`, `profit_genre_benchmarks`, `profit_funnel_emails`, `profit_lead_magnets`
- **Proto**: `proto_unity_preflight`, `proto_feel_playability_rubric`

## Quick Start (Local Stdio)
```bash
pip install -r mcp-server/requirements.txt
python mcp-server/stdio_server.py --test
```

## Client Config Snippets

### Antigravity (`mcp_config.json`)
```json
{
  "mcpServers": {
    "four-brothers": {
      "command": "python",
      "args": ["C:/_projects/game-design-skills/mcp-server/stdio_server.py"],
      "enabled": true
    }
  }
}
```

### Remote Streamable HTTP (`/mcp`) & REST (`/api/v1`)
- Free Public Tier: No API key required (IP sliding-window rate limits).
- Pro Tier: Pass `X-API-Key: <key>` for high-quota W.A.R. DNA & Steam catalog access.
- Health check: `GET /health`
- Remote MCP endpoint: `POST https://api.skills.gamedesignguru.com/mcp`

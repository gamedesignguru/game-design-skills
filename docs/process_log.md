# Game Design Skills (`Four Brothers Framework`) — Process Analysis Log

Living log recording the end-to-end design, scaffolding, API/MCP engineering, landing page staging, and deployment of `gamedesignguru/game-design-skills`, used to continuously refine `C:\_projects\gdg-skills\product-development\SKILL.md` and extract reusable sub-skills.

---

## Baseline Origin
- **Governing Skill**: `C:\_projects\gdg-skills\product-development\SKILL.md`
- **Sibling Reference**: `C:\_projects\My Game Projects\My Game Projects\01_Project_List\Active\Hold Em Towers\01_Global_Settings\Skills\game-development\`
- **Target Product**: Public GitHub skill repository (`gamedesignguru/game-design-skills`), Unified Public REST API + Remote MCP Gateway (`four-brothers-mcp`), GitHub Pages + OCI Blue-Green landing page (`skills.gamedesignguru.com` / `staging-skills.gamedesignguru.com`).

---

## Session 1 — Architecture Discovery, `/grill-me` Lock & Repo Initialization (2026-12-17)

### 1. Inputs & Prior Art Audited
- **NotebookLM Reports**:
  - `Four Brothers Framework_ Technical Architecture & Refactored Skill Catalog.md` (32 curated skills across Pitch [7], Pilot [7], Profit [6], Proto [12], canonical `.skills/` + thin `.agents/skills/` & `.claude/skills/` adapters, lazy-loaded `engines/`).
  - `Four Brothers Framework_ Landing Page Copy & Visual Framing Specification.md` (8-section dark workbench + character-coded showcase).
- **Existing Code & Infra**:
  - `code.gamedesignguru.com` Tailwind v4 design tokens (`#09090B` background, `#131315` card, `#27272A` border, `Geist` + `JetBrains Mono`, `0.25rem` radius).
  - `emaillists.my` OCI Micro blue-green deployment pipeline (`deploy-prod.yml`, alternating `blue`/`green` PM2 ports, health check, atomic Nginx upstream swap) + WSL staging pattern.
  - `emaillists.my/site/apis/emalie-mcp/` (9 tools + 3 framework playbooks connected to Strapi 5 W.A.R. DNA engine & Steam APIs).
  - `C:\gdg_designdojo\Profit_Idle_Slight_Smile.png` canonical character art for Profit.
  - Hold Em Towers `game-development/SKILL.md` + `process_log.md` (Paid Prototype Pipeline, Grant/Fellowship Fast-Track, `unity-pipeline`, `ui-vision-review`, `unity-tilemap-*`, Windows `MAX_PATH` safeguard).

### 2. Key Architectural Decisions (`/grill-me`)
- **Hosting Path**: WSL staging (`staging-skills.gamedesignguru.com`) $\to$ GitHub Pages (`gamedesignguru.github.io/game-design-skills`) first $\to$ OCI Micro blue-green (`skills.gamedesignguru.com`) alongside `emaillists.my`.
- **Shared Core / Separate Products (`four-brothers-mcp` vs `emalie-mcp`)**: Supersede outdated `pitch-brother` while keeping `emalie-mcp` completely intact and independent for `emaillists.my`; both share the same Strapi 5 W.A.R. DNA backend (`strapi.gamedesignguru.com`) and 3 canonical GDG Framework playbooks.
- **Visual Direction**: Hybrid `code.gamedesignguru.com` / `gamedesignguru.com` dark workbench + Four Brothers accents (Amber/Cyan/Emerald/Violet) + matching distinct-archetype cel-shaded portraits.
- **Monorepo Layout**: Canonical repo at `C:\_projects\game-design-skills` synced to WSL `~/web_projects/skills.gamedesignguru.com/`.

---

## Session 2 — Full Implementation, Staging & Meta-Skill Evolution (2026-12-17)

### 1. Deliverables Built
- **Phase 1 Docs & Art**: `docs/product/01_PRD_FourBrothersSkills.md`, `docs/design/01_Brand_Bible.md`, `02_Stitch_Initial_Build_Prompt.md`, `03_Lovable_Refinement_Prompt.md`, plus cel-shaded portraits `pitch.png`, `pilot.png`, `proto.png` matching `profit.png`.
- **Canonical Skill Repo**: `AGENTS.md`, `CLAUDE.md`, `project.yaml`, `LICENSE` (Apache-2.0), `NOTICE`, `CREDITS.md`, `.skills/studio-router/SKILL.md`, 4 Brother personas, 32 curated skills, 6 lazy `engines/`, 5 `templates/`, 5 `hooks/`, `evals/router_evals.json`, and 4 automation scripts (`sync_adapters.py`, `validate-skills.py`, `build_catalog_manifest.py`, `run_trigger_evals.py`).
- **Unified Public API & MCP**: `mcp-server/` (`17` tools, `3` framework resources, `stdio_server.py`, FastAPI `http_server.py` with `/health`, `/api/v1/*`, `/mcp`, Free IP rate limits + Pro `X-API-Key`).
- **Landing Page & CI/CD**: `site/` (React + Vite + Tailwind v4 driven by `catalog.json`), `.github/workflows/{ci.yml,deploy-pages.yml,deploy-prod-oci.yml}`.

### 2. Friction & Extracted Process Improvements
1. **Track C Addition to `product-development/SKILL.md`**: Open-source DevTool / skill repos + public MCP gateways need a dedicated Phase 0 router track rather than forcing Google Sheets PoC.
2. **Zero-Drift Single-Manifest Pattern**: Generating `site/src/data/catalog.json` directly from `.skills/` frontmatter keeps UI, README, and `studio_list_skills` API synchronized automatically.
3. **Windows `npm install` Socket Stall Workaround**: Windows sandboxed `npm` stalled with `MaxListenersExceededWarning`; building `site/` inside WSL (Node 22 via `nvm` or `bun`) is fast and mirrors the Linux CI/OCI build target cleanly.
4. **NotebookLM & GitHub Sandbox Friction**: `nlm` hits `WinError 5` inside restricted shells, so wiring `notebooklm-mcp` in `mcp_config.json` lets the host run it directly; `gh` CLI TLS proxy errors are cleanly handled by local git commits + `github` MCP or host push.
5. **Extracted Sub-Skills**: `stitch-to-lovable-landing-page.md`, `oci-blue-green-wsl-staging.md`, `public-mcp-api-gateway.md` added under `C:\_projects\gdg-skills\product-development\subskills\`.

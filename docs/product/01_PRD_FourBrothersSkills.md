# 01_PRD_FourBrothersSkills — Product Requirements Document

**Product Name:** Four Brothers Framework (`gamedesignguru/game-design-skills`)  
**Owner:** Game Design Guru  
**Version:** 1.0  
**Status:** Active Build  
**Target Surfaces:**
1. Public GitHub Repository (`github.com/gamedesignguru/game-design-skills`)
2. GitHub Pages Landing Site (`gamedesignguru.github.io/game-design-skills`)
3. WSL Staging & OCI Micro Blue-Green Production (`staging-skills.gamedesignguru.com` $\to$ `skills.gamedesignguru.com`)
4. Unified Public REST API & Remote MCP Gateway (`api.skills.gamedesignguru.com` / `/api` & `/mcp`)

---

## 1. Executive Summary

Solo indie game developers adopting AI coding agents face two broken extremes: flat multi-engine skill directories (80+ shallow skills across 12 engines with no production spine) or heavy corporate studio simulators (49 agent personas and 70–120+ commands modeled on mid-sized studios).

**Four Brothers Framework (`gamedesignguru/game-design-skills`)** resolves that tension by uniting:
- **One Master Router (`studio-router`)** that detects project stage and routes automatically or by explicit brother call (`@pitch`, `@pilot`, `@profit`, `@proto`),
- **Four Cohesive Studio Brothers** (**Pitch**, **Pilot**, **Profit**, **Proto**) owning **32 clean-room, non-overlapping skills**,
- **Unity 6 First-Class Architecture** with **lazy-loaded non-Unity `engines/`** (zero context bloat),
- **Canonical `.skills/` + Thin Generated Adapters** for **Antigravity**, **Claude Code**, **Codex**, and **Cursor/Gemini CLI**, and
- **A Public Customer-Usable API + Remote MCP Gateway (`four-brothers-mcp`)** uniting live Steam market/W.A.R. DNA intelligence (`emalie-mcp` + Strapi 5) with deterministic scoping math, Paid Prototype Pipeline playbooks, and Unity preflight diagnostics.

---

## 2. The 6 Ps Framework (Intake & Market Fit)

### 2.1 Person (Target Persona)
- **Primary**: Solo and micro-team indie game developers (including the author building *Hold Em Towers*) working in **Unity 6** with AI coding agents (**Antigravity**, **Claude Code**, **Codex**, **Cursor**).
- **Psychographics**: Pragmatic builders who want commercial discipline (Steam positioning, scoping guardrails, playable prototypes) without corporate bureaucracy or token-bloated multi-agent theater.

### 2.2 Purpose (Core Outcome)
- Take a Unity game from raw brain dump to shipped **Paid Prototype Pipeline** milestones (Free itch.io Paper Prototype $\to$ ~\$3 Paid Vertical Slice $\to$ Steam Playtest Demo / Next Fest $\to$ ~\$14.99 Steam Gold Launch) with zero wasted code and verifiable commercial alignment.

### 2.3 People (Community & Ecosystem)
- Open-source game-dev AI agent community (`awesome-gamedev-agent-skills`, `gstack-game`, `unity-game-skills`, `indie-game-marketing-skills`).
- Unity Fellowship / indie grant applicants, game-jam developers, and *Game Design Guru* / `emaillists.my` customers.

### 2.4 Process (Exact User Journey)
1. **Install / Connect**:
   - *Repo workflow*: Clone `gamedesignguru/game-design-skills` into a parent workspace (or install skills via `scripts/sync_adapters.py`), run `studio-router` on `project.yaml`.
   - *Public API / Remote MCP workflow*: Connect Antigravity, Claude Code, or Codex to `https://api.skills.gamedesignguru.com/mcp` (or local `stdio_server.py`) with zero-setup Free Tier or `X-API-Key` Pro Tier.
2. **Pitch**: Turn raw brain dump into 6 Ps + W.A.R. + S.T.O.R.Y. + SCOPE brief and validate the loop on paper/wireframe before opening Unity.
3. **Profit + Pilot**: Verify Steam tag neighborhood, W.A.R. DNA comps, and Paid Prototype price ladder; slice specs backward (Gold $\to$ Beta $\to$ Alpha $\to$ Prototype) into vertical tracer-bullet tickets with deterministic `scope-check` math.
4. **Proto**: Build pure C# Core + ScriptableObject Unity 6 architecture, drive live Editor via `unity` CLI / MCP (`com.unity.pipeline`), audit game feel (7-dim /14) & playability (6-dim /12) + UI screenshots, and ship to itch.io / SteamPipe.

### 2.5 Progress (Product & Monetization Milestones)
- **Milestone 1 (Staging & Public Repo)**: Canonical `.skills/` (32 skills + `studio-router` + 4 brothers + 6 lazy engine packs), `mcp-server/` passing tests, Stitch/Lovable landing page live on WSL `staging-skills.gamedesignguru.com`.
- **Milestone 2 (Public Open-Source Launch)**: `gamedesignguru/game-design-skills` live on GitHub + GitHub Pages (`gamedesignguru.github.io/game-design-skills`), dogfooded live inside *Hold Em Towers*.
- **Milestone 3 (OCI Blue-Green Production + Public API)**: `skills.gamedesignguru.com` + `api.skills.gamedesignguru.com` deployed via zero-downtime blue-green slots alongside `emaillists.my`, offering:
  - **Free Public Tier**: Full 32 open-source skills + IP rate-limited `/api` and `/mcp` access (local evaluators & capped market-intel lookups).
  - **Pro Tier (`X-API-Key`)**: High-quota remote MCP + live Strapi 5 21,000+ Steam catalog W.A.R. DNA matching, sentiment mining, and `emaillists.my` funnel sync.

### 2.6 Problems (Start / Show / Share Stoppers)
| Stopper Type | Failure Mode | Solution Built Into Product |
| :--- | :--- | :--- |
| **Start Stopper** | Users don't know which of 32 skills to call or how to wire across IDEs. | Automatic `studio-router` + 4 intuitive Brother personas + one-command `sync_adapters.py` + tabbed Quick Start terminal. |
| **Show Stopper** | Context bloat, broken `.skills/` links, PolyForm license contamination, or leaking internal Strapi tokens in public MCP. | Lazy-loaded `engines/`, `--strict` validator + trigger evals in CI, clean-room authoring, and server-side FastAPI/MCP proxy with rate limits & env-only secrets. |
| **Share Stopper** | Dry Markdown list with no narrative hook or visual identity. | Dark workbench UI (`code.gamedesignguru.com` DNA) + custom cel-shaded portraits for Pitch, Pilot, Profit, Proto + interactive 32-skill catalog + *Hold Em Towers* live showcase. |

---

## 3. Functional Requirements & Acceptance Criteria

1. **Canonical Skill Tree**:
   - `.skills/studio-router/SKILL.md` + 4 Brother personas (`.skills/{pitch,pilot,profit,proto}/SKILL.md`) + 32 child skills (7 Pitch, 7 Pilot, 6 Profit, 12 Proto).
   - 6 unindexed engine packs under `engines/` (`godot`, `unreal`, `bevy`, `phaser`, `threejs`, `roblox`).
   - `python scripts/validate-skills.py --strict`, `python scripts/sync_adapters.py --check`, and `python scripts/run_trigger_evals.py --check` all pass with exit code `0`.
2. **Single-Manifest Landing Page Synchronization**:
   - `scripts/build_catalog_manifest.py` emits `site/src/data/catalog.json` directly from `.skills/` and `engines/`.
   - Landing page renders all 8 specification sections cleanly for both GitHub Pages (`/game-design-skills/`) and OCI root (`/`).
3. **Unified Four Brothers MCP + REST Gateway**:
   - Absorbs `emalie-mcp` tools & 3 framework resources cleanly and supersedes `pitch-brother`.
   - Exposes stdio JSON-RPC 2.0 (`stdio_server.py`) and FastAPI HTTP (`http_server.py`: `/health`, `/api/v1/*`, `/mcp`) with Free IP rate-limiting and Pro `X-API-Key` support.
4. **Blue-Green & WSL Staging**:
   - WSL staging running at `127.0.0.1:3018` (web) and `127.0.0.1:3020` (API/MCP) with `staging-skills.gamedesignguru.com` Nginx config ready.
   - GitHub Actions `deploy-pages.yml` and `deploy-prod-oci.yml` modeled on `emaillists.my`.

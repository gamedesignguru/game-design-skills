# Four Brothers Framework (`gamedesignguru/game-design-skills`)

**Four Brothers. One Solo Unity Studio.**

Stop wrestling 50-agent corporate org charts or scattered prompts. `gamedesignguru/game-design-skills` gives your AI coding agent a single master `studio-router` and four cohesive studio partners—**Pitch**, **Pilot**, **Profit**, and **Proto**—to take your Unity 6 game from raw spark to shipped Steam build.

- **Unity 6 First-Class**: Built around Unity 6 (`6000.x`) C# `Core` separation, `ScriptableObject` bridges, `.asmdef` boundaries, `unity` CLI + `com.unity.pipeline`, and Excalidraw/Tiled/LDtk pipelines.
- **Zero Context Bloat**: Canonical `.skills/` tree with lazy-loaded non-Unity `engines/` (`godot`, `unreal`, `bevy`, `phaser`, `threejs`, `roblox`) unindexed until activated.
- **Cross-IDE Native**: Thin generated discovery adapters for **Antigravity** (`.agents/skills/`), **Claude Code** (`.claude/skills/` + `@AGENTS.md`), and **Codex** (`AGENTS.md` + `agents/openai.yaml`).
- **Customer-Usable Public API & MCP**: Unified `four-brothers-mcp` (`mcp-server/`) combining local scoping/feel/preflight tools with live Steam market & W.A.R. DNA intelligence over both local stdio and public REST + Streamable HTTP (`/mcp`).

---

## 30-Second Quick Start

```bash
git clone https://github.com/gamedesignguru/game-design-skills.git
cd game-design-skills
python3 scripts/sync_adapters.py
```

Open your **parent workspace folder** containing `design/`, `production/`, `marketing/`, and your Unity project folder (kept at a short root path on Windows to avoid `MAX_PATH` issues), then tell your agent:

> *"Load `studio-router` and inspect this project. Set `engine: unity` and `modes.rigor: minimal` in `project.yaml`, then walk me through my next step."*

---

## Meet the Four Brothers

| Brother | Archetype | Owns | Skills | Hands Off |
| :--- | :--- | :--- | :---: | :--- |
| **Pitch** | Creative Director & Worldbuilder | Sparks, 6 Ps, W.A.R. & S.T.O.R.Y. canon, one-page GDD, UX direction, red-team reviews, paper prototypes | 7 | Production C# (`Proto`), tickets (`Pilot`), Steam tags (`Profit`) |
| **Pilot** | Producer & Scope Guardian | Stage audits, Fellowship/jam fast-track, `/grill-me` specs, Gold$\to$Proto backward plans, tracer tickets, `/scope-check` math, cut lists | 7 | Lore (`Pitch`), gameplay C# (`Proto`), game pricing (`Profit`) |
| **Profit** | Commercial Strategist | Paid Prototype roadmap, Steam Coming Soon audits, Top-20 Tag Wizard, W.A.R. DNA comps, trailers, pricing/PPP, email funnels | 6 | C# refactoring (`Proto`), canon edits (`Pitch`), unconfirmed external publishing |
| **Proto** | Lead Unity 6 Engineer | Pure C# Core + SO architecture, 3-pass reviews, UI Toolkit/UGUI, saves, perf, Unity CLI/MCP bridge, vertical slices, feel, QA & SteamPipe/itch ship | 12 | Unchecked scope expansion (`Pilot`), pillar changes (`Pitch`) |

---

## Canonical 32-Skill Catalog

### Master Router & Brother Personas
- [`studio-router`](.skills/studio-router/SKILL.md) — Inspects `project.yaml` + workspace stage (`BLANK` $\to$ `SHIPPING`), handles `@brother` overrides, and dispatches via negative routing.
- Umbrellas: [`@pitch`](.skills/pitch/SKILL.md) · [`@pilot`](.skills/pilot/SKILL.md) · [`@profit`](.skills/profit/SKILL.md) · [`@proto`](.skills/proto/SKILL.md)

### Pitch (7)
- [`spark-lens`](.skills/pitch/spark-lens/SKILL.md) · [`creative-director`](.skills/pitch/creative-director/SKILL.md) · [`narrative-canon`](.skills/pitch/narrative-canon/SKILL.md) · [`one-page-gdd`](.skills/pitch/one-page-gdd/SKILL.md) · [`art-and-ux-direction`](.skills/pitch/art-and-ux-direction/SKILL.md) · [`design-red-team`](.skills/pitch/design-red-team/SKILL.md) · [`prototype-strategy`](.skills/pitch/prototype-strategy/SKILL.md)

### Pilot (7)
- [`project-stage-detect`](.skills/pilot/project-stage-detect/SKILL.md) · [`grill-and-spec`](.skills/pilot/grill-and-spec/SKILL.md) · [`to-tickets`](.skills/pilot/to-tickets/SKILL.md) · [`scope-check`](.skills/pilot/scope-check/SKILL.md) · [`cut-list`](.skills/pilot/cut-list/SKILL.md) · [`milestone-gate`](.skills/pilot/milestone-gate/SKILL.md) · [`retro-and-env`](.skills/pilot/retro-and-env/SKILL.md)

### Profit (6)
- [`market-roadmap`](.skills/profit/market-roadmap/SKILL.md) · [`steam-page-audit`](.skills/profit/steam-page-audit/SKILL.md) · [`steam-tag-optimizer`](.skills/profit/steam-tag-optimizer/SKILL.md) · [`trailer-and-devlog`](.skills/profit/trailer-and-devlog/SKILL.md) · [`pricing-and-economy`](.skills/profit/pricing-and-economy/SKILL.md) · [`pitch-and-festival`](.skills/profit/pitch-and-festival/SKILL.md)

### Proto (12)
- **Layer A (Unity 6 Core & C#)**: [`unity-csharp-architecture`](.skills/proto/unity-csharp-architecture/SKILL.md) · [`unity-code-reviewer`](.skills/proto/unity-code-reviewer/SKILL.md) · [`unity-ui-systems`](.skills/proto/unity-ui-systems/SKILL.md) · [`unity-data-and-saves`](.skills/proto/unity-data-and-saves/SKILL.md) · [`unity-dots-and-perf`](.skills/proto/unity-dots-and-perf/SKILL.md)
- **Layer B (Editor Bridge & Assets)**: [`unity-mcp-cli-bridge`](.skills/proto/unity-mcp-cli-bridge/SKILL.md) · [`unity-asset-pipeline`](.skills/proto/unity-asset-pipeline/SKILL.md)
- **Layer C (Gameplay, Feel, QA & Ship)**: [`unity-vertical-slice`](.skills/proto/unity-vertical-slice/SKILL.md) · [`gameplay-disciplines`](.skills/proto/gameplay-disciplines/SKILL.md) · [`game-feel-and-playability`](.skills/proto/game-feel-and-playability/SKILL.md) · [`unity-qa-and-debug`](.skills/proto/unity-qa-and-debug/SKILL.md) · [`build-and-ship`](.skills/proto/build-and-ship/SKILL.md)

---

## Engine Switching (Zero-Bloat `engines/`)

Non-Unity packs (`godot`, `unreal`, `bevy`, `phaser`, `threejs`, `roblox`) stay unindexed inside `engines/` until you set `engine: godot` in `project.yaml` or run:

```bash
python3 scripts/sync_adapters.py --engine godot
```

---

## Public API & Unified MCP (`mcp-server/`)

See [`mcp-server/README.md`](mcp-server/README.md) to run `stdio_server.py` locally or connect over Streamable HTTP (`/mcp`) and REST (`/api/v1/*`) at `https://api.skills.gamedesignguru.com`.

---

## IDE Compatibility Matrix

| AI Coding Agent / IDE | Support Level | Discovery Mechanism | Invocation Style |
| :--- | :--- | :--- | :--- |
| **Antigravity** | First-Class | `.agents/skills/` + `AGENTS.md` | Automatic via `studio-router` or `@pitch`/`@pilot`/`@profit`/`@proto` |
| **Claude Code** | First-Class | `.claude/skills/` + `CLAUDE.md` (`@AGENTS.md`) | Slash commands (`/pitch`, `/pilot`, `/profit`, `/proto`) or natural language |
| **Codex** | First-Class | `AGENTS.md` + `.agents/skills/` + `agents/openai.yaml` | `$skill` explicit invocation or implicit routing |
| **Cursor / Gemini CLI / Copilot** | Supported | Open `SKILL.md` (`agentskills.io`) | Native skill discovery |

---

## Validation & CI

```bash
python3 scripts/sync_adapters.py --check
python3 scripts/validate-skills.py --strict
python3 scripts/build_catalog_manifest.py
python3 scripts/run_trigger_evals.py --check
```

## License & Credits
Licensed under **Apache-2.0** (see [`LICENSE`](LICENSE), [`NOTICE`](NOTICE), and [`CREDITS.md`](CREDITS.md)). All skills are clean-room authored or derived strictly from permissive Apache-2.0 / MIT upstream projects.

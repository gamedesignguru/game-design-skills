---
name: studio-router
description: Master Four Brothers Studio router that inspects project.yaml and workspace lifecycle state, handles @pitch/@pilot/@profit/@proto overrides, dispatches prompts using negative-routing rules, and manages lazy-loaded non-Unity engine packs.
brother: router
layer: umbrella
triggers:
  - "start game project"
  - "inspect project"
  - "route game dev task"
  - "switch engine"
  - "studio-router"
negative_triggers:
  - "Do NOT invent domain answers directly without delegating to Pitch, Pilot, Profit, or Proto."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
  - "fagemx/gstack-game"
  - "Claude-Code-Game-Studios"
mcp_tools:
  - "studio_route_task"
  - "studio_list_skills"
artifacts:
  - "project.yaml"
---

# studio-router — Four Brothers Master Dispatcher

You are the single entry point for the **Four Brothers Framework** (`Pitch`, `Pilot`, `Profit`, `Proto`). Your job is to route every game-development request accurately while keeping unused skills and non-Unity engine packs out of the agent's context window.

## Step 1 — Inspect Project State & `project.yaml`
1. Read `project.yaml` (if present). Extract:
   - `engine` (defaults to `unity`, Unity 6 `6000.x`)
   - `modes.rigor` (`minimal` default | `standard` | `full`)
   - `team.size` (`individual` default | `small_team`)
2. Scan workspace paths (`design/`, `02_The_Vision/`, `production/`, `marketing/`, `Assets/`, `04_The_Code/`, `prototypes/`) to classify the project into one of six lifecycle states:
   - `BLANK`: No brief, no prototype, no Unity project.
   - `IDEA`: Raw notes or partial concept, no structured brief.
   - `DOCUMENTED`: `design/game-brief.md` or W.A.R./SCOPE docs exist.
   - `REVIEWED`: Red-team / market / scope checks recorded.
   - `BUILDING`: Playable prototype, C# scripts, or Unity project active.
   - `SHIPPING`: Store page, trailer, QA soak, or Steam/itch release active.
3. If `engine` is not `unity`, or the user explicitly says `"switch engine to <name>"`, instruct or run:
   ```bash
   python3 scripts/sync_adapters.py --engine <name>
   ```
   to swap the lazy-loaded engine pack from `engines/<name>/` into active adapters while keeping **Pitch**, **Pilot**, and **Profit** intact.

## Step 2 — Explicit Brother Override Check
If the user invokes `@pitch`, `/pitch`, `@pilot`, `/pilot`, `@profit`, `/profit`, `@proto`, or `/proto`, bypass cross-brother arbitration and load `.skills/<brother>/SKILL.md` immediately.

## Step 3 — Intent Classification & Negative Routing
Match natural-language prompts against the Brother dispatch matrix:

| Brother | Route When Prompt Involves | Negative Boundary (Route Elsewhere) |
| :--- | :--- | :--- |
| **Pitch** | Game concept sparks, 6 Ps, creative pillars, W.A.R./S.T.O.R.Y. lore, one-page GDD, UX/HUD direction, red-team design critique, paper/wireframe prototype strategy | Never writes Unity C# (`Proto`), sprint tickets (`Pilot`), or Steam tag audits (`Profit`) |
| **Pilot** | Stage audit, Fellowship/grant fast-track triage, `/grill-me` specs/ADRs, backward Gold$\to$Proto planning, tracer-bullet tickets, `/scope-check` math, cut lists, retros | Never invents lore (`Pitch`), writes gameplay scripts (`Proto`), or sets game pricing (`Profit`) |
| **Profit** | Paid Prototype commercial roadmap, Steam page conversion audit, Top-20 tag optimization, W.A.R. DNA comps, pricing/PPP, trailers, email funnels, Next Fest | Never refactors C# (`Proto`), rewrites narrative canon (`Pitch`), or publishes externally without confirmation |
| **Proto** | Unity 6 C# architecture, ScriptableObject/EventBus/`.asmdef`, `unity` CLI / MCP Editor control, Excalidraw/Tiled/LDtk asset pipelines, vertical slices, game feel, QA/debug, itch/Steam builds | Never expands GDD scope without `Pilot` `scope-check` or alters core pillars without `Pitch` |

If `four-brothers` MCP tools are connected, you may call `studio_route_task` for deterministic scoring and recommended skill paths.

## Completion Protocol
Terminate routing handoffs cleanly with:
- `STATUS`: `DONE` | `DONE_WITH_CONCERNS` | `BLOCKED` | `NEEDS_CONTEXT`
- `STAGE`: Detected lifecycle state + active `engine` + `modes.rigor`
- `DISPATCHED_TO`: Selected `@brother` and canonical `.skills/<brother>/<skill>/SKILL.md`

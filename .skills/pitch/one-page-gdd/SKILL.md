---
name: one-page-gdd
description: Authors design/game-brief.md (minimal rigor) or modular SCOPE + W.A.R. system GDDs (standard/full rigor) with explicit Locked, Provisional, and Pending status tags.
brother: pitch
layer: workflow
triggers:
  - "write game brief"
  - "one page gdd"
  - "scope schema"
  - "system design doc"
negative_triggers:
  - "Do NOT create multi-page GDD bloat when modes.rigor is minimal."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
  - "Claude-Code-Game-Studios"
mcp_tools:
  - "pitch_evaluate_concept"
artifacts:
  - "design/game-brief.md"
  - "design/gdd/"
---

# one-page-gdd — Living Brief & SCOPE Schema Authoring

## When to Use & Negative Boundaries
Use to synthesize brainstorms and incremental gameplay brain dumps into a structured, buildable specification. Keep `design/game-brief.md` to one crisp page in `minimal` rigor mode.

## Execution Playbook
1. **Check Rigor Mode**:
   - `minimal`: Write `design/game-brief.md` using `templates/game-brief.md`.
   - `standard` / `full`: Write `design/game-brief.md` as index + modular docs under `design/gdd/`.
2. **Incremental Brain-Dump Tagging**: Support partial/multi-part dumps by tagging each section as `[Locked]`, `[Provisional]`, or `[Pending]` so outer lifecycle (`Startup / Showtime / Shutdown`) locks early without waiting for every inner stat table.
3. **SCOPE Schema Extraction**: Categorize concrete mechanics into:
   - **Screens**, **Controls**, **Objects**, **Persistent Objects**, **Events** (`Process` + `Schedule`).
4. **Cross-Validate with MCP**: Run `pitch_evaluate_concept` when available to compute the 5D SCOPE vector and complexity points ($U_{SP}$).

## Completion Protocol
Report `STATUS`, path to `design/game-brief.md` (or `design/gdd/`), and list of `[Pending]` items if any remain.

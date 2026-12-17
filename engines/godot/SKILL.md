---
name: godot-engine-pack
description: Lazy-loaded Godot 4.x engineering pack activated only when project.yaml sets engine: godot or the user explicitly switches engines. Replaces Unity C# runtime skills while keeping Pitch, Pilot, and Profit intact.
brother: engine
layer: engine
triggers:
  - "godot"
  - "gdscript"
  - "switch engine to godot"
negative_triggers:
  - "Do NOT load when project.yaml engine is unity."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
  - "Codex-Game-Studios"
mcp_tools: []
artifacts:
  - "scenes/"
  - "scripts/"
---

# Godot 4 Engine Pack (Lazy-Loaded)

## When to Use & Negative Boundaries
Activated via `python3 scripts/sync_adapters.py --engine godot`. Governs GDScript / C# scene trees, Signals, `@export` Resources, `TileMapLayer`, and headless `godot --headless` export/testing.

## Execution Playbook
1. **Scene & Signal Hygiene**: Favor shallow scene composition, typed GDScript (`class_name`, static types), and custom `Resource` `.tres` data files mirroring Unity `ScriptableObject` separation.
2. **Core Decoupling**: Keep deterministic turn/combat/card evaluators in pure standalone scripts tested via GUT/GdUnit4 without scene-tree coupling.
3. **Export & Ship**: Verify `export_presets.cfg` for itch.io HTML5 (`SharedArrayBuffer` / single-thread fallback) and Steam depots.

## Completion Protocol
Emit `STATUS`, modified `.tscn`/`.gd` paths, and headless test output.

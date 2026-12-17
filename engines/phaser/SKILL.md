---
name: phaser-engine-pack
description: Lazy-loaded Phaser 3 (TypeScript/HTML5) pack activated only when project.yaml sets engine: phaser. Ideal for instant web prototypes and itch.io WebGL/Canvas games.
brother: engine
layer: engine
triggers:
  - "phaser"
  - "html5 game"
  - "switch engine to phaser"
negative_triggers:
  - "Do NOT load when project.yaml engine is unity."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
mcp_tools: []
artifacts:
  - "src/scenes/"
---

# Phaser 3 TypeScript Pack (Lazy-Loaded)

## When to Use & Negative Boundaries
Activated via `python3 scripts/sync_adapters.py --engine phaser`.

## Execution Playbook
1. **Pure TS Simulation + Phaser Scenes**: Keep rules and state machines in framework-free `src/core/` tested with Vitest; keep `Phaser.Scene` thin.
2. **Fixed Timestep & Asset Preload**: Preload TexturePacker atlases in `BootScene` and clamp `delta` steps across tab-switch pauses.
3. **Distribution**: Bundle cleanly via Vite (`base: "./"`) for zero-friction itch.io ZIP uploads.

## Completion Protocol
Emit `STATUS`, modified scenes/core files, and Vitest/Vite build output.

---
name: bevy-engine-pack
description: Lazy-loaded Bevy (Rust ECS) engineering pack activated only when project.yaml sets engine: bevy. Covers Plugins, States, Resources, Events, and wasm32/native release builds.
brother: engine
layer: engine
triggers:
  - "bevy"
  - "rust ecs"
  - "switch engine to bevy"
negative_triggers:
  - "Do NOT load when project.yaml engine is unity."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
mcp_tools: []
artifacts:
  - "src/"
  - "Cargo.toml"
---

# Bevy Rust ECS Pack (Lazy-Loaded)

## When to Use & Negative Boundaries
Activated via `python3 scripts/sync_adapters.py --engine bevy`.

## Execution Playbook
1. **Plugin & State Architecture**: Structure gameplay domains as `Plugin` modules gated by `States` (`Startup`, `Playing`, `Paused`, `GameOver`).
2. **Deterministic Testing**: Test pure simulation systems using headless `App::new()` + `MinimalPlugins` before rendering integration.
3. **Build & Ship**: Verify `cargo test`, `cargo clippy -- -D warnings`, and `wasm-bindgen` / `trunk` itch.io builds.

## Completion Protocol
Emit `STATUS`, modified Rust modules, and `cargo test` results.

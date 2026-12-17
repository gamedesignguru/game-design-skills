---
name: roblox-engine-pack
description: Lazy-loaded Roblox Studio (Luau / Rojo) engineering pack activated only when project.yaml sets engine: roblox.
brother: engine
layer: engine
triggers:
  - "roblox"
  - "luau"
  - "rojo"
  - "switch engine to roblox"
negative_triggers:
  - "Do NOT load when project.yaml engine is unity."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
mcp_tools: []
artifacts:
  - "src/server/"
  - "src/client/"
  - "default.project.json"
---

# Roblox Luau / Rojo Pack (Lazy-Loaded)

## When to Use & Negative Boundaries
Activated via `python3 scripts/sync_adapters.py --engine roblox`.

## Execution Playbook
1. **Server Authority**: Validate all currency, inventory, combat hits, and DataStore writes strictly in `ServerScriptService`; treat `RemoteEvent` client payloads as untrusted.
2. **Rojo + Strict Luau**: Sync code via `default.project.json`, enable `--!strict`, and modularize shared types in `ReplicatedStorage`.
3. **DataStore Safety**: Implement session locking and retry/backoff around `UpdateAsync`.

## Completion Protocol
Emit `STATUS`, modified Luau modules, and server-authority check summary.

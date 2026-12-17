---
name: build-and-ship
description: Automates WebGL/Windows Unity 6 build verification, itch.io butler pushes, SteamPipe (app_build, steamcmd, SetLive) checklists, git changelogs, and player-facing patch notes.
brother: proto
layer: layer-c
triggers:
  - "ship build"
  - "itch publish"
  - "steam build"
  - "webgl build"
  - "release checklist"
negative_triggers:
  - "Do NOT push live to Steam SetLive or public itch.io channels without explicit developer confirmation."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
  - "fagemx/gstack-game"
  - "Claude-Code-Game-Studios"
mcp_tools: []
artifacts:
  - "production/release-checklist.md"
  - "CHANGELOG.md"
---

# build-and-ship — Unity 6 Release & Storefront Packaging

## When to Use & Negative Boundaries
Use when packaging a Free itch.io Paper Prototype, Paid Vertical Slice, Fellowship Demo, Steam Playtest, or Gold release. Require explicit confirmation before live channel promotion (`SetLive` / public itch push).

## Execution Playbook
1. **Pre-Build Gate**:
   - Confirm `0` compiler errors, passing EditMode/PlayMode suites, clean `Scenes In Build` order, and WebGL/IL2CPP AOT stripping safety.
2. **Target Packaging**:
   - **WebGL / itch.io**: Verify Compression Format (`Gzip`/`Brotli` or `Disabled` for itch.io fallback compatibility), Decompression Fallback enabled, and `butler push <dir> <user>/<game>:<channel>`.
   - **Windows / SteamPipe**: Verify `app_build_<appid>.vdf` + `depot_build_<depotid>.vdf`, upload to `beta`/`staging` branch first, smoke-test downloaded build, and require confirmation before `SetLive`.
3. **Changelog & Patch Notes**: Summarize player-facing changes cleanly from `git log` without leaking internal refactors.

## Completion Protocol
Emit `STATUS`, built artifact path + checksum/smoke status, and confirmation prompt if live upload is pending.

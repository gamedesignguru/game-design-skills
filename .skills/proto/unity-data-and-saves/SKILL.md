---
name: unity-data-and-saves
description: Implements DTO-based JSON/binary save serialization, autosave slots, atomic file writes, PlayerPrefs/IndexedDB WebGL compatibility, and versioned save schema migrations.
brother: proto
layer: layer-a
triggers:
  - "save system"
  - "persistence"
  - "save migration"
  - "json save"
negative_triggers:
  - "Do NOT serialize raw MonoBehaviour references or skip version fields on save DTOs."
upstream_heritage:
  - "MuharremTozan/unity-agent-skills"
  - "awesome-gamedev-agent-skills"
mcp_tools: []
artifacts:
  - "Assets/Scripts/Core/Persistence/"
---

# unity-data-and-saves — Atomic Persistence & Versioned DTOs

## When to Use & Negative Boundaries
Use once core progression or run-resume state enters `Alpha` or `Beta`. Keep serialization behind a clean `ISaveStore` seam in `Core`.

## Execution Playbook
1. **Pure DTO Schema**: Separate runtime entities from serializable `[Serializable]` DTO structs/classes carrying an explicit `int SchemaVersion`.
2. **Atomic Writes & Corruption Protection**: On desktop, write to `<slot>.tmp`, flush, back up `<slot>.bak`, then atomic-replace; on WebGL, trigger `Application.ExternalEval` / `PlayerPrefs.Save()` cleanly without blocking frames.
3. **Version Migration Chain**: Implement deterministic `v1 -> v2 -> vN` migrators covered by EditMode unit tests so updates never wipe player saves.

## Completion Protocol
Emit `STATUS`, save DTO/store paths, and EditMode round-trip + migration test results.

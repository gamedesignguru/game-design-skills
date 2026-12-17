---
name: unity-mcp-cli-bridge
description: Drives live Unity 6 Editors and cold-starts via standalone unity CLI (com.unity.pipeline) and Unity MCP with preflight checks, fast --project-path targeting, dryRun rehearsal, NeverInSemi gates, and Domain Reload rollback safety.
brother: proto
layer: layer-b
triggers:
  - "unity cli"
  - "unity pipeline"
  - "unity mcp"
  - "run unity tests"
  - "inspect scene"
negative_triggers:
  - "Do NOT edit .unity scene YAML or .prefab files manually on disk when Editor/MCP tools are available."
upstream_heritage:
  - "tea-x-random/unity-game-skills"
  - "Besty0728/Unity-Skills"
  - "Unity-Technologies/skills"
mcp_tools:
  - "proto_unity_preflight"
artifacts:
  - "Temp/UIReview/"
---

# unity-mcp-cli-bridge — Safe Live Unity 6 Editor Control

## When to Use & Negative Boundaries
Use for compiling, inspecting console errors, running EditMode/PlayMode tests, evaluating C#, entering Play Mode, and capturing Game View screenshots.

## Execution Playbook
1. **Preflight First**: Before `unity projects create` or `pipeline install`, run `unity preflight` to verify `auth`, `license`, and `editors`. (Inside sandboxed shells where SSL/GUI launch fails, instruct the user to run `unity license activate` / `unity open "<short_path>"` in their host terminal.)
2. **Fast Targeted Commands**: Always pass `--project-path "<short_path>"` to `unity command` (~seconds) rather than bare `unity status` (which scans all processes slowly).
3. **Observe $\to$ Modify $\to$ Execute $\to$ Verify Loop**:
   - `console status` (verify 0 errors / 0 warnings)
   - `dryRun` rehearsal before destructive scene/asset changes (`NeverInSemi` gate on bulk deletes or prefab overwrites)
   - Run `tests run --mode EditMode` / `PlayMode` and capture Play Mode screenshots for visual audit.
4. **Domain Reload Resilience**: Re-verify MCP/pipeline readiness after script recompilation.

## Completion Protocol
Emit `STATUS`, exact `unity` CLI commands run, and compiler/test pass counts.

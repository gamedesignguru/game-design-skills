---
name: unity-vertical-slice
description: Converts a Pitch brief or Pilot tracer-bullet ticket into a playable, Play-Mode-verified Unity 6 vertical slice and iterates through structured playtest loops.
brother: proto
layer: layer-c
triggers:
  - "build vertical slice"
  - "implement prototype"
  - "playable slice"
  - "unity mvp"
negative_triggers:
  - "Do NOT add unapproved features outside the active Pilot ticket without running scope-check."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
  - "fagemx/gstack-game"
  - "Claude-Code-Game-Studios"
mcp_tools:
  - "proto_unity_preflight"
artifacts:
  - "Assets/_Project/Scenes/"
  - "Assets/_Project/Scripts/"
---

# unity-vertical-slice — Brief-to-Playable Unity 6 Execution

## When to Use & Negative Boundaries
Use when turning locked `Pitch` / `Pilot` specs into a runnable Unity 6 prototype or `$3 itch.io` vertical slice.

## Execution Playbook
1. **Verify Readiness**: Confirm active `Pilot` ticket, `project.yaml`, and `unity` CLI / MCP connectivity (`proto_unity_preflight`).
2. **Build Core Loop First**:
   - Wire pure C# `Core` state machine + rules + EditMode tests before scene visuals.
   - Connect thin `MonoBehaviour` presenters + clickable UGUI/Tilemap view so the full outer loop (`Startup -> Showtime -> Shutdown`) runs end-to-end.
3. **Play-Mode Smoke Verification**: Boot the scene in Unity Play Mode via `unity-pipeline`, confirm zero exceptions, capture Game View screenshots, and inspect with `ui-vision-review`.

## Completion Protocol
Emit `STATUS`, runnable scene path, EditMode/PlayMode test results, and next ticket or feel-pass cue.

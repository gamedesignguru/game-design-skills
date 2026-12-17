---
name: unity-ui-systems
description: Builds UI Toolkit MVVM data-bound interfaces and UGUI responsive Canvas layouts with safe areas, gamepad/keyboard focus navigation, TextMeshPro legibility, and ui-vision-review screenshot verification.
brother: proto
layer: layer-a
triggers:
  - "unity ui"
  - "ugui canvas"
  - "ui toolkit"
  - "hud layout"
negative_triggers:
  - "Do NOT invent game economy rules without checking Pitch's ux-direction.md."
upstream_heritage:
  - "MuharremTozan/unity-agent-skills"
  - "IdoCohen560/claude-unity-game-studio"
  - "awesome-gamedev-agent-skills"
mcp_tools: []
artifacts:
  - "Assets/Scripts/UI/"
---

# unity-ui-systems — UI Toolkit, UGUI & Visual Hierarchy

## When to Use & Negative Boundaries
Use when building HUDs, menus, card trays, tooltips, or wiring Excalidraw paper-prototype screen exports into clickable Unity UI.

## Execution Playbook
1. **Choose the Right Stack**:
   - **UGUI (`Canvas`)**: Rapid clickable paper prototypes, card drag/drop trays, world-space combat bars. Use `CanvasScaler` (`Scale With Screen Size`, `1920x1080`, `Match 0.5`) + proper `RectTransform` anchors and safe-area padding.
   - **UI Toolkit**: Inspector-style dashboards, data-heavy tables, MVVM bindings.
2. **Readability & Affordance Guardrails**:
   - Enforce TextMeshPro font legibility, dark scrims behind text over busy tilemaps/art, and explicit hover/pressed/disabled/selected button states.
   - Wire keyboard/gamepad `Navigation` focus paths for Steam Deck readiness.
3. **Visual Verification**: Capture Game View screenshots via `unity-pipeline` and audit with `ui-vision-review` (`imageReader` MCP) to catch clipping, overlaps, and contrast failures.

## Completion Protocol
Emit `STATUS`, UI script/prefab paths, and screenshot audit notes.

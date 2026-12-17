---
name: art-and-ux-direction
description: Establishes visual identity, screen-flow map, HUD readability rules, input ergonomics, and 7-pass pre-implementation UX/UI wireframe specs (compatible with Excalidraw & ui-vision-review).
brother: pitch
layer: workflow
triggers:
  - "art direction"
  - "ux design"
  - "screen flow map"
  - "wireframe audit"
negative_triggers:
  - "Do NOT write Unity UGUI/UI Toolkit C# scripts directly (route to Proto unity-ui-systems)."
upstream_heritage:
  - "Claude-Code-Game-Studios"
  - "fagemx/gstack-game"
mcp_tools: []
artifacts:
  - "design/ux-direction.md"
  - "design/screen-flow-map.md"
---

# art-and-ux-direction — Visual Identity, Screen Flow & Wireframe UX

## When to Use & Negative Boundaries
Use before building Unity scenes or hiring/generating final art to lock screen navigation, HUD hierarchy, and readable contrast. Route live Unity UI implementation to `Proto` (`unity-ui-systems`).

## Execution Playbook
1. **Screen Flow Map**: Separate **Critical Path Gameplay Screens** (Start, Core Board/Map, Combat/Table, End-of-Run) from **Deferred Shell/Meta Screens** (Auth, Leaderboards, Full Settings) using `design/screen-flow-map.md`.
2. **7-Pass Pre-Implementation UX Check**:
   - Clarity in 3 seconds (what can the player click right now?)
   - Spatial hierarchy & F/Z-pattern scan
   - Interactive affordances (hover, drag, disabled, selected states)
   - Typography scale & contrast over gameplay backgrounds
   - Aspect ratio & safe-area resilience (`16:9`, `16:10`, Ultrawide)
   - Input parity (mouse drag vs click-click vs gamepad focus)
   - Error/empty states
3. **Wireframe Staging**: Note exported Excalidraw PNG/SVG layers (`no_labels`, `buttons_full`) so `Proto` can turn them into a clickable paper prototype fast.

## Completion Protocol
Report `STATUS`, `design/ux-direction.md` & `design/screen-flow-map.md` outputs, and any UX blockers before `Proto` builds UI.

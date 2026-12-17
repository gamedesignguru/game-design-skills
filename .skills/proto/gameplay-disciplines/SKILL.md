---
name: gameplay-disciplines
description: Modular Unity 6 implementation playbook covering 2D/3D movement, cameras, input buffering, physics tuning, URP/HLSL shaders, procedural generation, audio buses, and enemy/unit AI (FSM, BT, Utility, GOAP).
brother: proto
layer: layer-c
triggers:
  - "character controller"
  - "camera system"
  - "input buffer"
  - "enemy ai"
  - "shader urp"
  - "procedural generation"
negative_triggers:
  - "Do NOT over-engineer GOAP/DOTS when a clean 3-state FSM satisfies the prototype ticket."
upstream_heritage:
  - "awesome-gamedev-agent-skills"
mcp_tools: []
artifacts:
  - "Assets/_Project/Scripts/Gameplay/"
---

# gameplay-disciplines — Core Unity 6 Gameplay Recipes

## When to Use & Negative Boundaries
Use when implementing specific gameplay systems inside a vertical slice or beta milestone. Pick the simplest pattern that satisfies the feel bar.

## Execution Playbook
1. **Controls & Input**: Implement Unity Input System `InputAction` maps with coyote time, input buffering (`0.12s–0.18s`), and responsive cancellation windows.
2. **Camera & Spatial Clarity**: Configure Cinemachine / 2D Pixel-Perfect / Orthographic framing with bounded lookahead and Trauma-based screen shake separated from camera target position.
3. **AI & Encounter Pacing**: Default to clean `ScriptableObject`-parameterized FSMs or Utility scorers; escalate to Behavior Trees or GOAP only when emergent multi-goal behaviors are core to the pitch.
4. **Audio & Shaders**: Route SFX/BGM through `AudioMixer` buses (Master/SFX/Music/UI) with pitch/volume jitter (`0.94–1.06`) and URP Shader Graph / 2D Lit feedback flashes.

## Completion Protocol
Emit `STATUS`, implemented gameplay system paths, and tunable `ScriptableObject` / inspector parameters.

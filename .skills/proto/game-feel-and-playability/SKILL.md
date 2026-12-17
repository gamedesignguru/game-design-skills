---
name: game-feel-and-playability
description: Diagnoses flat or unresponsive mechanics using a 7-dimension (/14) Game Feel rubric (hit-stop, trauma shake, squash-stretch, input rhythm, audio punch) and a 6-dimension (/12) Playability rubric.
brother: proto
layer: layer-c
triggers:
  - "game feel"
  - "juice pass"
  - "feel pass"
  - "playability review"
  - "combat feels flat"
negative_triggers:
  - "Do NOT mask broken core mechanics with particles before checking rule clarity and input responsiveness."
upstream_heritage:
  - "fagemx/gstack-game"
  - "awesome-gamedev-agent-skills"
mcp_tools:
  - "proto_feel_playability_rubric"
artifacts:
  - "production/feel-audit.md"
---

# game-feel-and-playability — 7-Dim Feel & 6-Dim Playability Pass

## When to Use & Negative Boundaries
Use after a vertical slice runs cleanly to elevate responsiveness, readability, and tactile satisfaction before demoing or recording trailers.

## Execution Playbook
1. **Score 7 Game-Feel Dimensions (0–2 each, `/14` total)**:
   - Input Responsiveness & Buffering
   - Hit-Stop / Micro-Freeze Timing (`30–70ms` on heavy impacts)
   - Camera Trauma & Impulse Recoil
   - Squash, Stretch & Tween Easing
   - Anticipation & Follow-Through Silhouettes
   - Audio Layering & Pitch/Transient Punch
   - State-Change Telegraphing (hover, crit, damage flash)
2. **Score 6 Playability Dimensions (0–2 each, `/12` total)**:
   - 10-Second Rule Legibility
   - HUD / Board State Clarity
   - Error Recovery & Undo/Cancel Forgiveness
   - Pacing & Downtime Trim
   - Difficulty Telegraphing & Fairness
   - End-of-Run Feedback & Replay Friction
3. **Prescribe Top 3 High-Impact Fixes**: Call `proto_feel_playability_rubric` if connected, implement the lowest-score fixes first, and re-verify in Play Mode.

## Completion Protocol
Emit `STATUS`, `/14` Feel + `/12` Playability scores before/after, and verified polish changes.

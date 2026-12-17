---
name: unity-qa-and-debug
description: Runs 8-dimension QA passes, 3-strike hypothesis debugging, adversarial save-corruption/exploit checks, and Play Mode screenshot visual QA via ui-vision-review.
brother: proto
layer: layer-c
triggers:
  - "qa pass"
  - "debug bug"
  - "smoke check"
  - "soak test"
  - "visual qa"
negative_triggers:
  - "Do NOT guess blindly past 2 failed hypotheses; apply 3-strike root-cause escalation."
upstream_heritage:
  - "fagemx/gstack-game"
  - "Claude-Code-Game-Studios"
mcp_tools: []
artifacts:
  - "production/qa-report.md"
---

# unity-qa-and-debug — 8-Dim QA, 3-Strike Debug & Visual Audit

## When to Use & Negative Boundaries
Use before itch.io/Steam builds, fellowship submissions, or whenever tracking down stubborn Unity runtime/UI bugs.

## Execution Playbook
1. **3-Strike Hypothesis Debugging**:
   - State exact reproduction steps + observed vs expected behavior.
   - Test Hypothesis #1 with minimal diagnostic logging/EditMode test.
   - If 2 hypotheses fail, stop shotgunning and re-read state transitions, Unity lifecycle order (`Awake`/`OnEnable`/`Start`), or `.asmdef`/IL2CPP stripping assumptions.
2. **8-Dimension QA Matrix**:
   - *Boot/Startup*, *Core Loop Completion*, *Loss/Restart*, *Pause/Resume*, *Save/Load*, *Resolution/Aspect (`16:9`/`16:10`)*, *Input Edge Cases (rapid double-click, drag cancel)*, and *Console Zero-Error Soak*.
3. **Visual QA**: Capture Play Mode screenshots in `Temp/UIReview/` and inspect with `ui-vision-review` (`imageReader`).

## Completion Protocol
Emit `STATUS`, pass/fail across all 8 QA dimensions in `production/qa-report.md`, and any open `P0/P1` bugs.

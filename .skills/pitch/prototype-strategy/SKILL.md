---
name: prototype-strategy
description: Selects the lowest-fidelity validation test (Paper, Excalidraw Clickable, Wizard-of-Oz, or Throwaway HTML/JS) to prove core loop fun before writing production Unity C#.
brother: pitch
layer: workflow
triggers:
  - "prototype strategy"
  - "paper prototype"
  - "validate core loop"
  - "test idea before unity"
negative_triggers:
  - "Do NOT build production Unity .asmdef systems or polish shaders here (route to Proto unity-vertical-slice)."
upstream_heritage:
  - "sethdford/claude-skills"
  - "Yuki001/game-dev-skills"
mcp_tools: []
artifacts:
  - "design/prototype-plan.md"
  - "prototypes/"
---

# prototype-strategy — Lowest-Fidelity Core Loop Validation

## When to Use & Negative Boundaries
Use right after `one-page-gdd` or `design-red-team` to answer one risky gameplay hypothesis in hours instead of weeks.

## Execution Playbook
1. **Name the Single Riskiest Assumption**: (e.g., *"Does combining Texas Hold 'Em hands with tower placement create meaningful tension?"*).
2. **Select Lowest-Fidelity Medium**:
   - **Tabletop / Index Cards**: Best for deckbuilders, economy math, turn pacing.
   - **Clickable Excalidraw / Wireframe Shell**: Best for HUD density, screen flow, and clarity checks.
   - **Wizard-of-Oz / Spreadsheet**: Best for AI/opponent heuristics and economy curves.
   - **Throwaway HTML/JS or Greybox Scene**: Best for spatial timing, cooldown feel, and real-time wave pressure.
3. **Define Pass/Fail Criteria**: Specify 3 concrete playtest questions and the kill/pivot threshold before touching Unity production scripts.

## Completion Protocol
Emit `STATUS`, chosen fidelity level, exact hypothesis + pass/fail rules in `design/prototype-plan.md`, and handoff prompt for `Proto` if Unity greybox is selected.

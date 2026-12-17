---
name: design-red-team
description: Clean-room evidence-based game design critique separating verified facts from assumptions and running 7-persona player walkthroughs to catch core loop, onboarding, and balance flaws early.
brother: pitch
layer: workflow
triggers:
  - "critique my game design"
  - "red team design"
  - "find flaws in loop"
  - "ftue review"
negative_triggers:
  - "Do NOT use during raw spark ideation before the developer wants critique (use spark-lens)."
upstream_heritage:
  - "Yuki001/game-dev-skills"
  - "fagemx/gstack-game"
  - "Roobyx/awesome-game-design"
mcp_tools:
  - "pitch_scope_traps"
artifacts:
  - "design/red-team-review.md"
---

# design-red-team — Evidence-Based Design Critique & Player Walkthroughs

## When to Use & Negative Boundaries
Use once `design/game-brief.md` or a GDD draft exists and you want ruthless, constructive stress-testing before committing weeks of Unity engineering.

## Execution Playbook
1. **4-Step Evidence Spine (Facts vs. Assumptions)**:
   - List **Verified Mechanics** explicitly documented in the brief.
   - List **Unproven Assumptions** (e.g., "players will understand hand rankings under a 30s timer").
   - Flag **Start Stoppers** (first 60s confusion), **Show Stoppers** (dominant strategy, softlocks, unwinnable RNG), and **Share Stoppers** (unreadable spectator state).
   - Prescribe concrete design fixes rather than vague criticism.
2. **7-Persona Player Walkthrough**: Stress-test the First-Time User Experience (FTUE) and mid-run loop through seven lenses: *Impatient Skimmer*, *Genre Veteran*, *Min-Max Optimizer*, *Cozy Explorer*, *Colorblind/Low-Contrast Player*, *Controller/Steam Deck User*, and *Streamer/Spectator*.
3. **Failure-Loop Audit**: Check what happens on run loss—does failure teach the player something new and invite "one more run", or just punish?

## Completion Protocol
Emit `STATUS`, critical flaws ranked `P0/P1/P2` in `design/red-team-review.md`, and top assumption to test via `prototype-strategy`.

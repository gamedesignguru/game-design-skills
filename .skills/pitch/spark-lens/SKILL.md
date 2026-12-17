---
name: spark-lens
description: Protects fragile early game ideas from premature scoring or feature bloat while exploring the design space, core fantasy, and emotional imprint.
brother: pitch
layer: workflow
triggers:
  - "brainstorm game idea"
  - "new game spark"
  - "explore design space"
negative_triggers:
  - "Do NOT score scope points or write Unity C# during spark exploration."
upstream_heritage:
  - "fagemx/gstack-game"
  - "abagames/agentic-gamedev-skills"
mcp_tools:
  - "pitch_evaluate_concept"
artifacts:
  - "design/sparks/spark-notes.md"
---

# spark-lens — Fragile Idea Protection & Design-Space Exploration

## When to Use & Negative Boundaries
Use at the `BLANK` or `IDEA` stage when a raw concept is still forming. Do **not** jump straight into Unity C#, sprint tickets (`Pilot`), or harsh red-team scoring (`design-red-team`) before the core fantasy breathes.

## Execution Playbook
1. **Capture Raw Spark Verbatim**: Preserve the developer's exact metaphors, inspiration comps, and weird hooks without sanitizing them.
2. **Design-Space Axis Mapping**: Vary 3–4 orthogonal levers (core verb, perspective/camera, time pressure vs turn-based, risk/reward tension) and propose 3 distinct playable variations without ranking them prematurely.
3. **Emotional Imprint Check**: Name the 2-word emotional contrast (e.g., *Cozy Dread*, *Tactical Greed*) and the player's first 60-second fantasy.
4. **Handoff Cue**: Once one direction sparks excitement, save to `design/sparks/spark-notes.md` and pass to `creative-director` or `one-page-gdd`.

## Completion Protocol
Report `STATUS`, preserved core hook, 3 explored variations, and next recommended Pitch skill.

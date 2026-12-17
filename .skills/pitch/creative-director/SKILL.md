---
name: creative-director
description: Defines 3-5 creative pillars, 6 Ps intake, Fantasy/Loop/Twist framing, and the W.A.R. Model (Worlds, Activities, Resources) while resolving cross-discipline conflicts.
brother: pitch
layer: workflow
triggers:
  - "define game pillars"
  - "creative direction"
  - "war model"
  - "6 ps game intake"
negative_triggers:
  - "Do NOT implement mechanics in C# (route to Proto) or write sprint schedules (route to Pilot)."
upstream_heritage:
  - "NVlabs/Skill2Env"
  - "fagemx/gstack-game"
mcp_tools:
  - "pitch_evaluate_concept"
  - "pitch_scope_traps"
artifacts:
  - "design/pillars-and-war.md"
---

# creative-director — Pillars, 6 Ps & W.A.R. Model Architecture

## When to Use & Negative Boundaries
Use to turn raw sparks into cohesive pillars and the **W.A.R. Model** (`Worlds`, `Activities`, `Resources`). Never write Unity scripts (`Proto`), sprint tickets (`Pilot`), or store copy (`Profit`).

## Execution Playbook
1. **6 Ps Game Intake**: Capture **Person** (target player), **Purpose** (core fantasy), **People** (genre/community comps), **Process** (moment-to-moment loop), **Progress** (run & meta arcs), and **Problems** (*Start*, *Show*, *Share* stoppers).
2. **Fantasy / Loop / Twist Lock**: Write one sentence each for the player fantasy, core 30-second verb loop, and mechanical twist.
3. **3–5 Creative Pillars**: Define non-negotiable pillars so art, audio, and mechanics reinforce the same experience.
4. **W.A.R. Model Breakdown**:
   - **Worlds**: Biomes, boards, spatial nodes, environmental hazards.
   - **Activities**: Core player verbs, turn/wave phases, interaction modes.
   - **Resources**: Units, cards, towers, currencies, stats, and sink/faucet loops.
5. **Scope Trap Check**: Run `pitch_scope_traps` (or `pitch_evaluate_concept`) to flag open-world/netcode/voxel traps early.

## Completion Protocol
Emit `STATUS`, locked pillars, W.A.R. summary written to `design/pillars-and-war.md`, and any flagged scope traps.

---
name: narrative-canon
description: Enforces canon-first reading from design/narrative/ and maps the S.T.O.R.Y. Model (Stages, Storylines, Characters, Classes, Conversations) before drafting lore or dialogue.
brother: pitch
layer: workflow
triggers:
  - "worldbuilding canon"
  - "story model"
  - "characters and dialogue"
  - "narrative design"
negative_triggers:
  - "Do NOT invent contradicting lore if canon files are missing without flagging NEEDS_CONTEXT."
upstream_heritage:
  - "Claude-Code-Game-Studios"
mcp_tools: []
artifacts:
  - "design/narrative/canon.md"
---

# narrative-canon — Canon-First S.T.O.R.Y. Model

## When to Use & Negative Boundaries
Use before writing any character bios, quest arcs, barks, or Yarn/Ink dialogue scripts. Do not contradict existing `design/narrative/` canon or write Unity dialogue runner code (`Proto`).

## Execution Playbook
1. **Canon Audit**: Read all files in `design/narrative/` (or `02_The_Vision/`). If canon does not exist and `modes.rigor != minimal`, halt with `NEEDS_CONTEXT` or scaffold `design/narrative/canon.md` with explicit developer confirmation.
2. **S.T.O.R.Y. Matrix Mapping**:
   - **Stages (`NRT-STG`)**: Physical locations, acts, or encounters players visit.
   - **Storylines (`NRT-STL`)**: Main progression beats, faction arcs, scripted events.
   - **Characters (`NRT-CHR`)**: Named champions, companions, bosses, NPCs.
   - **Classes (`NRT-CLS`)**: Player/enemy archetypes and stat/deck identities.
   - **Conversations (`NRT-CNV`)**: Dialogue trees, bark tables, lore logs.
3. **Tone & Terminology Lock**: Maintain a glossary of proper nouns, factions, and mechanics terms so UI strings and dialogue stay consistent.

## Completion Protocol
Emit `STATUS`, updated `design/narrative/canon.md`, and any unresolved canon questions.

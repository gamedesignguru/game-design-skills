---
name: grill-and-spec
description: Interrogates ambiguous feature requests via structured /grill-me questioning, sharpens domain terminology, and synthesizes decisions into a crisp PRD, ADR, and 4-phase backward SCOPE plan (Gold to Prototype).
brother: pilot
layer: workflow
triggers:
  - "grill me"
  - "spec this feature"
  - "backward plan"
  - "write adr"
negative_triggers:
  - "Do NOT write production C# before decisions are locked."
upstream_heritage:
  - "mattpocock/skills"
  - "BMad Game Dev Studio"
mcp_tools:
  - "pilot_backward_plan"
artifacts:
  - "production/specs/"
  - "design/adr/"
---

# grill-and-spec — Decision Interrogation & Backward Spec Synthesis

## When to Use & Negative Boundaries
Use when a feature idea, system boundary, or milestone scope is ambiguous. Sharpen the spec before `to-tickets` or `Proto` begins coding.

## Execution Playbook
1. **Targeted Interrogation (`/grill-me`)**: Ask focused multiple-choice questions on unresolved rules, edge cases, UI flow, and deferred vs required scope until no high-risk ambiguity remains.
2. **4-Phase Backward Blueprint (Gold $\to$ Beta $\to$ Alpha $\to$ Prototype)**:
   - **Gold** (Steam Launch ~\$14.99)
   - **Beta** (Steam Playtest / Next Fest Demo)
   - **Alpha** (Paid Vertical Slice on itch.io ~\$3)
   - **Prototype** (Free Paper / Greybox MVP on itch.io)
3. **Output Format**:
   - `minimal` rigor: concise spec summary + acceptance criteria.
   - `standard` / `full`: formal spec + Architecture Decision Record (ADR) via `templates/adr-template.md`.

## Completion Protocol
Emit `STATUS`, locked decisions list, backward phase table, and spec/ADR paths.

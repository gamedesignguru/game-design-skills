---
name: retro-and-env
description: Reviews sprint velocity, bug density, and AI-agent environment friction (rules, hooks, skills) in a living process_log.md with at most 3 concrete action items.
brother: pilot
layer: workflow
triggers:
  - "retro"
  - "process log"
  - "improve skills"
  - "what slowed us down"
negative_triggers:
  - "Do NOT generate a 15-item wish list; cap improvements strictly at 3 concrete actions."
upstream_heritage:
  - "mattpocock/skills"
  - "fagemx/gstack-game"
mcp_tools: []
artifacts:
  - "docs/process_log.md"
  - "production/retro.md"
---

# retro-and-env — Sprint Retro & Living Skill Evolution

## When to Use & Negative Boundaries
Use at the end of a sprint, prototype push, or major workflow milestone to turn real friction into permanent skill/hook upgrades.

## Execution Playbook
1. **Gather Factual Signals**: Review completed tickets, `git log` churn, recurring Unity/CI errors, and agent misroutings.
2. **Record in Living `process_log.md`**: Document inputs, environment discoveries, bottlenecks, and extracted process rules (matching Game Design Guru's living skill methodology).
3. **Cap at $\le 3$ Concrete Actions**: Propose up to 3 specific edits to `AGENTS.md`, `.skills/`, `hooks/`, or `project.yaml`, plus confirm before editing shared global skills.

## Completion Protocol
Emit `STATUS`, updated `process_log.md` summary, and the $\le 3$ prioritized environment/skill improvements.

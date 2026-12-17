---
name: to-tickets
description: Breaks locked specs into vertical tracer-bullet tickets with explicit blocking edges and verifiable acceptance criteria in production/sprints/.
brother: pilot
layer: workflow
triggers:
  - "create tickets"
  - "sprint plan"
  - "tracer bullets"
  - "break down tasks"
negative_triggers:
  - "Do NOT create horizontal layer-only tasks that delay playable verification."
upstream_heritage:
  - "mattpocock/skills"
  - "Claude-Code-Game-Studios"
mcp_tools:
  - "pilot_backward_plan"
artifacts:
  - "production/sprints/current-sprint.md"
---

# to-tickets — Vertical Tracer-Bullet Sprint Slicing

## When to Use & Negative Boundaries
Use after `grill-and-spec` or `one-page-gdd` to convert specs into small, vertically testable tickets. Never slice purely horizontal tasks ("write all models, then all UI") that cannot be played until the end.

## Execution Playbook
1. **Enforce Tracer-Bullet Ordering**: Every ticket must cut end-to-end across Core rule + minimal UI/feedback + EditMode/PlayMode test so something runnable exists after every ticket.
2. **Define Ticket Contract**: Using `templates/sprint-tickets.md`, include: `Ticket ID`, `Phase`, `Brother Owner`, `Depends On`, `Acceptance Criteria`, and `Verification Command`.
3. **Mark Blocking Edges**: Explicitly highlight critical-path blockers and parallelizable work.

## Completion Protocol
Emit `STATUS`, path to `production/sprints/current-sprint.md`, total ticket count, and first critical-path ticket for `Proto`.

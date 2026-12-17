---
name: milestone-gate
description: Validates phase readiness across design, architecture, QA, and commercial evidence, and propagates GDD/brief changes cleanly across affected tickets and ADRs.
brother: pilot
layer: workflow
triggers:
  - "milestone review"
  - "gate check"
  - "ready for alpha"
  - "propagate design change"
negative_triggers:
  - "Do NOT block solo minimal rigor sessions with ceremonial gates unless requested or shipping."
upstream_heritage:
  - "Claude-Code-Game-Studios"
mcp_tools:
  - "pilot_scope_check"
artifacts:
  - "production/milestone-gate.md"
---

# milestone-gate — Phase Readiness & Design-Change Propagation

## When to Use & Negative Boundaries
Use at transitions between Paid Prototype stages (Paper Prototype $\to$ Paid Slice $\to$ Steam Demo $\to$ Gold Launch) or whenever a major `Pitch` change alters existing `Proto` work.

## Execution Playbook
1. **Respect Rigor Mode**: In `minimal` rigor, run a lightweight evidence check without hard bureaucratic blocks; in `standard`/`full`, require verified test & build artifacts.
2. **Gate Checklist**: Verify (a) Design brief/spec alignment (`Pitch`), (b) `scope-check` verdict (`Pilot`), (c) PlayMode/EditMode tests & frame/UI audit (`Proto`), (d) Market/storefront beat (`Profit`).
3. **Design-Change Propagation**: When a mechanic or screen changes, list every impacted ticket, C# interface/SO, and test file so stale assumptions don't linger.

## Completion Protocol
Emit `STATUS`, gate verdict (`READY` / `HOLD`), and exact propagation list.

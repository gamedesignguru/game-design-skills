---
name: cut-list
description: Applies ADD, KEEP, DEFER, and CUT triage to trim non-essential scope, separate Critical Path from Deferred Shell/Meta, and lock a concrete shippable polish list.
brother: pilot
layer: workflow
triggers:
  - "cut list"
  - "trim scope"
  - "scope-check failed"
  - "defer features"
negative_triggers:
  - "Do NOT silently delete user code; write recommendations to production/cut-list.md and confirm before removing files."
upstream_heritage:
  - "Claude-Code-Game-Studios"
  - "fagemx/gstack-game"
mcp_tools:
  - "pilot_fellowship_triage"
artifacts:
  - "production/cut-list.md"
---

# cut-list — Ruthless Milestone Scope Triage

## When to Use & Negative Boundaries
Use when `scope-check` emits `CONCERNS`/`FAIL`, or when a fellowship/jam/demo deadline demands ruthless prioritization.

## Execution Playbook
1. **Inventory Candidate Items**: Gather every pending feature, screen, and polish item.
2. **Apply `ADD / KEEP / DEFER / CUT` Buckets**:
   - `KEEP`: Directly proves core loop fun or unlocks milestone demo/evaluation.
   - `DEFER`: Valuable later (Auth, Leaderboards, Online Lobbies, Meta Settings, Secondary Modes) $\to$ move to next Paid Prototype stage.
   - `CUT`: Low leverage / high risk for current target $\to$ remove cleanly.
   - `ADD`: Only small glue items strictly needed to make `KEEP` playable (e.g., Restart button, basic tutorial tooltip).
3. **Output Re-Baselined Target**: Write `production/cut-list.md` and update `active.md`.

## Completion Protocol
Emit `STATUS`, count of items kept/deferred/cut, and updated baseline count for `scope-check`.

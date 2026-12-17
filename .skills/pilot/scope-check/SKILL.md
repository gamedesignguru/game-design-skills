---
name: scope-check
description: Read-only static analysis comparing baseline scope docs against git log and code diffs using deterministic Net Scope Change percentage math; emits PASS, CONCERNS, FAIL, or NOT ASSESSED.
brother: pilot
layer: workflow
triggers:
  - "scope check"
  - "check scope creep"
  - "compare git to brief"
negative_triggers:
  - "Do NOT edit gameplay scripts or rubber-stamp empty templates as PASS."
upstream_heritage:
  - "Claude-Code-Game-Studios"
mcp_tools:
  - "pilot_scope_check"
artifacts:
  - "production/scope-check-report.md"
---

# scope-check — Deterministic Scope Creep Math

## When to Use & Negative Boundaries
Run before starting new features, between milestones, or whenever a project feels bloated. This is strictly read-only analysis.

## Execution Playbook
1. **Parse Baseline**: Count concrete planned baseline items from `design/game-brief.md`, `design/gdd/`, or `production/sprints/`. If only placeholder headers exist (`Total Planned Baseline Items == 0`), immediately emit **`NOT ASSESSED`** (never a false `PASS`).
2. **Inspect Actual Progress**: Read `git log`, recent diffs, and `TODO`/`FIXME` additions to tally `Implemented Baseline Items`, `Discovered Additions`, and `Cut Items`.
3. **Compute Exact Formula** (or call `pilot_scope_check` MCP tool):
   $$\text{Net Scope Change \%} = \left( \frac{\text{Implemented Baseline} + \text{Discovered Additions} - \text{Cut Items}}{\text{Total Planned Baseline Items}} - 1 \right) \times 100$$
4. **Apply Verdict Thresholds**:
   - $\le 0\%$: **`PASS`**
   - $1\% - 15\%$: **`CONCERNS`** (recommend minor deferrals)
   - $> 15\%$: **`FAIL`** (halt new feature additions until `cut-list` runs or baseline is formally re-approved).

## Completion Protocol
Emit `STATUS`, exact numeric breakdown + verdict (`PASS`/`CONCERNS`/`FAIL`/`NOT ASSESSED`), and whether `cut-list` is required.

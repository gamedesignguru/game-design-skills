---
name: unity-code-reviewer
description: Executes a 3-pass Unity 6 C# review covering Pass 0 (design intent survival), Pass 1 (frame budget, GC allocations, physics sync), and Pass 2 (C# quality and Unity anti-patterns).
brother: proto
layer: layer-a
triggers:
  - "review unity code"
  - "c# code review"
  - "check gc allocations"
negative_triggers:
  - "Do NOT rewrite game design pillars during a technical code review."
upstream_heritage:
  - "MuharremTozan/unity-agent-skills"
  - "fagemx/gstack-game"
mcp_tools: []
artifacts:
  - "production/code-review.md"
---

# unity-code-reviewer — 3-Pass Unity 6 C# Audit

## When to Use & Negative Boundaries
Use before merging features from `03_The_Workshop/` or `prototypes/` into production `Assets/Scripts/`.

## Execution Playbook
1. **Pass 0 — Design Intent Survival**: Verify the implemented rules match `design/game-brief.md` and `SCOPE` acceptance criteria without silent edge-case drift.
2. **Pass 1 — Frame Budget & Allocation Audit**:
   - Flag per-frame heap allocations (`LINQ`, string concatenation, `new List<>()`, lambda closures) inside `Update()`, `FixedUpdate()`, and `LateUpdate()`.
   - Flag uncached `GetComponent`, `GameObject.Find`, `FindAnyObjectByType` in hot paths, and `WaitForSeconds` allocations in tight loops.
3. **Pass 2 — Unity 6 & C# Hygiene**:
   - Verify `[SerializeField] private` encapsulation, missing `OnDisable`/`OnDestroy` event unsubscriptions, `.meta` file pairing, and WebGL/IL2CPP AOT safety (e.g., MoonSharp `UserData` registration).

## Completion Protocol
Emit `STATUS`, findings grouped by severity (`P0/P1/P2`), and exact file/line fixes.

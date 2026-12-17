---
name: project-stage-detect
description: Audits existing repositories or fresh workspaces to classify lifecycle stage, detect missing briefs or ADRs, and trigger Grant/Fellowship Fast-Track triage when deadlines are within 14 days.
brother: pilot
layer: workflow
triggers:
  - "project stage"
  - "audit repo"
  - "where does project stand"
  - "fellowship triage"
negative_triggers:
  - "Do NOT write gameplay code or invent lore during stage detection."
upstream_heritage:
  - "Claude-Code-Game-Studios"
  - "fagemx/gstack-game"
mcp_tools:
  - "pilot_fellowship_triage"
artifacts:
  - "production/stage-audit.md"
---

# project-stage-detect — Workspace Audit & Fast-Track Triage

## When to Use & Negative Boundaries
Use on brownfield repos or whenever starting a session on an active project to establish factual project state. Never modify C# code or invent mechanics here.

## Execution Playbook
1. **Scan Workspace Signals**: Check `project.yaml`, `design/` (or `02_The_Vision/`), `production/`, `marketing/`, `Assets/` (or `04_The_Code/`), and `git log -n 10`.
2. **Classify State**: Emit `BLANK`, `IDEA`, `DOCUMENTED`, `REVIEWED`, `BUILDING`, or `SHIPPING` plus missing foundational artifacts (e.g. `Assets/` exists without `design/game-brief.md`).
3. **Hard-Deadline Fast-Track Check**: If a grant, fellowship (e.g., Unity Fellowship), or game jam is $\le 14$ days away:
   - Immediately trigger **Critical Path vs Deferred Shell/Meta** separation (playable core loop + clean UI + gameplay trailer + 12-month roadmap first; defer Auth, Leaderboards, Lobbies, deep Settings).

## Completion Protocol
Emit `STATUS`, detected stage, artifact inventory, and single highest-leverage next step.

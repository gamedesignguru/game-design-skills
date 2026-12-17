---
name: market-roadmap
description: Plans the commercial Paid Prototype Pipeline calendar from Free itch.io Paper Prototype and paid playtest slice through 8-week Steam Coming Soon buffer, Steam Demo, single Next Fest entry, and email funnels.
brother: profit
layer: workflow
triggers:
  - "marketing roadmap"
  - "launch calendar"
  - "next fest plan"
  - "paid prototype pipeline"
negative_triggers:
  - "Do NOT publish pages, schedule festivals, or send outreach externally without explicit confirmation."
upstream_heritage:
  - "GarrettPetersen/indie-game-marketing-skills"
  - "GameDesignGuru/Paid-Prototype-Pipeline"
mcp_tools:
  - "profit_funnel_emails"
  - "profit_lead_magnets"
artifacts:
  - "marketing/roadmap.md"
---

# market-roadmap — Paid Prototype Commercial Calendar

## When to Use & Negative Boundaries
Use upfront during pre-production or milestone planning to anchor production dates to commercial beats. Never execute external sends or submissions without explicit developer approval.

## Execution Playbook
1. **Map the 4-Stage Paid Prototype Funnel**:
   - **Stage 1 (`paper_prototype`)**: Free itch.io WebGL/Windows build + devlog/Discord feedback + lead magnet capture.
   - **Stage 2 (`paid_playtest`)**: ~\$3 paid vertical slice on itch.io validating real willingness-to-pay.
   - **Stage 3 (`steam_demo`)**: Steam Coming Soon page ($\ge 8$ weeks buffer before launch), public Steam Demo, and **one** targeted Steam Next Fest.
   - **Stage 4 (`steam_launch`)**: Commercial Steam release (~\$14.99 indie tier) + launch email wave + UTM tracking.
2. **Generate Lead Magnets & Funnel Drafts**: Use `profit_lead_magnets` and `profit_funnel_emails` to prepare stage-matched email rows (compatible with `emaillists.my`).

## Completion Protocol
Emit `STATUS`, date-anchored `marketing/roadmap.md`, and pending external confirmation gates.

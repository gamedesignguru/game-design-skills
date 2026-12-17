---
name: trailer-and-devlog
description: Produces 45-second gameplay-first trailer shot plans, timecoded reviews, Shorts/devlog hooks, and press-pitching checklists under strict external-action confirmation rules.
brother: profit
layer: workflow
triggers:
  - "trailer script"
  - "review game trailer"
  - "devlog ideas"
  - "press outreach"
negative_triggers:
  - "Do NOT send press emails, DM creators, or upload videos without explicit developer confirmation."
upstream_heritage:
  - "GarrettPetersen/indie-game-marketing-skills"
  - "Playgama/gamedev-skills"
mcp_tools:
  - "profit_steam_positioning"
artifacts:
  - "marketing/trailer-plan.md"
---

# trailer-and-devlog — Gameplay-First Trailers & Creator Outreach

## When to Use & Negative Boundaries
Use when preparing a Steam Coming Soon trailer, Unity Fellowship demo video, Next Fest reel, or social Shorts/devlogs. Draft all outreach locally; never send externally without confirmation.

## Execution Playbook
1. **The 5-Second Gameplay Rule**: Cut studio logos and slow fade-ins. Open immediately on recognizable core gameplay motion + hook.
2. **45-Second Beat Sheet**:
   - `0:00–0:05`: Core fantasy hook in motion
   - `0:05–0:18`: Core loop verb escalation + crisp UI readability
   - `0:18–0:32`: Synergy / twist / high-stakes boss or combo payoff
   - `0:32–0:45`: Title card + clear CTA (*Play Free Prototype on itch.io* / *Wishlist on Steam*)
3. **Timecoded Review & Shorts Cutdowns**: Flag dead frames, unreadable small text, or missing audio punch, and extract 3 vertical 15s clip hooks for Shorts/TikTok/X.
4. **Press / Creator Checklist**: Prepare non-exclusive vs premiere pitch templates and key-distribution tracking without sending.

## Completion Protocol
Emit `STATUS`, timecoded `marketing/trailer-plan.md`, and confirmation prompt before any external send.

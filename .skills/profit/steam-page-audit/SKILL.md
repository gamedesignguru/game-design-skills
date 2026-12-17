---
name: steam-page-audit
description: Audits Steam Coming Soon and live store pages for conversion readiness, capsule readability, short-description hook, and authentic gameplay screenshots over concept art.
brother: profit
layer: workflow
triggers:
  - "audit steam page"
  - "steam conversion"
  - "capsule critique"
  - "storefront copy"
negative_triggers:
  - "Do NOT update live Steamworks pages directly; draft locally and require confirmation."
upstream_heritage:
  - "GarrettPetersen/indie-game-marketing-skills"
  - "emaillists.my/emalie-mcp"
mcp_tools:
  - "profit_steam_positioning"
  - "profit_steam_sentiment"
artifacts:
  - "marketing/steam-audit.md"
---

# steam-page-audit — Storefront Conversion & Capsule Audit

## When to Use & Negative Boundaries
Use before launching a Steam Coming Soon page, before Steam Next Fest, or when wishlist conversion underperforms. Never modify Steamworks live without explicit confirmation.

## Execution Playbook
1. **Pull Live Positioning & Sentiment Evidence**: Call `profit_steam_positioning` and `profit_steam_sentiment` on 3–5 top comparable titles to extract what real players praise and complain about.
2. **Audit Core Conversion Elements**:
   - **Capsule Art**: Clear silhouette, legible title at small library/search sizes, immediate genre signal.
   - **Short Description**: Hook + core loop + differentiation in $\le 300$ characters (no vague lore fluff).
   - **Screenshots & GIFs**: Authentic, readable gameplay UI in first 4 slots—never concept art placeholders.
   - **About Section**: Scannable feature bullets + GIF breaks + clear call-to-action (Play Demo / Wishlist).
3. **Output Concrete Rewrites**: Save side-by-side current vs recommended copy in `marketing/steam-audit.md`.

## Completion Protocol
Emit `STATUS`, conversion scorecard + top 5 fixes in `marketing/steam-audit.md`, and cited comp evidence.

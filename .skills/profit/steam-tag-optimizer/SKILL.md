---
name: steam-tag-optimizer
description: Executes the 4-part Steam Tag Wizard workflow using W.A.R. DNA comp matching across 21,000+ Steam titles to profile 5-10 comparables, prioritize Top 5 genre tags, and tune the Top 20 similarity pool.
brother: profit
layer: workflow
triggers:
  - "optimize steam tags"
  - "find steam comps"
  - "war dna"
  - "tag wizard"
negative_triggers:
  - "Do NOT invent competitor metrics; query live Strapi/Steam tools or clearly mark offline estimates."
upstream_heritage:
  - "GarrettPetersen/indie-game-marketing-skills"
  - "emaillists.my/emalie-mcp"
mcp_tools:
  - "profit_find_comps"
  - "profit_steam_search"
artifacts:
  - "marketing/steam-tags.md"
---

# steam-tag-optimizer — 4-Part Tag Wizard & W.A.R. DNA Comps

## When to Use & Negative Boundaries
Use early in pre-production (`Pitch` + `Profit`) and again before Steam page launch to ensure Steam's "More Like This" algorithm pairs your game with real earners.

## Execution Playbook
1. **Run W.A.R. DNA & Steam Search**: Call `profit_find_comps` (6-Genre DNA: *Shooters, Survivors, Search, Strategy, Speakers, Sellers* + 3 macro axes) and `profit_steam_search` to gather 5–10 Modern (`2020–2026`) + Hall-of-Fame (`2010–2019`) comps.
2. **Execute the 4-Part Tag Wizard**:
   - **Part 1 — Comparable Pool**: Inspect overlapping tags across top-earning comps.
   - **Part 2 — Top 5 Anchor Tags**: Lock the 5 highest-weight genre/mechanic tags that define buyer expectation.
   - **Part 3 — Top 20 Similarity Pool**: Fill tags 6–20 with accurate perspective, theme, progression, and sub-genre tags (avoiding poisoned/over-broad traps like generic `Indie` in top 5).
   - **Part 4 — Anti-Tag Audit**: Remove misleading tags that attract refunds or hurt discovery.

## Completion Protocol
Emit `STATUS`, ranked Top 5 + Top 20 tag table in `marketing/steam-tags.md`, and cited comp AppIDs.

---
name: pitch-and-festival
description: Evaluates publisher, investor, and Unity Fellowship/grant pitch readiness, maps 12-month Paid Prototype milestones, designs zero-cost lead magnets, and tracks festival deadlines.
brother: profit
layer: workflow
triggers:
  - "fellowship pitch"
  - "publisher pitch"
  - "festival deadlines"
  - "lead magnet"
negative_triggers:
  - "Do NOT submit applications or outreach emails automatically without explicit user sign-off."
upstream_heritage:
  - "fagemx/gstack-game"
  - "tea-x-random/unity-game-skills"
  - "emaillists.my/emalie-mcp"
mcp_tools:
  - "profit_lead_magnets"
  - "profit_funnel_emails"
  - "profit_genre_benchmarks"
artifacts:
  - "marketing/pitch-and-festivals.md"
---

# pitch-and-festival — Grant, Publisher & Festival Readiness

## When to Use & Negative Boundaries
Use when preparing applications (such as Unity Fellowship), publisher decks, Steam/indie festivals, or community lead magnets.

## Execution Playbook
1. **12-Month Milestone Framing**: Map the Paid Prototype Pipeline directly into grant/publisher quarters (Q1 Free itch.io $\to$ Q2 Paid Slice $\to$ Q3 Steam Demo & Next Fest $\to$ Q4 Commercial Launch).
2. **Differentiation & Viability Proof**: Pair `Pitch`'s core fantasy/twist with `Profit`'s cited comp revenue medians (`profit_genre_benchmarks`).
3. **Lead Magnet & Community Funnel**: Run `profit_lead_magnets` to pair a zero-cost digital bonus (e.g., strategy sheet, soundtrack sampler, playtest access) with `emaillists.my` capture.
4. **Festival Submission Matrix**: List target showcases (Steam Next Fest—pick ONE launch-adjacent fest—plus themed Steam/itch/indie showcases) with hard cutoffs and required demo/trailer assets.

## Completion Protocol
Emit `STATUS`, `marketing/pitch-and-festivals.md`, and confirmation checklist before any external submission.

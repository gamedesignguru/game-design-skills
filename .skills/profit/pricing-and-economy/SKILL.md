---
name: pricing-and-economy
description: Validates Paid Prototype pricing hypotheses ($3 slice, $7.99-$14.99 Steam launch), pulls Boxleiter and W.A.R. DNA benchmarks, maps Steamworks regional PPP tiers, and audits Sink/Faucet in-game economies.
brother: profit
layer: workflow
triggers:
  - "price my game"
  - "pricing strategy"
  - "economy balance"
  - "genre benchmarks"
negative_triggers:
  - "Do NOT change live Steamworks pricing or implement Unity economy code directly (route code to Proto)."
upstream_heritage:
  - "GarrettPetersen/indie-game-marketing-skills"
  - "fagemx/gstack-game"
  - "tea-x-random/unity-game-skills"
mcp_tools:
  - "profit_genre_benchmarks"
  - "profit_find_comps"
artifacts:
  - "marketing/pricing-and-economy.md"
---

# pricing-and-economy — Launch Pricing, Benchmarks & Sink/Faucet Balance

## When to Use & Negative Boundaries
Use to ground launch MSRP, Paid Prototype pricing, regional pricing sanity, and in-game currency curves.

## Execution Playbook
1. **Pull Genre Financial Medians**: Call `profit_genre_benchmarks` and `profit_find_comps` to inspect median prices, review thresholds, and top hybrid genre pairs.
2. **Validate Paid Prototype Ladder**:
   - Paper Prototype: **Free** (itch.io validation + email/Discord capture)
   - Vertical Slice: **~\$3** (itch.io willingness-to-pay filter)
   - Commercial Launch: **\$7.99–\$14.99** (anchored to content depth, replayability hours, and comp medians)
3. **Regional PPP & Discount Runway**: Recommend Valve PPP tiers and launch discount (10–20%) strategy.
4. **In-Game Economy Audit**: Map every resource's **Faucets** (sources) vs **Sinks** (costs/upgrades) to prevent mid-run inflation or softlocks.

## Completion Protocol
Emit `STATUS`, cited price benchmarks and Sink/Faucet table in `marketing/pricing-and-economy.md`.

# Game Design Guru: Six Game Genres & W.A.R. DNA Architecture

> **Canonical Standard (v2.0)** — Single source of truth for Four Brothers MCPs, `strapi.gamedesignguru.com`, and Emalie SteamSell (`emaillists.my`).

## 1. Decision-Making Core & Spectrum Model

Every game built under the W.A.R. (Worlds, Activities, Resources) model is fundamentally centered on **player decision-making**. Rather than forcing modern indie hybrids into one rigid bucket, every title expresses **all six gameplay genres** to varying degrees along a **`0–10` DNA Vector**:

- `0–2`: Absent or minimal flavor
- `3–5`: Supporting loop / secondary texture
- `6–7`: Strong Secondary Genre
- `8–10`: Primary Core Loop

From this `war_genre_profile`, every game resolves an explicit **`gdg_primary_genre`** and **`gdg_secondary_genre`**.

---

## 2. Independent Macro Axes (`war_macro_profile`, `0–10`)

At the top-down level, games vary across three independent motivational axes (scored `0–10` independently of the micro loop):

1. **`engine_building` (Acquisition Axis Focus)**: Compounding systems, upgrades, builds, resource conversion, automation, and mastery accumulation (*e.g., Factorio, Balatro, Hades*).
2. **`problem_solving` (Activity Axis Focus)**: Deduction, spatial/logical puzzles, systemic tactics, mystery cracking, and optimal plan execution (*e.g., Outer Wilds, Into the Breach, Tunic*).
3. **`role_playing` (Argument Axis Focus)**: Identity, narrative relationships, moral persuasion, social/economy agency, and expressive world inhabiting (*e.g., Disco Elysium, Stardew Valley, Citizen Sleeper*).

---

## 3. The Six Game Genres (`war_genre_profile`, `0–10`)

1. **`shooters`** — Precision execution, timing, aiming, reflex mastery, movement skill expression (*FPS, TPS, Boomer Shooters, Bullet Hell, Precision Platformers, Action/Rhythm/Arcade Skill Chasers*).
2. **`survivors`** — Horde/wave pressure, positioning under escalation, compounding build synergies, run-based survival (*Bullet Heaven, Horde Survival, Action Roguelites, Extraction/Swarm Arenas*).
3. **`search`** — Exploration, curiosity, secret density, clue synthesis, interconnected navigation (*Metroidvanias, Mystery/Detective, Puzzle Adventures, Atmospheric Extraction/Dungeon Crawlers*).
4. **`strategy`** — Deliberate tactical/systemic planning, turn/real-time resource allocation, deckbuilding, combinatorial optimization (*Deckbuilders, Turn-Based Tactics, Tower Defense, Strategy Roguelikes, Grand/4X/Colony Tactics*).
5. **`speakers`** — Character relationships, branching dialogue, emotional stakes, narrative persuasion, voice/lore (*Visual Novels, Narrative RPGs, Dialogue-Driven Indie Adventures*).
6. **`sellers`** — Merchant trade, shop/craft/farming loops, cozy restoration, logistics/automation economies, valuation (*Cozy Sims, Shopkeepers, Tycoons, Farming/Life Sims, Factory/Logistics Management*).

---

## 4. Scope Trap & Viability Guardrails for Solo Devs

- **Scope Trap Warning (`>= 3` genres scored `>= 7`)**: Solo/duo teams trying to ship three heavy primary loops at once frequently stall before MVP. Aim for **one `8–10` Primary Genre + one `5–7` Secondary Hook** and strip everything else to flavor (`<= 3`).
- **Steam Viability Tiers (Boxleiter Net Take-Home = `total_reviews × era_multiplier × price_usd × 0.385`)**:
  - `hobby`: `< $10,000`
  - `side_income`: `$10,000 – $49,999`
  - `sustainable`: `$50,000 – $249,999`
  - `breakout`: `$250,000 – $999,999`
  - `hit`: `$1,000,000+`

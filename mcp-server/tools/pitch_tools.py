"""Brother 1 (Pitch) tools — supersedes legacy pitch-brother with 6 Ps + W.A.R. + SCOPE + Scope Traps."""

from __future__ import annotations

import re
from typing import Any, Dict, List

from services.market_intel import dna_find_comps


SCOPE_TRAP_CATALOG = [
    {
        "id": "open_infinity",
        "keywords": ("infinite", "procedural universe", "galaxy", "open world", "1000 planets", "endless map"),
        "risk": "Infinite/Open-World Content Trap",
        "impact": "Massive empty world bloat & blown solo timeline.",
        "remedy": "Lock a bounded playable sector or handcrafted node map (e.g., 6-day region loop) first.",
    },
    {
        "id": "real_time_netcode",
        "keywords": ("mmo", "multiplayer", "pvp", "co-op", "netcode", "dedicated server", "realtime sync"),
        "risk": "Multiplayer Netcode & Lobby Trap",
        "impact": "Desync, server ops, and auth shell delay core fun validation.",
        "remedy": "Ship single-player or async/local hotseat Paper Prototype first; defer lobbies to Phase 3+.",
    },
    {
        "id": "custom_physics_voxel",
        "keywords": ("voxel", "destructible everything", "6-dof", "custom physics engine", "fluid sim"),
        "risk": "Unbounded Simulation / Save Bloat Trap",
        "impact": "Frame drops, save corruption, and physics edge-case chaos.",
        "remedy": "Constrain to snap-grid tiles/lanes and deterministic rule evaluations in Core C#.",
    },
]


def pitch_scope_traps(pitch_text: str) -> Dict[str, Any]:
    low = pitch_text.lower()
    detected: List[Dict[str, str]] = []
    for trap in SCOPE_TRAP_CATALOG:
        if any(kw in low for kw in trap["keywords"]):
            detected.append(
                {
                    "id": trap["id"],
                    "risk": trap["risk"],
                    "impact": trap["impact"],
                    "remedy": trap["remedy"],
                }
            )
    return {
        "brother": "pitch",
        "trap_count": len(detected),
        "traps": detected,
        "status": "CONCERNS" if detected else "CLEAN",
    }


def pitch_evaluate_concept(
    pitch_text: str,
    game_name: str = "Untitled Concept",
    target_price: float = 14.99,
) -> Dict[str, Any]:
    low = pitch_text.lower()

    # Heuristic 5D SCOPE extraction
    screens = ["Start Screen", "Core Gameplay HUD", "End-of-Run Summary"]
    if any(w in low for w in ("shop", "merchant", "upgrade", "talent", "card")):
        screens.append("Upgrade / Shop / Deck Overlay")
    if any(w in low for w in ("map", "world", "node", "overworld")):
        screens.append("Region / Node Map View")

    controls = ["Primary Click / Select", "Pause / Cancel"]
    if any(w in low for w in ("drag", "card", "hand", "tower")):
        controls.append("Drag-and-Drop Card / Unit Placement")
    if any(w in low for w in ("wasd", "move", "jump", "aim", "shoot")):
        controls.append("Directional Movement & Action Input")

    objects = ["Player Entity / Champion", "Core Objective / Enemy Wave"]
    if any(w in low for w in ("card", "deck", "poker", "hand")):
        objects.append("Card / Deck / Hand Entities")
    if any(w in low for w in ("tower", "turret", "building")):
        objects.append("Placeable Tower / Structure Nodes")

    persistent_objects = ["Run Progress State", "Currency / Score Ledger", "Settings Preferences"]
    events = ["OnRunStart", "OnTurnOrWaveTick", "OnWinOrLossShutdown"]

    usp = round(len(screens) * 2.5 + len(controls) * 2.0 + len(objects) * 3.0 + len(persistent_objects) * 2.5 + len(events) * 2.0, 1)
    if usp > 48:
        tier = "$14.99 - $19.99 Commercial Indie Launch (Full Paid Prototype Pipeline)"
    elif usp > 32:
        tier = "$9.99 - $14.99 Tight Focused Indie Release"
    else:
        tier = "Free -> $3.00 itch.io Micro-Prototype / Vertical Slice"

    dna = dna_find_comps(pitch_text=pitch_text, limit=4, min_reviews=50)
    traps = pitch_scope_traps(pitch_text)

    words = [w for w in re.findall(r"[A-Za-z0-9'-]+", pitch_text) if len(w) > 2]
    return {
        "brother": "pitch",
        "game_name": game_name,
        "target_price_usd": target_price,
        "recommended_tier": tier,
        "scope_5d": {
            "screens": screens,
            "controls": controls,
            "objects": objects,
            "persistent_objects": persistent_objects,
            "events": events,
            "complexity_usp": usp,
        },
        "war_dna": dna.get("input_dna"),
        "modern_comps": dna.get("modern_comps", []),
        "scope_traps": traps["traps"],
        "next_recommended_skill": ".skills/pitch/one-page-gdd/SKILL.md",
        "token_count": len(words),
    }

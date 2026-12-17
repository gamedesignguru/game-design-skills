#!/usr/bin/env python3
"""
Build site/src/data/catalog.json directly from canonical .skills/ and engines/
so the landing page and MCP catalog API never drift from SKILL.md files.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from sync_adapters import parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".skills"
ENGINES_DIR = ROOT / "engines"
OUT_PATH = ROOT / "site" / "src" / "data" / "catalog.json"

BROTHER_ORDER = ["pitch", "pilot", "profit", "proto"]
BROTHER_META = {
    "pitch": {
        "id": "pitch",
        "name": "Pitch",
        "title": "Creative Director & Worldbuilder",
        "accent": "#F59E0B",
        "tagline": "Don't open Unity until the core loop actually works on paper.",
        "summary": "Turning half-formed sparks into cohesive game pillars, canon-locked lore, clear HUD/UX direction, and low-fidelity prototypes that test whether an idea is fun before you write a line of C#.",
        "samplePrompt": "@pitch I want a cozy roguelike deckbuilder about repairing haunted lighthouses. Help me explore the core loop and write a one-page brief.",
        "handsOff": "Never writes production Unity C# (Proto), sprint tickets (Pilot), or Steam tag audits (Profit).",
        "portrait": "images/brothers/pitch.png",
    },
    "pilot": {
        "id": "pilot",
        "name": "Pilot",
        "title": "Producer & Scope Guardian",
        "accent": "#06B6D4",
        "tagline": "Scope creep kills more indie games than bad code.",
        "summary": "Auditing where your project actually stands, interrogating vague feature ideas into crisp specs, slicing work into vertical tracer-bullet tickets, and running read-only /scope-check math against your git history.",
        "samplePrompt": "@pilot Check my recent commits against design/game-brief.md and tell me what needs to go on the cut list before this weekend's milestone.",
        "handsOff": "Never invents lore (Pitch), edits gameplay scripts (Proto), or prices your game (Profit).",
        "portrait": "images/brothers/pilot.png",
    },
    "profit": {
        "id": "profit",
        "name": "Profit",
        "title": "Commercial Strategist & Storefront Lead",
        "accent": "#10B981",
        "tagline": "Great games still flop if Steam doesn't know who to show them to.",
        "summary": "Treating commercial positioning as an upfront design constraint—auditing Steam Coming Soon pages, optimizing top 20 tags against real comps, validating $3-$14.99 pricing, and planning Next Fest and email funnels.",
        "samplePrompt": "@profit Audit my Steam tags against 8 comparable roguelike deckbuilders and map out an 8-week Next Fest runway.",
        "handsOff": "Never refactors C# architecture (Proto), rewrites story canon (Pitch), or publishes pages externally without confirmation.",
        "portrait": "images/brothers/profit.png",
    },
    "proto": {
        "id": "proto",
        "name": "Proto",
        "title": "Lead Unity 6 Engineer & Feel Specialist",
        "accent": "#A855F7",
        "tagline": "Clean architecture, crisp hit-stop, zero-drama builds.",
        "summary": "Building ScriptableObject-driven Unity 6 C# systems, driving the live Unity Editor via MCP and Unity CLI, turning briefs into playable vertical slices, diagnosing dead game feel, running 8-dim QA, and shipping builds.",
        "samplePrompt": "@proto Build the vertical slice for the parry mechanic in Unity 6, then run a feel pass and check for GC allocations.",
        "handsOff": "Never expands scope without Pilot's /scope-check or alters core pillars without Pitch.",
        "portrait": "images/brothers/proto.png",
    },
}


def extract_catalog() -> Dict[str, Any]:
    skills: List[Dict[str, Any]] = []
    brothers_counts = {b: 0 for b in BROTHER_ORDER}

    for path in sorted(SKILLS_DIR.rglob("SKILL.md")):
        meta, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        layer = str(meta.get("layer", ""))
        brother = str(meta.get("brother", ""))
        if layer == "umbrella" or brother == "router":
            continue
        if brother in brothers_counts:
            brothers_counts[brother] += 1
        skills.append(
            {
                "name": str(meta.get("name", path.parent.name)),
                "brother": brother,
                "layer": layer,
                "description": str(meta.get("description", "")),
                "triggers": meta.get("triggers", []),
                "negative_triggers": meta.get("negative_triggers", []),
                "upstream_heritage": meta.get("upstream_heritage", []),
                "mcp_tools": meta.get("mcp_tools", []),
                "artifacts": meta.get("artifacts", []),
                "path": path.relative_to(ROOT).as_posix(),
            }
        )

    skills.sort(key=lambda s: (BROTHER_ORDER.index(s["brother"]) if s["brother"] in BROTHER_ORDER else 99, s["name"]))

    engines: List[Dict[str, Any]] = []
    if ENGINES_DIR.exists():
        for path in sorted(ENGINES_DIR.rglob("SKILL.md")):
            meta, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
            engines.append(
                {
                    "id": path.parent.name,
                    "name": str(meta.get("name", path.parent.name)),
                    "description": str(meta.get("description", "")),
                    "path": path.relative_to(ROOT).as_posix(),
                }
            )

    brothers = []
    for b in BROTHER_ORDER:
        info = dict(BROTHER_META[b])
        info["skillCount"] = brothers_counts[b]
        info["skills"] = [s["name"] for s in skills if s["brother"] == b]
        brothers.append(info)

    return {
        "framework": "Four Brothers Framework",
        "repo": "gamedesignguru/game-design-skills",
        "totalSkills": len(skills),
        "totalEngines": len(engines),
        "brothers": brothers,
        "skills": skills,
        "engines": engines,
    }


def main() -> int:
    catalog = extract_catalog()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {OUT_PATH.relative_to(ROOT)} ({catalog['totalSkills']} skills, {catalog['totalEngines']} engines).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

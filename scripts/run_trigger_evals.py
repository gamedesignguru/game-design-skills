#!/usr/bin/env python3
"""
Deterministic trigger-routing evaluator verifying studio-router dispatch accuracy
across @brother overrides, domain intent keywords, negative boundaries, and engine switches.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
EVALS_PATH = ROOT / "evals" / "router_evals.json"

ENGINES = ("godot", "unreal", "bevy", "phaser", "threejs", "roblox")

BROTHER_KEYWORDS: Dict[str, Tuple[str, ...]] = {
    "pitch": (
        "spark", "brainstorm", "fantasy", "core loop", "brief", "gdd", "lore", "canon",
        "narrative", "story", "art direction", "ux", "wireframe", "red team", "ftue",
        "paper prototype", "critique", "pillar", "war model",
    ),
    "pilot": (
        "scope", "scope-check", "cut list", "ticket", "sprint", "milestone", "gate",
        "retro", "fellowship", "deadline", "backward", "grill", "stage", "commit",
    ),
    "profit": (
        "steam", "tag", "itch.io", "price", "pricing", "trailer", "devlog", "next fest",
        "wishlist", "marketing", "funnel", "email", "festival", "publisher", "revenue", "comp",
    ),
    "proto": (
        "unity", "c#", "csharp", "scriptableobject", "asmdef", "gc allocation", "vertical slice",
        "game feel", "hit-stop", "playability", "qa", "debug", "build", "ship", "steapipe",
        "butler", "editmode", "playmode", "tilemap", "shader", "ui toolkit", "ugui",
    ),
}


def route_prompt(prompt: str) -> Tuple[str, Optional[str]]:
    lower = prompt.lower()

    # 1. Engine switch detection
    if "switch engine" in lower or any(re.search(rf"\b{eng}\b", lower) for eng in ENGINES):
        for eng in ENGINES:
            if re.search(rf"\b{eng}\b", lower):
                return "engine", eng

    # 2. Explicit brother override
    for brother in ("pitch", "pilot", "profit", "proto"):
        if f"@{brother}" in lower or f"/{brother}" in lower:
            return brother, None

    # 3. Weighted keyword intent scoring
    scores = {b: 0 for b in BROTHER_KEYWORDS}
    for brother, keywords in BROTHER_KEYWORDS.items():
        for kw in keywords:
            if kw in lower:
                scores[brother] += 2 if " " in kw else 1

    best_brother = max(scores, key=lambda k: scores[k])
    if scores[best_brother] == 0:
        return "pitch", None
    return best_brother, None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    cases: List[Dict[str, str]] = json.loads(EVALS_PATH.read_text(encoding="utf-8"))["cases"]
    failures = 0

    for idx, case in enumerate(cases, start=1):
        got_brother, got_engine = route_prompt(case["prompt"])
        exp_brother = case["expected_brother"]
        exp_engine = case.get("expected_engine")
        ok = got_brother == exp_brother and (exp_engine is None or got_engine == exp_engine)
        if not ok:
            failures += 1
            print(
                f"FAIL #{idx}: prompt={case['prompt']!r} expected=({exp_brother}, {exp_engine}) got=({got_brother}, {got_engine})",
                file=sys.stderr,
            )

    if failures:
        return 1
    print(f"OK: {len(cases)}/{len(cases)} studio-router trigger evaluations passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

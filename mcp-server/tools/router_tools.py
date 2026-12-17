"""Router & catalog discovery tools (studio_route_task, studio_list_skills, studio_get_skill)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CATALOG_PATH = REPO_ROOT / "site" / "src" / "data" / "catalog.json"

ENGINES = ("godot", "unreal", "bevy", "phaser", "threejs", "roblox")
BROTHER_KEYWORDS: Dict[str, tuple[str, ...]] = {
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
        "game feel", "hit-stop", "playability", "qa", "debug", "build", "ship", "steampipe",
        "butler", "editmode", "playmode", "tilemap", "shader", "ui toolkit", "ugui",
    ),
}


def _load_catalog() -> Dict[str, Any]:
    if CATALOG_PATH.exists():
        return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    return {"framework": "Four Brothers Framework", "totalSkills": 0, "brothers": [], "skills": [], "engines": []}


def studio_list_skills(brother: Optional[str] = None, query: str = "") -> Dict[str, Any]:
    catalog = _load_catalog()
    skills: List[Dict[str, Any]] = catalog.get("skills", [])
    if brother:
        b = brother.strip().lower()
        skills = [s for s in skills if s.get("brother") == b]
    if query.strip():
        q = query.strip().lower()
        skills = [
            s
            for s in skills
            if q in s.get("name", "").lower()
            or q in s.get("description", "").lower()
            or any(q in str(t).lower() for t in s.get("triggers", []))
        ]
    return {
        "total": len(skills),
        "brother_filter": brother,
        "skills": skills,
        "engines": catalog.get("engines", []),
    }


def studio_get_skill(skill_name: str) -> Dict[str, Any]:
    catalog = _load_catalog()
    target = skill_name.strip().lower()
    for skill in catalog.get("skills", []):
        if skill.get("name", "").lower() == target:
            skill_path = REPO_ROOT / skill["path"]
            content = skill_path.read_text(encoding="utf-8") if skill_path.exists() else ""
            return {"found": True, "skill": skill, "markdown": content}
    return {"found": False, "error": f"Skill '{skill_name}' not found."}


def studio_route_task(prompt: str, project_stage: str = "IDEA", engine: str = "unity") -> Dict[str, Any]:
    lower = prompt.lower()

    for eng in ENGINES:
        if "switch engine" in lower and re.search(rf"\b{eng}\b", lower):
            return {
                "dispatched_to": "engine",
                "engine": eng,
                "action": f"python3 scripts/sync_adapters.py --engine {eng}",
                "skill_path": f"engines/{eng}/SKILL.md",
                "reason": "Explicit engine switch requested.",
            }

    for brother in ("pitch", "pilot", "profit", "proto"):
        if f"@{brother}" in lower or f"/{brother}" in lower:
            selected_brother = brother
            reason = f"Explicit @{brother} override detected."
            break
    else:
        scores = {b: 0 for b in BROTHER_KEYWORDS}
        for brother, keywords in BROTHER_KEYWORDS.items():
            for kw in keywords:
                if kw in lower:
                    scores[brother] += 2 if " " in kw else 1
        selected_brother = max(scores, key=lambda k: scores[k])
        if scores[selected_brother] == 0:
            selected_brother = "pitch" if project_stage.upper() in ("BLANK", "IDEA") else "pilot"
            reason = f"Defaulted to {selected_brother} based on project_stage={project_stage}."
        else:
            reason = f"Intent classification matched {selected_brother} domain keywords."

    catalog = _load_catalog()
    candidates = [s for s in catalog.get("skills", []) if s.get("brother") == selected_brother]
    best_skill = candidates[0]["name"] if candidates else selected_brother
    best_hits = -1
    for skill in candidates:
        haystack = " ".join([skill.get("name", ""), skill.get("description", ""), *skill.get("triggers", [])]).lower()
        hits = sum(1 for tok in re.findall(r"[a-z0-9-]+", lower) if len(tok) >= 3 and tok in haystack)
        if hits > best_hits:
            best_hits = hits
            best_skill = skill["name"]

    return {
        "dispatched_to": selected_brother,
        "recommended_skill": best_skill,
        "umbrella_path": f".skills/{selected_brother}/SKILL.md",
        "skill_path": f".skills/{selected_brother}/{best_skill}/SKILL.md",
        "project_stage": project_stage,
        "engine": engine,
        "reason": reason,
    }

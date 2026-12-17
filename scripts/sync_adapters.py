#!/usr/bin/env python3
"""
Generate thin native-discovery skill adapters in .agents/skills/ (Antigravity & Codex)
and .claude/skills/ (Claude Code) from canonical .skills/, optionally swapping the
active lazy-loaded engine pack from engines/<engine>/.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
CANONICAL_DIR = ROOT / ".skills"
ENGINES_DIR = ROOT / "engines"
AGENTS_OUT = ROOT / ".agents" / "skills"
CLAUDE_OUT = ROOT / ".claude" / "skills"

NON_UNITY_ENGINES = ("godot", "unreal", "bevy", "phaser", "threejs", "roblox")


def parse_frontmatter(text: str) -> Tuple[Dict[str, object], str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("Missing YAML frontmatter block")
    raw_yaml, body = match.group(1), match.group(2)
    data: Dict[str, object] = {}
    current_key: str | None = None
    for line in raw_yaml.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        list_match = re.match(r"^\s*-\s+(.*)$", line)
        if list_match and current_key:
            val = list_match.group(1).strip().strip('"').strip("'")
            existing = data.setdefault(current_key, [])
            if isinstance(existing, list):
                existing.append(val)
            continue
        kv_match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if kv_match:
            key = kv_match.group(1)
            val = kv_match.group(2).strip()
            if val == "" or val == "[]":
                data[key] = []
                current_key = key
            else:
                data[key] = val.strip('"').strip("'")
                current_key = None
    return data, body


def discover_canonical_skills(engine: str) -> List[Tuple[str, Path, Dict[str, object]]]:
    skills: List[Tuple[str, Path, Dict[str, object]]] = []
    for skill_md in sorted(CANONICAL_DIR.rglob("SKILL.md")):
        meta, _ = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        name = str(meta.get("name") or skill_md.parent.name)
        rel = skill_md.relative_to(ROOT).as_posix()
        skills.append((name, skill_md, {"rel_path": rel, **meta}))

    if engine != "unity":
        engine_skill = ENGINES_DIR / engine / "SKILL.md"
        if not engine_skill.exists():
            raise FileNotFoundError(f"Requested engine pack not found: {engine_skill}")
        meta, _ = parse_frontmatter(engine_skill.read_text(encoding="utf-8"))
        name = str(meta.get("name") or f"{engine}-engine-pack")
        skills.append((name, engine_skill, {"rel_path": engine_skill.relative_to(ROOT).as_posix(), **meta}))

    return skills


def render_adapter_markdown(name: str, meta: Dict[str, object], target: str) -> str:
    desc = str(meta.get("description", "")).replace('"', "'")
    rel_path = str(meta["rel_path"])
    brother = str(meta.get("brother", "router"))
    return (
        "---\n"
        f"name: {name}\n"
        f'description: "{desc}"\n'
        "---\n\n"
        f"<!-- Generated {target} thin adapter. Never hand-edit; run python3 scripts/sync_adapters.py -->\n"
        f"Canonical source: `{rel_path}` (Brother: `{brother}`).\n\n"
        f"Read `{rel_path}` in full before executing this workflow.\n"
    )


def render_openai_yaml(name: str, meta: Dict[str, object]) -> str:
    desc = str(meta.get("description", "")).replace('"', "'")
    brother = str(meta.get("brother", "router"))
    return (
        f'display_name: "{name}"\n'
        f'short_description: "{desc[:120]}"\n'
        f'default_prompt: "Load {name} ({brother}) from {meta["rel_path"]} and follow its playbook."\n'
    )


def build_expected_tree(engine: str) -> Dict[Path, str]:
    files: Dict[Path, str] = {}
    for name, _, meta in discover_canonical_skills(engine):
        agent_dir = AGENTS_OUT / name
        claude_dir = CLAUDE_OUT / name
        files[agent_dir / "SKILL.md"] = render_adapter_markdown(name, meta, "Antigravity/Codex")
        files[agent_dir / "agents" / "openai.yaml"] = render_openai_yaml(name, meta)
        files[claude_dir / "SKILL.md"] = render_adapter_markdown(name, meta, "Claude Code")
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Four Brothers IDE skill adapters.")
    parser.add_argument("--engine", default="unity", choices=["unity", *NON_UNITY_ENGINES])
    parser.add_argument("--check", action="store_true", help="Verify adapters are in sync without modifying disk.")
    args = parser.parse_args()

    expected = build_expected_tree(args.engine)

    if args.check:
        mismatches: List[str] = []
        for path, content in expected.items():
            if not path.exists():
                mismatches.append(f"Missing: {path.relative_to(ROOT)}")
            elif path.read_text(encoding="utf-8") != content:
                mismatches.append(f"Stale: {path.relative_to(ROOT)}")
        for out_dir in (AGENTS_OUT, CLAUDE_OUT):
            if out_dir.exists():
                for actual in out_dir.rglob("*"):
                    if actual.is_file() and actual not in expected:
                        mismatches.append(f"Extra untracked adapter: {actual.relative_to(ROOT)}")
        if mismatches:
            print("Adapter drift detected:", file=sys.stderr)
            for m in mismatches:
                print(" -", m, file=sys.stderr)
            return 1
        print(f"OK: {len(expected)} adapter files in sync (engine={args.engine}).")
        return 0

    for out_dir in (AGENTS_OUT, CLAUDE_OUT):
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    skill_count = len(discover_canonical_skills(args.engine))
    print(f"Synced {skill_count} skills -> .agents/skills/ & .claude/skills/ (engine={args.engine}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

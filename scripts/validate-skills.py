#!/usr/bin/env python3
"""
Strict validator for Four Brothers canonical SKILL.md files and lazy engine packs.
Checks YAML frontmatter, unique names, valid brothers/layers, Completion Protocol,
and ensures zero PolyForm-Noncommercial license contamination.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List

from sync_adapters import parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".skills"
ENGINES_DIR = ROOT / "engines"

ALLOWED_BROTHERS = {"router", "pitch", "pilot", "profit", "proto", "engine"}
ALLOWED_LAYERS = {"umbrella", "workflow", "layer-a", "layer-b", "layer-c", "engine"}
FORBIDDEN_STRINGS = ("PolyForm Noncommercial", "COMMERCIAL-LICENSE.md", "Stanestane")


def validate_file(path: Path, seen_names: set[str], errors: List[str], check_forbidden: bool = True) -> None:
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")

    try:
        meta, body = parse_frontmatter(text)
    except ValueError as exc:
        errors.append(f"{rel}: {exc}")
        return

    for req in ("name", "description", "brother", "layer"):
        if not meta.get(req):
            errors.append(f"{rel}: missing required frontmatter key '{req}'")

    name = str(meta.get("name", ""))
    if name:
        if not re.match(r"^[a-z0-9-]+$", name):
            errors.append(f"{rel}: name '{name}' must be kebab-case")
        if name in seen_names:
            errors.append(f"{rel}: duplicate skill name '{name}'")
        seen_names.add(name)

    brother = str(meta.get("brother", ""))
    if brother and brother not in ALLOWED_BROTHERS:
        errors.append(f"{rel}: invalid brother '{brother}'")

    layer = str(meta.get("layer", ""))
    if layer and layer not in ALLOWED_LAYERS:
        errors.append(f"{rel}: invalid layer '{layer}'")

    if "## Completion Protocol" not in body:
        errors.append(f"{rel}: missing '## Completion Protocol' section")

    if check_forbidden:
        for bad in FORBIDDEN_STRINGS:
            if bad.lower() in text.lower():
                errors.append(f"{rel}: forbidden license/source string '{bad}' found inside skill body")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    errors: List[str] = []
    seen_names: set[str] = set()

    canonical_files = sorted(SKILLS_DIR.rglob("SKILL.md"))
    engine_files = sorted(ENGINES_DIR.rglob("SKILL.md")) if ENGINES_DIR.exists() else []

    for f in canonical_files:
        validate_file(f, seen_names, errors, check_forbidden=True)
    for f in engine_files:
        validate_file(f, seen_names, errors, check_forbidden=True)

    # Expect 1 studio-router + 4 brothers + 32 child skills = 37 canonical SKILL.md files
    if args.strict and len(canonical_files) != 37:
        errors.append(f"Expected 37 canonical .skills/**/SKILL.md files, found {len(canonical_files)}")

    if errors:
        print("Skill validation FAILED:", file=sys.stderr)
        for err in errors:
            print(" -", err, file=sys.stderr)
        return 1

    print(f"OK: Validated {len(canonical_files)} canonical skills and {len(engine_files)} lazy engine packs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

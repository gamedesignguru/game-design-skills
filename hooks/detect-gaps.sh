#!/usr/bin/env bash
# Session-open gap detector: flags Unity/code folders missing a design brief.
set -euo pipefail

ROOT="${1:-.}"
HAS_CODE=0
HAS_BRIEF=0

if [ -d "$ROOT/Assets" ] || [ -d "$ROOT/prototypes" ] || [ -d "$ROOT/04_The_Code" ]; then
  HAS_CODE=1
fi

if [ -f "$ROOT/design/game-brief.md" ] || [ -d "$ROOT/02_The_Vision" ]; then
  HAS_BRIEF=1
fi

if [ "$HAS_CODE" -eq 1 ] && [ "$HAS_BRIEF" -eq 0 ]; then
  echo "[FourBrothers:detect-gaps] WARNING: Code/prototype folder exists without design/game-brief.md. Run studio-router or @pitch one-page-gdd first."
  exit 0
fi

echo "[FourBrothers:detect-gaps] OK"

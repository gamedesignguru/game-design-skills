#!/usr/bin/env bash
# Persist active task state into active.md before context compaction.
set -euo pipefail

ACTIVE_FILE="${1:-active.md}"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

if [ ! -f "$ACTIVE_FILE" ]; then
  cat > "$ACTIVE_FILE" <<EOF
# Active Session State
- Last Checkpoint: $TIMESTAMP
- Active Brother: studio-router
- Notes: Auto-saved prior to context compaction.
EOF
else
  printf "\n<!-- pre-compact checkpoint: %s -->\n" "$TIMESTAMP" >> "$ACTIVE_FILE"
fi

echo "[FourBrothers:pre-compact] Saved state to $ACTIVE_FILE"

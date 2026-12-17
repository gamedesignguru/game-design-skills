#!/usr/bin/env bash
# Restore active task context immediately after compaction.
set -euo pipefail

ACTIVE_FILE="${1:-active.md}"
if [ -f "$ACTIVE_FILE" ]; then
  echo "[FourBrothers:post-compact] Restoring $ACTIVE_FILE:"
  cat "$ACTIVE_FILE"
else
  echo "[FourBrothers:post-compact] No active.md found; run studio-router to re-orient."
fi

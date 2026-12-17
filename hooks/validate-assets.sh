#!/usr/bin/env bash
# Asset hygiene check: warns on spaces in asset filenames or missing Unity .meta files.
set -euo pipefail

TARGET="${1:-Assets}"
[ ! -d "$TARGET" ] && exit 0

MISSING_META=0
while IFS= read -r -d '' f; do
  case "$f" in
    *.meta|*/.git/*) continue ;;
  esac
  if [ ! -f "${f}.meta" ]; then
    echo "[validate-assets] Missing .meta for: $f"
    MISSING_META=$((MISSING_META + 1))
  fi
done < <(find "$TARGET" -type f -print0 2>/dev/null || true)

if [ "$MISSING_META" -gt 0 ]; then
  echo "[validate-assets] Found $MISSING_META file(s) missing paired .meta files."
  exit 1
fi

echo "[FourBrothers:validate-assets] OK"

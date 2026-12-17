#!/usr/bin/env bash
# Pre-commit validator: catches malformed JSON and unguarded secret tokens in staged files.
set -euo pipefail

STAGED=$(git diff --cached --name-only --diff-filter=ACM 2>/dev/null || true)
[ -z "$STAGED" ] && exit 0

for file in $STAGED; do
  case "$file" in
    *.json)
      python3 -m json.tool "$file" >/dev/null || { echo "[validate-commit] Invalid JSON: $file"; exit 1; }
      ;;
  esac
  if grep -qE '(ghp_[A-Za-z0-9]{20,}|sk_live_[A-Za-z0-9]{16,}|BEGIN (RSA|OPENSSH) PRIVATE KEY)' "$file" 2>/dev/null; then
    echo "[validate-commit] BLOCKED: Potential secret detected in $file"
    exit 1
  fi
done

echo "[FourBrothers:validate-commit] OK"

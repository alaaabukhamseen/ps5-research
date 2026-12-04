#!/usr/bin/env bash
# EXP-NNNN reproduction helper (template). Non-destructive: takes inputs as
# arguments, never downloads, never contacts a console.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ART="$HERE/artifacts"

echo "date_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "host: $(uname -srm)"
echo "python: $(python3 --version 2>&1)"
echo "repo_commit: $(git -C "$ROOT" rev-parse --short HEAD 2>/dev/null || echo none)"

if [[ $# -lt 1 ]]; then
  echo "usage: $0 INPUT [INPUT...]" >&2
  exit 2
fi

mkdir -p "$ART"
n=0
for f in "$@"; do
  n=$((n + 1))
  python3 "$ROOT/tools/inventory.py" inventory "$f" --out "$ART/input-$n.json" \
    --label "input $n" --acquired-via "recorded by operator in README"
done
sha256sum "$ART"/input-*.json

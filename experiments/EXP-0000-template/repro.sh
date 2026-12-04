#!/usr/bin/env bash
# Reproduction script for EXP-0000.
# Non-destructive by default. Do not add steps that modify a console.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ART="$ROOT/experiments/EXP-0000-template/artifacts"
mkdir -p "$ART"

echo "firmware: 14.23 (record full build string before running)"
echo "host: $(uname -a)"
echo "date: $(date -u +%Y-%m-%dT%H:%M:%SZ)"

# --- steps go here ---
# Example: hash an artifact
# sha256sum "$ART/input.bin" | tee "$ART/input.sha256"

echo "done; artifacts in $ART"

#!/usr/bin/env bash
# EXP-0001 reproduction helper: hash a locally obtained official PUP.
# Non-destructive. Does not download, extract, modify, or contact a console.
#
# Usage:
#   ./repro.sh /path/to/PS5UPDATE.PUP
#
# Run it twice on two independent downloads and compare the hashes.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ART="$ROOT/experiments/EXP-0001-baseline-14-23/artifacts"
mkdir -p "$ART"

echo "firmware: 14.23 (reported; record the full build string from the console)"
echo "host: $(uname -a)"
echo "date: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo

if [[ $# -ne 1 ]]; then
  echo "usage: $0 /path/to/PS5UPDATE.PUP" >&2
  echo "no file hashed; capture the console version string first." >&2
  exit 2
fi

PUP="$1"
if [[ ! -f "$PUP" ]]; then
  echo "not a file: $PUP" >&2
  exit 2
fi

{
  echo "file: $PUP"
  echo "bytes: $(stat -c '%s' "$PUP")"
  echo "mtime_utc: $(date -u -r "$PUP" +%Y-%m-%dT%H:%M:%SZ)"
  echo "sha256: $(sha256sum "$PUP" | awk '{print $1}')"
  echo "---"
} | tee -a "$ART/pup-hash.txt"   # append: the two downloads must both be kept

echo
echo "recorded in $ART/pup-hash.txt"
echo "do not commit the PUP itself; commit only the hash and metadata."

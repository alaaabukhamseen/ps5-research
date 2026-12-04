#!/usr/bin/env bash
# EXP-0002: read-only triage of two independently downloaded official PUPs.
# Never downloads, decrypts, extracts, modifies, or contacts a console.
#
# Usage: ./repro.sh /path/to/download1/PS5UPDATE.PUP /path/to/download2/PS5UPDATE.PUP
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ART="$ROOT/experiments/EXP-0002-pup-container-triage/artifacts"
INV="$ROOT/tools/inventory.py"

echo "date_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "host: $(uname -srm)"
echo "python: $(python3 --version 2>&1)"
echo

if [[ $# -ne 2 ]]; then
  echo "usage: $0 DOWNLOAD1.PUP DOWNLOAD2.PUP" >&2
  echo "two independent official downloads are required (see README Controls)." >&2
  exit 2
fi

mkdir -p "$ART"
for i in 1 2; do
  f="${!i}"
  [[ -f "$f" ]] || { echo "not a file: $f" >&2; exit 2; }
  python3 "$INV" inventory "$f" --out "$ART/pup-download-$i.json" \
    --label "official PUP, download $i" --source-id sony-ps5-updates \
    --acquired-via "recorded by operator in README" --claimed-version 14.23
done

python3 - "$ART/pup-download-1.json" "$ART/pup-download-2.json" <<'EOF'
import json, sys
a, b = (json.load(open(p))["entries"][0] for p in sys.argv[1:])
if a["sha256"] != b["sha256"]:
    sys.exit("STOP: downloads differ; the download is unreliable (see README Controls)")
e = a["entropy"]
share = e["high_entropy_blocks"] / e["blocks"] if e["blocks"] else 0.0
print(f"sha256: {a['sha256']}\nsize: {a['size']}\nformat: {a['format']}")
print(f"blocks: {e['blocks']}  high_entropy_blocks: {e['high_entropy_blocks']}  share: {share:.4f}")
EOF
sha256sum "$ART"/pup-download-*.json
echo "manifests are in $ART (git-ignored); copy them to data/manifests/ to commit hashes."

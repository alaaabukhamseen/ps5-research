#!/usr/bin/env bash
# Audit the host toolchain and write a report to data/env-report.txt.
set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/data/env-report.txt"
mkdir -p "$ROOT/data"

REQUIRED=(git python3 gcc g++ make gdb objdump readelf strings file xxd hexdump unzip qemu-system-x86_64 openssl sha256sum jq curl wget)
OPTIONAL=(pip3 cmake binwalk foremost scalpel 7z cabextract ghidra rizin radare2 r2 cutter afl-fuzz docker podman git-lfs sqlite3 tree)

{
  echo "# PS5 research environment report"
  echo
  echo "- generated: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "- host: $(uname -srm)"
  echo "- distro: $(. /etc/os-release 2>/dev/null && echo "$PRETTY_NAME")"
  echo "- cpu cores: $(nproc)"
  echo "- memory: $(free -h | awk '/^Mem:/ {print $2}')"
  echo "- disk (/): $(df -h / | awk 'NR==2 {print $4" free of "$2}')"
  echo
  echo "## Required tools"
  echo
  echo "| Tool | Status | Path |"
  echo "|---|---|---|"
  for t in "${REQUIRED[@]}"; do
    if command -v "$t" >/dev/null 2>&1; then
      printf '| %s | present | %s |\n' "$t" "$(command -v "$t")"
    else
      printf '| %s | **MISSING** | - |\n' "$t"
    fi
  done
  echo
  echo "## Optional / recommended tools"
  echo
  echo "| Tool | Status | Path |"
  echo "|---|---|---|"
  for t in "${OPTIONAL[@]}"; do
    if command -v "$t" >/dev/null 2>&1; then
      printf '| %s | present | %s |\n' "$t" "$(command -v "$t")"
    else
      printf '| %s | missing | - |\n' "$t"
    fi
  done
  echo
  echo "## Python"
  echo
  echo '```'
  python3 --version 2>&1
  python3 -c 'import sqlite3, json, hashlib, urllib.request; print("stdlib: sqlite3/json/hashlib/urllib OK")' 2>&1
  echo '```'
} > "$OUT"

echo "wrote $OUT"

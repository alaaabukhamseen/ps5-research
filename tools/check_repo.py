#!/usr/bin/env python3
"""Repository consistency checks. Standard library only.

Checks:
  - required files exist
  - sources.json is valid JSON, ids are unique, grades are valid, URLs are http(s)
  - CSV files have a consistent column count
  - Python files compile
  - shell scripts pass `bash -n`
"""
import csv
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GRADES = set("ABCDU")

REQUIRED = [
    "README.md",
    "SCOPE.md",
    "ETHICS.md",
    "Makefile",
    "db/schema.sql",
    "sources/sources.json",
    "data/firmware-matrix.csv",
    "data/exploit-coverage.csv",
    "docs/methodology/evidence-grading.md",
    "docs/architecture/security-architecture.md",
    "docs/device-profile.md",
    "docs/audit/2026-12-04-project-audit.md",
    "docs/research/lead-verification-2026-12-04.md",
    "docs/research/baseline-2026-12-04.md",
    "reports/device-baseline.md",
    "reports/evidence-corrections.md",
    "tools/firmware_db.py",
    "tools/verify_sources.py",
]

CSVS = [
    "data/firmware-matrix.csv",
    "data/exploit-coverage.csv",
]


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")

    sources_path = ROOT / "sources" / "sources.json"
    try:
        data = json.loads(sources_path.read_text())
    except Exception as exc:  # noqa: BLE001 - report, do not crash
        errors.append(f"sources.json is not valid JSON: {exc}")
        data = {"sources": []}

    seen: set[str] = set()
    for src in data.get("sources", []):
        sid = src.get("id")
        if not sid:
            errors.append("source with no id")
            continue
        if sid in seen:
            errors.append(f"duplicate source id: {sid}")
        seen.add(sid)
        if src.get("evidence_grade") not in GRADES:
            errors.append(f"{sid}: invalid evidence_grade {src.get('evidence_grade')!r}")
        url = src.get("url")
        if url is not None and not str(url).startswith(("http://", "https://")):
            errors.append(f"{sid}: url is not http(s): {url!r}")

    for rel in CSVS:
        path = ROOT / rel
        if not path.exists():
            continue
        rows = list(csv.reader(path.read_text().splitlines()))
        if not rows:
            errors.append(f"{rel}: empty")
            continue
        width = len(rows[0])
        for lineno, row in enumerate(rows, 1):
            if len(row) != width:
                errors.append(
                    f"{rel}:{lineno}: {len(row)} columns, expected {width}"
                )

    classifications_path = ROOT / "sources" / "classifications.json"
    try:
        cdata = json.loads(classifications_path.read_text())
    except Exception as exc:  # noqa: BLE001 - report, do not crash
        errors.append(f"classifications.json is not valid JSON: {exc}")
        cdata = {"sources": []}

    claim_classes = {
        "confirmed_false_claim",
        "outside_published_support_range",
        "patched_per_documented_evidence",
        "unverified",
        "unknown",
        "confirmed_identity_only",
    }
    for entry in cdata.get("sources", []):
        sid = entry.get("id")
        if not sid:
            errors.append("classification entry with no id")
        elif sid not in seen:
            errors.append(f"classification id not in sources.json: {sid}")
        if entry.get("claim_class") not in claim_classes:
            errors.append(
                f"{sid}: invalid claim_class {entry.get('claim_class')!r}"
            )
        history = entry.get("history")
        if not isinstance(history, list) or not history:
            errors.append(f"{sid}: classification history is missing or empty")

    for py in sorted((ROOT / "tools").glob("*.py")):
        try:
            compile(py.read_text(), str(py), "exec")
        except SyntaxError as exc:
            errors.append(f"{py.relative_to(ROOT)}: syntax error: {exc}")

    shell_scripts = list((ROOT / "tools").glob("*.sh"))
    shell_scripts += list((ROOT / "experiments").glob("*/repro.sh"))
    for sh in sorted(shell_scripts):
        proc = subprocess.run(
            ["bash", "-n", str(sh)], capture_output=True, text=True, check=False
        )
        if proc.returncode != 0:
            errors.append(f"{sh.relative_to(ROOT)}: bash -n failed: {proc.stderr.strip()}")

    if errors:
        print("CHECK FAILED")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        "CHECK OK: "
        f"{len(REQUIRED)} required files, "
        f"{len(seen)} sources, "
        f"{len(CSVS)} CSV files, "
        f"{len(list((ROOT / 'tools').glob('*.py')))} Python tools, "
        f"{len(shell_scripts)} shell scripts"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

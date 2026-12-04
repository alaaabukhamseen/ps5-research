#!/usr/bin/env python3
"""Repository consistency checks. Standard library only.

Checks:
  - required files exist
  - sources.json is valid JSON, ids are unique, grades are valid, URLs are http(s)
  - CSV files have a consistent column count
  - Python files compile
  - shell scripts pass `bash -n`
  - the append-only correction history parses
  - source ids cited in Phase 5 architecture docs are registered
  - database invariants (if db/ps5_research.db is built): integrity, foreign keys,
    source ids match sources.json, 14.23 stays unverified, rumor stays out of the ledger
"""
import csv
import json
import pathlib
import re
import sqlite3
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import consistency  # noqa: E402  (tools/consistency.py)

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
    "reports/phase4-validation-2026-12-04.md",
    "docs/architecture/README.md",
    "docs/architecture/update-architecture.md",
    "docs/architecture/devkit-testkit.md",
    "sources/history/corrections-2026-12-04.jsonl",
    "tools/firmware_db.py",
    "tools/verify_sources.py",
    "tools/inventory.py",
    "tests/test_inventory.py",
    "docs/methodology/firmware-inventory.md",
    "docs/methodology/quality-gates.md",
    "tools/consistency.py",
    "tools/dashboard.py",
    "tests/test_consistency.py",
    "tests/test_firmware_db.py",
    "reports/dashboard.md",
]

CSVS = [
    "data/firmware-matrix.csv",
    "data/exploit-coverage.csv",
]


HISTORY = "sources/history/corrections-2026-12-04.jsonl"
# Docs whose `backticked-hyphenated-ids` must all be registered source ids.
SOURCE_ID_DOCS = [
    "docs/architecture/README.md",
    "docs/architecture/update-architecture.md",
    "docs/architecture/devkit-testkit.md",
]
RUMOR_SOURCE = "mansour-1423-demo"


def check_history() -> list[str]:
    """The append-only correction history must parse and keep its core fields."""
    errs: list[str] = []
    path = ROOT / HISTORY
    if not path.exists():
        return [f"missing history file: {HISTORY}"]
    for lineno, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as exc:
            errs.append(f"{HISTORY}:{lineno}: invalid JSON: {exc}")
            continue
        for key in ("record_type", "recorded_at", "object"):
            if key not in rec:
                errs.append(f"{HISTORY}:{lineno}: missing {key!r}")
    return errs


def check_doc_source_ids(known: set[str]) -> list[str]:
    errs: list[str] = []
    pattern = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`")
    for rel in SOURCE_ID_DOCS:
        path = ROOT / rel
        if not path.exists():
            continue  # reported as a missing required file
        for sid in sorted(set(pattern.findall(path.read_text()))):
            if sid not in known:
                errs.append(f"{rel}: unregistered source id `{sid}`")
    return errs


def check_database(known: set[str]) -> list[str]:
    """Invariants on db/ps5_research.db, if it has been built (it is gitignored)."""
    db = ROOT / "db" / "ps5_research.db"
    if not db.exists() or db.stat().st_size == 0:
        return []
    errs: list[str] = []
    con = sqlite3.connect(db)
    try:
        if con.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            errs.append("db: integrity_check failed")
        if con.execute("PRAGMA foreign_key_check").fetchall():
            errs.append("db: foreign_key_check reported violations")
        db_ids = {r[0] for r in con.execute("SELECT id FROM source")}
        if db_ids != known:
            errs.append(
                "db: source ids differ from sources.json "
                f"(json-only {sorted(known - db_ids)}, db-only {sorted(db_ids - known)}); "
                "run `make db`"
            )
        row = con.execute(
            "SELECT verification_status FROM firmware WHERE version_label='14.23'"
        ).fetchone()
        if row is None or row[0] != "unverified":
            errs.append(f"db: firmware 14.23 must stay 'unverified' (found {row})")
        if con.execute(
            "SELECT COUNT(*) FROM vulnerability_source WHERE source_id=?", (RUMOR_SOURCE,)
        ).fetchone()[0]:
            errs.append("db: the 14.23 WebKit demo rumor is linked to the vulnerability ledger")
        if con.execute(
            "SELECT COUNT(*) FROM vulnerability WHERE title LIKE '%demo claim%'"
        ).fetchone()[0]:
            errs.append("db: a rumor row is present in the vulnerability table")
    finally:
        con.close()
    return errs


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

    errors += check_history()
    errors += check_doc_source_ids(seen)
    errors += check_database(seen)
    errors += consistency.run_all(data.get("sources", []), seen)

    for py in sorted((ROOT / "tools").glob("*.py")) + sorted((ROOT / "tests").glob("*.py")):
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

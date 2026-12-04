"""Cross-file research-quality checks (Phase 7). Standard library only.

Each function returns a list of error strings; an empty list means the invariant
holds. `tools/check_repo.py` runs them all as part of `make check`.
"""
from __future__ import annotations

import csv
import json
import pathlib
import re
import sqlite3
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
GRADE_ORDER = "ABCDU"  # strongest first; U = unknown is always allowed

# Highest grade a source of each type may carry (docs/methodology/evidence-grading.md).
GRADE_CEILING = {
    "vendor": "A",
    "standard": "A",
    "researcher": "B",
    "tool": "B",
    "community": "C",
    "tertiary": "C",
    "social": "D",
    "video": "D",
    "owner_observation": "D",
}

LEDGER_STATUS = re.compile(r"^\|\s*Firmware 14\.23 status\s*\|\s*\**`?([a-z_]+)`?\**", re.M)
LEDGER_GRADE = re.compile(r"^\|\s*Evidence grade\s*\|\s*([ABCDU])\b", re.M)
LEDGER_TITLE = re.compile(r"^# PS5-VULN-\d{4} — (.+)$", re.M)

CENTRAL_LEAD = "Firmware 14.23 has a verified public entry point"
DOC_PATH = re.compile(
    r"`((?:docs|sources|tools|data|experiments|reports|vuln-ledger|db|tests)/[^`\s]*)`"
    r"|\]\(((?!https?:|mailto:)[^)\s#]+)"
)


def _grade_ok(grade: str, ceiling: str) -> bool:
    return grade == "U" or GRADE_ORDER.index(grade) >= GRADE_ORDER.index(ceiling)


def check_grade_ceilings(sources: list[dict]) -> list[str]:
    errs = []
    for s in sources:
        stype, grade = s.get("source_type"), s.get("evidence_grade")
        if stype not in GRADE_CEILING:
            errs.append(f"source {s.get('id')}: unknown source_type {stype!r}")
        elif grade in set(GRADE_ORDER) and not _grade_ok(grade, GRADE_CEILING[stype]):
            errs.append(
                f"source {s.get('id')}: grade {grade} exceeds the ceiling "
                f"{GRADE_CEILING[stype]} for source_type {stype!r}"
            )
    return errs


def check_csv_source_ids(known: set[str], root: pathlib.Path = ROOT) -> list[str]:
    errs = []
    for rel, col in (("data/exploit-coverage.csv", "source_id"),
                     ("data/firmware-matrix.csv", "source_ids")):
        path = root / rel
        if not path.exists():
            continue
        for lineno, row in enumerate(csv.DictReader(path.read_text().splitlines()), 2):
            for sid in filter(None, (x.strip() for x in re.split(r"[;,]", row.get(col) or ""))):
                if sid not in known:
                    errs.append(f"{rel}:{lineno}: unregistered source id {sid!r}")
    return errs


def parse_ledger(root: pathlib.Path = ROOT) -> dict[int, dict]:
    """Map ledger number N (PS5-VULN-000N, == vulnerability.id) -> parsed fields."""
    out = {}
    for md in sorted((root / "vuln-ledger").glob("PS5-VULN-*.md")):
        num = int(re.match(r"PS5-VULN-(\d{4})", md.name).group(1))
        text = md.read_text()
        title, status, grade = LEDGER_TITLE.search(text), LEDGER_STATUS.search(text), LEDGER_GRADE.search(text)
        out[num] = {
            "file": md.relative_to(root).as_posix(),
            "title": title.group(1) if title else None,
            "status": status.group(1) if status else None,
            "grade": grade.group(1) if grade else None,
        }
    return out


def _norm(title: str | None) -> str:
    return re.sub(r"\s+", " ", (title or "").replace("`", "")).strip().lower()


def ledger_title_drift(con: sqlite3.Connection, root: pathlib.Path = ROOT) -> list[str]:
    """Informational: ledger headings that are worded differently from DB titles."""
    ledger = parse_ledger(root)
    return [f"{ledger[i]['file']}: heading {ledger[i]['title']!r} vs DB title {t!r}"
            for i, t in con.execute("SELECT id, title FROM vulnerability")
            if i in ledger and _norm(ledger[i]["title"]) != _norm(t)]


def check_ledger_vs_db(con: sqlite3.Connection, root: pathlib.Path = ROOT) -> list[str]:
    """Substantive fields must agree; ledger file N pairs with vulnerability.id N."""
    errs = []
    ledger = parse_ledger(root)
    db = {i: (s, g) for i, s, g in
          con.execute("SELECT id, firmware_14_23, evidence_grade FROM vulnerability")}
    for n in sorted(set(ledger) - set(db)):
        errs.append(f"{ledger[n]['file']}: no vulnerability row with id {n}")
    for n in sorted(set(db) - set(ledger)):
        errs.append(f"DB vulnerability id {n} has no vuln-ledger/PS5-VULN-{n:04d}-*.md file")
    for n in sorted(set(ledger) & set(db)):
        entry, (status, grade) = ledger[n], db[n]
        if entry["status"] != status:
            errs.append(f"{entry['file']}: 14.23 status {entry['status']!r} != DB {status!r}")
        if entry["grade"] != grade:
            errs.append(f"{entry['file']}: evidence grade {entry['grade']!r} != DB {grade!r}")
    return errs


def check_firmware_matrix_vs_db(con: sqlite3.Connection, root: pathlib.Path = ROOT) -> list[str]:
    path = root / "data/firmware-matrix.csv"
    if not path.exists():
        return []
    errs = []
    rows = {r["version_label"]: r for r in csv.DictReader(path.read_text().splitlines())}
    for label, model, status in con.execute(
            "SELECT version_label, model, verification_status FROM firmware"):
        row = rows.get(label)
        if row is None:
            errs.append(f"firmware {label} is in the DB but not in data/firmware-matrix.csv")
            continue
        if row["verification_status"] != status:
            errs.append(f"firmware {label}: CSV status {row['verification_status']!r} != DB {status!r}")
        if (row["model"] or None) != model:
            errs.append(f"firmware {label}: CSV model {row['model']!r} != DB {model!r}")
    return errs


def check_central_conclusion(con: sqlite3.Connection) -> list[str]:
    """Guard: 14.23 stays UNKNOWN / NOT VERIFIED until evidence deliberately changes it."""
    row = con.execute("SELECT status, confidence FROM lead WHERE title=?", (CENTRAL_LEAD,)).fetchone()
    if row is None:
        return [f"lead {CENTRAL_LEAD!r} is missing"]
    if row[0] in ("supported", "refuted"):
        return [f"lead {CENTRAL_LEAD!r} is {row[0]!r}: changing the 14.23 verdict needs new "
                "reproducible evidence, a history record, and an update to this check"]
    return []


def check_experiments(con: sqlite3.Connection | None, root: pathlib.Path = ROOT) -> list[str]:
    errs = []
    dirs = sorted(p for p in (root / "experiments").glob("EXP-*") if p.is_dir())
    for d in dirs:
        for need in ("README.md", "repro.sh"):
            if not (d / need).exists():
                errs.append(f"{d.relative_to(root).as_posix()}: missing {need}")
    if con is not None:
        names = {d.name for d in dirs if not d.name.startswith("EXP-0000")}
        slugs = {r[0] for r in con.execute("SELECT slug FROM experiment")}
        for s in sorted(slugs - names):
            errs.append(f"DB experiment {s!r} has no experiments/ directory")
        for n in sorted(names - slugs):
            errs.append(f"experiments/{n} has no DB experiment row (add it to the seed)")
    return errs


def _ignored(rel: str, root: pathlib.Path) -> bool:
    proc = subprocess.run(["git", "-C", str(root), "check-ignore", "-q", rel],
                          capture_output=True, check=False)
    return proc.returncode == 0


def check_doc_links(root: pathlib.Path = ROOT) -> list[str]:
    """Repo paths named in Markdown must exist (placeholders and git-ignored paths excepted)."""
    errs = []
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        for m in DOC_PATH.finditer(md.read_text()):
            ref = m.group(1) or m.group(2)
            if any(c in ref for c in "<>*{}…") or "XXXX" in ref:
                continue  # template placeholder or glob
            if (root / ref).exists() or (md.parent / ref).exists():
                continue
            if _ignored(ref, root):
                continue  # documented, deliberately untracked location
            errs.append(f"{md.relative_to(root).as_posix()}: broken path reference {ref!r}")
    return errs


def run_all(sources: list[dict], known: set[str], root: pathlib.Path = ROOT) -> list[str]:
    errs = check_grade_ceilings(sources) + check_csv_source_ids(known, root) + check_doc_links(root)
    db = root / "db" / "ps5_research.db"
    if db.exists() and db.stat().st_size:
        con = sqlite3.connect(db)
        try:
            errs += check_ledger_vs_db(con, root)
            errs += check_firmware_matrix_vs_db(con, root)
            errs += check_central_conclusion(con)
            errs += check_experiments(con, root)
        finally:
            con.close()
    else:
        errs += check_experiments(None, root)
    return errs


def load_sources(root: pathlib.Path = ROOT) -> list[dict]:
    return json.loads((root / "sources/sources.json").read_text()).get("sources", [])

#!/usr/bin/env python3
"""Generate the research status dashboard (reports/dashboard.md). Stdlib only.

Everything is derived from the database, the source registry, the verification
log, and the architecture docs. Nothing is typed in by hand, so the dashboard
cannot drift from the data it summarises.

Usage: python3 tools/dashboard.py [--out reports/dashboard.md]
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import pathlib
import re
import sqlite3
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import consistency  # noqa: E402

ROOT = consistency.ROOT
DB = ROOT / "db" / "ps5_research.db"


def verdict(con: sqlite3.Connection) -> str:
    fw = con.execute("SELECT verification_status FROM firmware WHERE version_label='14.23'").fetchone()
    lead = con.execute("SELECT status FROM lead WHERE title=?", (consistency.CENTRAL_LEAD,)).fetchone()
    if fw and fw[0] == "unverified" and lead and lead[0] not in ("supported", "refuted"):
        return "UNKNOWN / NOT VERIFIED"
    return f"CHANGED — firmware={fw[0] if fw else None}, central lead={lead[0] if lead else None}; review evidence"


def table(header: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join("" if c is None else str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return out


def source_health(sources: list[dict]) -> tuple[list[str], dict]:
    status_path = ROOT / "sources/verification-status.json"
    log_path = ROOT / "sources/verification-log.jsonl"
    status = json.loads(status_path.read_text()) if status_path.exists() else {}
    hashes: dict[str, set] = collections.defaultdict(set)
    if log_path.exists():
        for line in log_path.read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                if rec.get("sha256"):
                    hashes[rec["source_id"]].add(rec["sha256"])
    ok = [s["id"] for s in sources if status.get(s["id"], {}).get("ok")]
    failed = [(s["id"], status[s["id"]].get("http_status") or status[s["id"]].get("error"))
              for s in sources if s["id"] in status and not status[s["id"]].get("ok")]
    never = [s["id"] for s in sources if s["id"] not in status]
    no_url = [i for i in never if not next(s for s in sources if s["id"] == i).get("url")]
    unchecked = [i for i in never if i not in no_url]
    checked = sorted(v.get("checked_at") for v in status.values() if v.get("checked_at"))
    drift = sorted(sid for sid, hs in hashes.items() if len(hs) > 1)
    lines = [
        f"- Reachable at last check: **{len(ok)}/{len(sources) - len(never)}** sources with a URL"
        + (f" (checked {checked[0]} … {checked[-1]})" if checked else ""),
        f"- Failed at last check: {', '.join(f'`{i}` ({e})' for i, e in failed) or 'none'}",
        f"- No URL to fetch: {', '.join(f'`{i}`' for i in no_url) or 'none'}",
        f"- Has a URL but never fetched (run `make verify`): "
        f"{', '.join(f'`{i}`' for i in unchecked) or 'none'}",
        f"- Content changed between fetches: {len(drift)} source(s). Dynamic pages change "
        "routinely; a change is a prompt to re-read, not evidence of anything.",
        "- An HTTP 200 proves retrieval, not truth.",
    ]
    return lines, {"ok": len(ok), "failed": len(failed), "never": len(never)}


def hypotheses() -> list[list]:
    rows = []
    for md in sorted((ROOT / "docs/architecture").glob("*.md")):
        ids = sorted(set(re.findall(r"\bH-[A-Z0-9.]+-?\d+\b", md.read_text())))
        if ids:
            rows.append([f"`{md.relative_to(ROOT).as_posix()}`", len(ids)])
    return rows


def build(con: sqlite3.Connection) -> str:
    sources = consistency.load_sources()
    known = {s["id"] for s in sources}
    gate_errors = consistency.run_all(sources, known)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    out = [
        "# Research status dashboard",
        "",
        f"_Generated {now} by `tools/dashboard.py` from the database and registry. "
        "Do not edit by hand; run `make dashboard`._",
        "",
        f"## Firmware 14.23 verdict: **{verdict(con)}**",
        "",
        "Absence of a published exploit is not evidence of immunity. The verdict changes only "
        "with new, reproducible evidence (`tools/consistency.py: check_central_conclusion`).",
        "",
        "## Target",
        "",
    ]
    out += table(["Version", "Model", "Build string", "Hardware rev", "Status", "Source"],
                 [list(r) for r in con.execute(
                     "SELECT version_label, model, COALESCE(full_build_string,'not captured'), "
                     "COALESCE(hardware_revision,'not captured'), verification_status, source_id "
                     "FROM firmware")])
    counts = {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
              for t in ("source", "lead", "vulnerability", "experiment")}
    out += ["", "## Counts", ""]
    out += table(["Sources", "Leads", "Ledger entries", "Experiments", "Quality-gate errors"],
                 [[counts["source"], counts["lead"], counts["vulnerability"], counts["experiment"],
                   len(gate_errors)]])

    out += ["", "## Evidence grades of sources", ""]
    grid = collections.Counter((s["source_type"], s["evidence_grade"]) for s in sources)
    types = sorted({t for t, _ in grid})
    out += table(["Type"] + list("ABCDU") + ["Ceiling"],
                 [[t] + [grid.get((t, g), "") for g in "ABCDU"] + [consistency.GRADE_CEILING.get(t)]
                  for t in types])

    out += ["", "## Source verification", ""]
    health, _ = source_health(sources)
    out += health

    out += ["", "## Leads (pointers, not vulnerabilities)", ""]
    out += ["Sources: **bold** = primary; (s) supports, (c) context, (x) contradicts.", ""]
    mark = {"primary": "**{}**", "supports": "{} (s)", "context": "{} (c)", "contradicts": "{} (x)"}
    links: dict[int, list[str]] = collections.defaultdict(list)
    for lid, sid, role in con.execute(
            "SELECT lead_id, source_id, role FROM lead_source "
            "ORDER BY lead_id, CASE role WHEN 'primary' THEN 0 ELSE 1 END, source_id"):
        links[lid].append(mark[role].format(sid))
    out += table(["ID", "Title", "Type", "Grade", "Status", "Sources"],
                 [list(r) + [", ".join(links.get(r[0], [])) or "none"] for r in con.execute(
                     "SELECT id, title, lead_type, confidence, status FROM lead ORDER BY id")])

    out += ["", "## Vulnerability ledger", "",
            "`not_affected` means outside the discloser's stated range or patch "
            "(`vuln-ledger/README.md`). It is **not** a safety verdict. No entry has been "
            "reproduced by this project.", ""]
    out += table(["ID", "Title", "Affected (as stated)", "14.23", "Grade", "Status"],
                 [[f"PS5-VULN-{r[0]:04d}"] + list(r[1:]) for r in con.execute(
                     "SELECT id, title, affected_versions, firmware_14_23, evidence_grade, status "
                     "FROM vulnerability ORDER BY id")])

    out += ["", "## Experiments", ""]
    out += table(["Slug", "Status", "Result"],
                 [[r[0], r[1], r[2] or "pending"] for r in con.execute(
                     "SELECT slug, status, result FROM experiment ORDER BY slug")])

    out += ["", "## Open hypotheses in architecture docs", ""]
    out += table(["Document", "Distinct H- ids"], hypotheses())

    out += ["", "## Informational findings (do not fail the gate)", ""]
    info = consistency.ledger_title_drift(con)
    out += [f"- {i}" for i in info] or ["- none"]
    if gate_errors:
        out += ["", "## Quality-gate errors", ""] + [f"- {e}" for e in gate_errors]
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "reports" / "dashboard.md"))
    args = ap.parse_args()
    if not DB.exists() or DB.stat().st_size == 0:
        print("database not built; run `make db` first", file=sys.stderr)
        return 2
    con = sqlite3.connect(DB)
    try:
        text = build(con)
    finally:
        con.close()
    pathlib.Path(args.out).write_text(text)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""SQLite research database for PS5 firmware, components, and findings.

Subcommands:
  init        create the database from db/schema.sql
  seed        load sources.json, the 14.23 firmware row, components, and leads
  add-vuln        insert a vulnerability (requires a primary disclosure)
  add-lead        insert an explicitly unverified lead
  update-lead     correct a lead in place
  add-exp         insert an experiment record
  update-firmware record measured or owner-reported target facts
  list            list firmware / vulns / leads / sources / experiments
  report          print a Markdown status report
"""
import argparse
import csv
import datetime
import json
import pathlib
import sqlite3
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB = ROOT / "db" / "ps5_research.db"
SCHEMA = ROOT / "db" / "schema.sql"
SOURCES = ROOT / "sources" / "sources.json"
COVERAGE = ROOT / "data" / "exploit-coverage.csv"


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def connect() -> sqlite3.Connection:
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def _columns(con: sqlite3.Connection, table: str) -> set[str]:
    return {r["name"] for r in con.execute(f"PRAGMA table_info({table})")}


def ensure_schema(con: sqlite3.Connection) -> None:
    """Add columns and tables introduced after the first schema revision."""
    if "model" not in _columns(con, "firmware"):
        con.execute("ALTER TABLE firmware ADD COLUMN model TEXT")
        con.commit()
    con.executescript(SCHEMA.read_text())  # CREATE ... IF NOT EXISTS: adds new tables only


def require_db(con: sqlite3.Connection) -> None:
    row = con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='firmware'"
    ).fetchone()
    if not row:
        sys.exit("database not initialized; run: python3 tools/firmware_db.py init")
    ensure_schema(con)


def cmd_init(_args) -> None:
    con = connect()
    con.executescript(SCHEMA.read_text())
    con.commit()
    print(f"initialized {DB.relative_to(ROOT)}")


def cmd_seed(_args) -> None:
    con = connect()
    require_db(con)

    data = json.loads(SOURCES.read_text())
    for s in data.get("sources", []):
        con.execute(
            """INSERT INTO source
                 (id, title, url, publisher, source_type, evidence_grade, notes)
               VALUES (?,?,?,?,?,?,?)
               ON CONFLICT(id) DO UPDATE SET
                 title=excluded.title, url=excluded.url, publisher=excluded.publisher,
                 source_type=excluded.source_type, evidence_grade=excluded.evidence_grade,
                 notes=excluded.notes""",
            (
                s["id"], s["title"], s.get("url"), s.get("publisher"),
                s.get("source_type"), s.get("evidence_grade", "U"), s.get("notes"),
            ),
        )

    con.execute(
        """INSERT OR IGNORE INTO firmware
             (version_label, model, verification_status, source_id, notes)
           VALUES (?,?,?,?,?)""",
        (
            "14.23", "CFI-1216A", "unverified", "owner-observation-2026-12-04",
            "Owner-reported 2026-12-04: Sony PS5 CFI-1216A Disc Edition, firmware label "
            "14.23. Owner-confirmed only; not independently verified. Full build string, "
            "release date, die/board revision, kernel/hypervisor versions, and PUP hash not "
            "captured. No exploit research performed.",
        ),
    )

    components = [
        ("boot_rom", "loader", "Immutable first-stage boot code."),
        ("hypervisor", "hypervisor", "Privileged layer beneath the OS."),
        ("orbis_kernel", "kernel", "Orbis OS kernel."),
        ("webkit", "userland", "Browser engine."),
        ("bd_j", "userland", "Blu-ray Disc Java runtime."),
        ("gpu_driver", "driver", "GPU command submission and memory management."),
        ("io_driver", "driver", "USB/Bluetooth/HDMI/M.2 device drivers."),
        ("update_verifier", "crypto", "Firmware/package signature verification."),
        ("secure_processor", "crypto", "Auxiliary security processor, if present."),
        ("psn_client", "userland", "Network and account services."),
    ]
    for name, kind, desc in components:
        con.execute(
            "INSERT OR IGNORE INTO component (name, kind, description) VALUES (?,?,?)",
            (name, kind, desc),
        )

    leads = [
        (
            "Orbis OS is FreeBSD-derived",
            "Sony's Orbis OS is widely analyzed as a FreeBSD lineage; exact base version unknown. "
            "The Sony PS5 OSS notice retrieved 2026-12-04 lists WebKit/FFmpeg but not FreeBSD.",
            "hypothesis", "C", "investigating", "wikipedia-ps5",
            "Confirm from binaries or a primary disclosure before treating as fact.",
        ),
        (
            "Hypervisor mediates privileged operations",
            "Byepervisor documents CR/MSR interception, VMCB state, NPT, GMET, and hypervisor "
            "isolation from 3.00. This is a credible discloser statement, not vendor documentation.",
            "hypothesis", "B", "supported", "hardwear-byepervisor",
            "Determine the exact 14.23 hypervisor configuration by differential analysis.",
        ),
        (
            "ps5-payload-dev provides post-exploitation tooling",
            "Open-source SDK, ELF loader, and servers exist for consoles that already have an entry point.",
            "public_artifact", "B", "supported", "ps5-payload-dev",
            "Not an entry point. Useful for studying ABI/syscalls after access exists.",
        ),
        (
            "PPPwn is a PS4 exploit, not PS5",
            "PPPwn is a PS4-only PPPoE RCE for firmware 7.00-11.00. The specific claim that "
            "PPPwn is a PS5 or 14.23 entry point is a confirmed false claim; the "
            "negative-attribution statement remains supported.",
            "public_artifact", "B", "supported", "theofficialflow-pppwn",
            "Confirmed false claim applies only to the cross-generation attribution, not to "
            "14.23 safety. The artifact itself is PS4-only.",
        ),
        (
            "BD-J sandbox escape research on PS5",
            "BD-JB5 is a public PS5 BD-J sandbox escape supporting firmware up to and including "
            "13.42. At 13.60 and higher it requires an already-jailbroken console to run "
            "bdj_unpatch.elf. BD-JB-Relapse loads the Relapse kernel exploit through it, with "
            "offsets for 7.00-13.60.",
            "public_artifact", "B", "supported", "bdj-jb5",
            "Outside published support range: 14.23 is above the stated 13.42 ceiling and above "
            "the 13.60+ existing-jailbreak boundary. This is not proof that 14.23 is patched or "
            "immune.",
        ),
        (
            "WebKit userland chains on PS5",
            "Galberik is a public userland-only WebKit CSSFontFace UAF chain. Its README claims "
            "support for 13.60-14.10, credits device testing at 14.00/14.10 to named "
            "contributors, and states 14.20+ is patched upstream and unsupported. This project "
            "has not independently reproduced it.",
            "public_artifact", "B", "supported", "galberik-userland",
            "Patched per documented evidence: the discloser states 14.20+ is patched/unsupported. "
            "That is a literature claim, not an independent 14.23 test. No kernel exploit, "
            "privilege escalation, or ELF loader.",
        ),
        (
            "Boot ROM is immutable and anchors trust",
            "General console design assumption; PS5 implementation is not vendor-published. "
            "Reported BootROM key leak (2025-12/2026-01) complicates the model but is not a 14.23 entry.",
            "hypothesis", "C", "investigating", None,
            "Needs a primary source or a reproducible observation; do not store key material.",
        ),
        (
            "Firmware 14.23 has a verified public entry point",
            "Null hypothesis: no verified public chain is confirmed for 14.23. Every retrieved "
            "public chain stops before 14.23. This is not proof of safety.",
            "research_question", "U", "investigating", None,
            "No single source answers this question, so none is cited. The status derives "
            "from data/exploit-coverage.csv: every retrieved public chain states a range that "
            "ends before 14.23. Test empirically; do not assume vulnerable or safe.",
        ),
        (
            "Target unit is CFI-1216A (Disc Edition) on firmware 14.23",
            "Owner reports a Sony PS5 CFI-1216A Disc Edition running firmware 14.23 on "
            "2026-12-04. First-hand observation, not independently verified by this project. "
            "The model number identifies a retail configuration, not a die revision.",
            "observation", "D", "investigating", "owner-observation-2026-12-04",
            "Promote only when EXP-0001 captures the on-console build string and the official "
            "PUP hash. Do not infer vulnerability status from the model number.",
        ),
        (
            "Relapse covers PS5 firmware up to 13.6",
            "Primary Relapse repository supports PS5 firmware 7.00 through 13.60; Ars Technica "
            "(published 2026-09-30) reports the release and support up to 13.6, and says 14.00 "
            "patched the public path. The BD-J port states 13.42.",
            "public_artifact", "B", "supported", "relapse-ntfargo",
            "Outside published support range: 14.23 is beyond 7.00-13.60. The 14.00 patch report "
            "is secondary and does not establish 14.23 status. Last push 2026-09-30; repository "
            "archived.",
        ),
        (
            "Byepervisor-Reborn covers firmware 6.xx-13.60",
            "S3-resume startup_mp/NPT hypervisor exploit supporting firmware 6.xx-13.60; fully "
            "supported 13.60/13.20, 13.00 untested. README says 14.00 could work with "
            "modifications that are not provided.",
            "public_artifact", "B", "supported", "byepervisor-reborn",
            "Outside published support range: 14.23 is beyond the stated 6.xx-13.60 range. The "
            "underlying bug's survival on 14.23 is unknown. Not a consumer jailbreak.",
        ),
        (
            "Prolapse failed on 14.00/14.10 hardware",
            "Notebookcheck quotes Jose Coixao saying the private aio_multi_delete attempt did not "
            "cause memory corruption on 14.00/14.10 console hardware and that 14.20 patched it. "
            "No public exploit, repository, write-up, or artifact was released.",
            "rumor", "C", "inconclusive", "notebookcheck-prolapse",
            "Unverified private claim relayed by tertiary press. Not a public artifact, not a "
            "released exploit, and not proof about 14.23. Do not record as a working chain.",
        ),
        (
            "14.22 game dump is not a 14.22 jailbreak",
            "A claimed game dump on 14.22 does not establish a full jailbreak, and says nothing "
            "about 14.23.",
            "public_artifact", "C", "supported", "notebookcheck-14-22",
            "Do not promote a dump to an entry point.",
        ),
        (
            "PS5 BootROM keys were reported leaked",
            "Trade press reported a BootROM key leak around 2025-12-31/2026-01-01; Tom's Hardware "
            "states the leak alone does not jailbreak a console.",
            "public_artifact", "C", "supported", "toms-rom-keys",
            "Root-of-trust risk, not a 14.23 userland/kernel chain. No key material is stored.",
        ),
        (
            "2026-11-27/28 PS5 14.23 WebKit demo claim",
            "Mansour (@iiMansourrr) posted a video on 2026-11-27 said to show a PS5 on firmware "
            "14.23; a 2026-11-28 relay by Soflysojoe claimed browser-based execution, an ELF "
            "loader on port 9021, and hidden Debug Settings. Reporting by f0il.com on 2026-11-30 "
            "says there is no write-up, source code, host page, or public release.",
            "rumor", "D", "inconclusive", "mansour-1423-demo",
            "Unverified rumor. No reproducible public artifact was retrieved; the video was not "
            "technically analyzed. Not added to the vulnerability ledger. Absence of an artifact "
            "does not prove 14.23 is safe or vulnerable.",
        ),
    ]
    for title, claim, ltype, conf, status, src, notes in leads:
        con.execute(
            """INSERT OR IGNORE INTO lead
                 (title, claim, lead_type, confidence, status, source_id, notes)
               VALUES (?,?,?,?,?,?,?)""",
            (title, claim, ltype, conf, status, src, notes),
        )

    # Every source behind each lead. A lead's own source_id is added as 'primary'.
    # Roles: supports = states the claim; context = bears on it without stating it;
    # contradicts = states the opposite.
    lead_links = {
        "Hypervisor mediates privileged operations": [("byepervisor-reborn", "supports")],
        "BD-J sandbox escape research on PS5": [("bdj-jb", "supports"), ("bdj-jb-relapse", "supports")],
        "Relapse covers PS5 firmware up to 13.6": [("relapse-ars", "supports"), ("bdj-jb-relapse", "supports")],
        "Orbis OS is FreeBSD-derived": [("sony-ps5-oss", "context")],
        "2026-11-27/28 PS5 14.23 WebKit demo claim": [
            ("soflysojoe-1423-relay", "supports"), ("f0il-1423-webkit-demo", "supports"),
            ("solverealm-1423-demo", "context"),
        ],
    }
    # The 14.23 research question rests on every chain in the coverage matrix.
    lead_links["Firmware 14.23 has a verified public entry point"] = [
        (row["source_id"], "context")
        for row in csv.DictReader(COVERAGE.read_text().splitlines()) if row.get("source_id")
    ]
    for title, _c, _t, _g, _s, src, _n in leads:
        lead_id = con.execute("SELECT id FROM lead WHERE title=?", (title,)).fetchone()[0]
        links = ([(src, "primary")] if src else []) + lead_links.get(title, [])
        for source_id, role in links:
            con.execute(
                "INSERT OR IGNORE INTO lead_source (lead_id, source_id, role) VALUES (?,?,?)",
                (lead_id, source_id, role),
            )

    vulnerabilities = [
        (
            "Relapse aio_multi_wait mode-0 waiter use-after-free",
            "kernel-lpe", "orbis_kernel",
            "Relapse authors (PS5 research community)", "2026-09-29",
            "PS5 firmwares up to and including 13.42 (offset tables 7.00-13.60)",
            "not stated; 14.00 patched the public path per Ars Technica",
            "not_affected", "B", "unverified",
            "Outside published support range. not_affected is not a safety claim.",
            "bdj-jb-relapse",
        ),
        (
            "WebKit CSSFontFace lifetime use-after-free (Galberik)",
            "webkit", "webkit",
            "Andrew-dll and contributors", "not stated",
            "firmware 13.60 through 14.10",
            "14.20+ patched upstream, not supported",
            "not_affected", "B", "unverified",
            "Patched per documented evidence: the discloser states 14.20+ is patched. "
            "Userland-only chain (uid 1); no kernel exploit. Not an independent 14.23 test.",
            "galberik-userland",
        ),
        (
            "Byepervisor hypervisor bugs (firmware 2.50 and lower)",
            "hypervisor", "hypervisor",
            "Byepervisor authors (hardwear.io)", "2026-03 deck",
            "2.50 firmwares and lower",
            "3.00 moved the hypervisor to a separate region",
            "not_affected", "B", "unverified",
            "Outside published support range. The 3.00 redesign is described as harder to break.",
            "hardwear-byepervisor",
        ),
        (
            "Byepervisor-Reborn S3-resume NPT/hypercall bug",
            "hypervisor", "hypervisor",
            "PS5Dev; bug initially found by theflow0", "2026",
            "6.xx-13.60; fully supported 13.60/13.20, 13.00 untested",
            "not stated; 14.00 support not provided",
            "not_affected", "B", "unverified",
            "README says 14.00 could work with modifications but is not provided. "
            "Outside published support range.",
            "byepervisor-reborn",
        ),
    ]
    for (title, vclass, comp, disclosed_by, date, affected, fixed_in,
         fw1423, grade, status, notes, src) in vulnerabilities:
        row = con.execute(
            "SELECT id FROM vulnerability WHERE title=?", (title,)
        ).fetchone()
        if row:
            vid = row["id"]
        else:
            vid = con.execute(
                """INSERT INTO vulnerability
                     (title, vuln_class, component_id, disclosed_by, disclosure_date,
                      affected_versions, fixed_in, firmware_14_23, evidence_grade,
                      status, notes)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                (title, vclass, _component_id(con, comp), disclosed_by, date,
                 affected, fixed_in, fw1423, grade, status, notes),
            ).lastrowid
        con.execute(
            "INSERT OR IGNORE INTO vulnerability_source (vulnerability_id, source_id) "
            "VALUES (?,?)",
            (vid, src),
        )

    fw = con.execute(
        "SELECT id FROM firmware WHERE version_label='14.23'"
    ).fetchone()
    con.execute(
        """INSERT OR IGNORE INTO experiment
             (slug, title, hypothesis, status, firmware_id, created_at, result, notes)
           VALUES (?,?,?,?,?,?,?,?)""",
        (
            "EXP-0001-baseline-14-23",
            "Baseline capture for firmware 14.23",
            "The console reports 14.23 and an official Sony PUP can be retrieved and hashed consistently.",
            "planned", fw["id"] if fw else None, "2026-12-04T06:53:37Z", None,
            "Capture only: version/build/model/revision and two independent PUP hashes. No exploit attempt.",
        ),
    )
    con.execute(
        """INSERT OR IGNORE INTO experiment
             (slug, title, hypothesis, status, firmware_id, created_at, result, notes)
           VALUES (?,?,?,?,?,?,?,?)""",
        (
            "EXP-0002-pup-container-triage",
            "Read-only container triage of the official 14.23 PUP",
            "The official PUP is a high-entropy container with no generic plaintext "
            "format at offset 0, i.e. it is compressed and/or encrypted.",
            "planned", fw["id"] if fw else None, "2026-12-04T00:00:00Z", None,
            "Blocked on EXP-0001 and on separate download authorization. Uses "
            "tools/inventory.py only: hashes, signature, entropy. No decryption, "
            "extraction, key use, or console contact.",
        ),
    )

    con.commit()
    print("seeded sources, firmware 14.23 (unverified), components, leads, vulnerabilities, "
          "EXP-0001, and EXP-0002")


def _component_id(con: sqlite3.Connection, name: str | None) -> int | None:
    if not name:
        return None
    row = con.execute("SELECT id FROM component WHERE name=?", (name,)).fetchone()
    if row:
        return row["id"]
    cur = con.execute(
        "INSERT INTO component (name, kind) VALUES (?,?)", (name, "unknown")
    )
    return cur.lastrowid


def cmd_add_vuln(args) -> None:
    con = connect()
    require_db(con)
    comp = _component_id(con, args.component)
    cur = con.execute(
        """INSERT INTO vulnerability
             (external_id, title, vuln_class, component_id, disclosed_by,
              disclosure_date, affected_versions, fixed_in, firmware_14_23,
              evidence_grade, status, notes)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
        (
            args.external_id, args.title, args.vuln_class, comp, args.disclosed_by,
            args.date, args.affected, args.fixed_in, args.firmware_14_23,
            args.grade, args.status, args.notes,
        ),
    )
    vid = cur.lastrowid
    if args.source:
        con.execute(
            "INSERT OR IGNORE INTO vulnerability_source (vulnerability_id, source_id) VALUES (?,?)",
            (vid, args.source),
        )
    con.commit()
    print(f"inserted vulnerability id={vid} (firmware_14_23={args.firmware_14_23})")


def cmd_add_lead(args) -> None:
    con = connect()
    require_db(con)
    con.execute(
        """INSERT OR IGNORE INTO lead
             (title, claim, lead_type, confidence, status, source_id, notes)
           VALUES (?,?,?,?,?,?,?)""",
        (args.title, args.claim, args.lead_type, args.grade, args.status,
         args.source, args.notes),
    )
    con.commit()
    print(f"inserted lead: {args.title}")


def cmd_update_lead(args) -> None:
    con = connect()
    require_db(con)
    fields = []
    values = []
    for column, value in (
        ("claim", args.claim),
        ("lead_type", args.lead_type),
        ("confidence", args.grade),
        ("status", args.status),
        ("source_id", args.source),
        ("notes", args.notes),
    ):
        if value is not None:
            fields.append(f"{column}=?")
            values.append(value)
    if args.clear_source:
        if args.source is not None:
            sys.exit("pass --source or --clear-source, not both")
        fields.append("source_id=NULL")
    if not fields:
        sys.exit("nothing to update; pass at least one field")
    values.append(args.title)
    cur = con.execute(
        f"UPDATE lead SET {', '.join(fields)} WHERE title=?", values
    )
    con.commit()
    if cur.rowcount == 0:
        sys.exit(f"no lead titled: {args.title}")
    print(f"updated lead: {args.title}")


def cmd_add_exp(args) -> None:
    con = connect()
    require_db(con)
    fw = con.execute(
        "SELECT id FROM firmware WHERE version_label=?", (args.firmware,)
    ).fetchone()
    con.execute(
        """INSERT OR IGNORE INTO experiment
             (slug, title, hypothesis, status, firmware_id, created_at, result, notes)
           VALUES (?,?,?,?,?,?,?,?)""",
        (args.slug, args.title, args.hypothesis, args.status,
         fw["id"] if fw else None, utc_now(), args.result, args.notes),
    )
    con.commit()
    print(f"inserted experiment: {args.slug}")


def cmd_update_firmware(args) -> None:
    con = connect()
    require_db(con)
    fields = []
    values = []
    for column, value in (
        ("model", args.model),
        ("full_build_string", args.build),
        ("release_date", args.release_date),
        ("hardware_revision", args.hardware_revision),
        ("kernel_version", args.kernel_version),
        ("hypervisor_version", args.hypervisor_version),
        ("verification_status", args.status),
        ("source_id", args.source),
        ("notes", args.notes),
    ):
        if value is not None:
            fields.append(f"{column}=?")
            values.append(value)
    if not fields:
        sys.exit("nothing to update; pass at least one field")
    values.append(args.version)
    cur = con.execute(
        f"UPDATE firmware SET {', '.join(fields)} WHERE version_label=?", values
    )
    con.commit()
    if cur.rowcount == 0:
        sys.exit(f"no firmware row: {args.version}")
    print(f"updated firmware: {args.version}")


def cmd_list(args) -> None:
    con = connect()
    require_db(con)
    if args.what == "firmware":
        rows = con.execute(
            "SELECT version_label, model, full_build_string, release_date, "
            "hardware_revision, verification_status, notes "
            "FROM firmware ORDER BY version_label"
        ).fetchall()
        for r in rows:
            print(f"{r['version_label']:<10} {r['verification_status']:<18} "
                  f"model={r['model'] or '?'} "
                  f"build={r['full_build_string'] or '?'} "
                  f"release={r['release_date'] or '?'} "
                  f"hw_rev={r['hardware_revision'] or '?'}")
    elif args.what == "vulns":
        rows = con.execute(
            "SELECT id, title, vuln_class, affected_versions, firmware_14_23, status, evidence_grade "
            "FROM vulnerability ORDER BY id"
        ).fetchall()
        if not rows:
            print("(no vulnerability entries; this is expected until a primary disclosure is registered)")
        for r in rows:
            print(f"#{r['id']} [{r['evidence_grade']}/{r['status']}] {r['title']} "
                  f"({r['vuln_class']}) affected={r['affected_versions'] or '?'} "
                  f"14.23={r['firmware_14_23']}")
    elif args.what == "leads":
        rows = con.execute(
            "SELECT id, title, confidence, status, lead_type FROM lead ORDER BY id"
        ).fetchall()
        for r in rows:
            print(f"#{r['id']} [{r['confidence']}/{r['status']}] ({r['lead_type']}) {r['title']}")
    elif args.what == "sources":
        rows = con.execute(
            "SELECT id, evidence_grade, source_type, title FROM source ORDER BY id"
        ).fetchall()
        for r in rows:
            print(f"{r['id']:<24} {r['evidence_grade']} {r['source_type']:<12} {r['title']}")
    elif args.what == "experiments":
        rows = con.execute(
            "SELECT slug, status, title FROM experiment ORDER BY slug"
        ).fetchall()
        if not rows:
            print("(no experiments yet)")
        for r in rows:
            print(f"{r['slug']:<28} {r['status']:<10} {r['title']}")


def cmd_report(args) -> None:
    con = connect()
    require_db(con)
    lines = ["# PS5 research status", "", f"_generated: {utc_now()}_", ""]

    lines += [
        "## Firmware", "",
        "| Version | Model | Build | Release | Hardware rev | Status |",
        "|---|---|---|---|---|---|",
    ]
    for r in con.execute(
        "SELECT version_label, model, full_build_string, release_date, "
        "hardware_revision, verification_status FROM firmware ORDER BY version_label"
    ):
        lines.append(
            f"| {r['version_label']} | {r['model'] or '?'} | "
            f"{r['full_build_string'] or '?'} | {r['release_date'] or '?'} | "
            f"{r['hardware_revision'] or '?'} | {r['verification_status']} |"
        )

    n_vuln = con.execute("SELECT COUNT(*) FROM vulnerability").fetchone()[0]
    n_lead = con.execute("SELECT COUNT(*) FROM lead").fetchone()[0]
    n_src = con.execute("SELECT COUNT(*) FROM source").fetchone()[0]
    n_exp = con.execute("SELECT COUNT(*) FROM experiment").fetchone()[0]
    lines += ["", "## Counts", "",
              f"- sources: {n_src}",
              f"- vulnerabilities: {n_vuln}",
              f"- leads: {n_lead}",
              f"- experiments: {n_exp}"]

    lines += ["", "## Leads (unverified by definition)", ""]
    for r in con.execute("SELECT title, confidence, status FROM lead ORDER BY id"):
        lines.append(f"- [{r['confidence']}/{r['status']}] {r['title']}")

    if n_vuln:
        lines += ["", "## Vulnerabilities", ""]
        for r in con.execute(
            "SELECT title, affected_versions, firmware_14_23, status, evidence_grade FROM vulnerability ORDER BY id"
        ):
            lines.append(
                f"- [{r['evidence_grade']}/{r['status']}] {r['title']} — "
                f"affected={r['affected_versions'] or '?'}, 14.23={r['firmware_14_23']}"
            )
    else:
        lines += ["", "## Vulnerabilities", "",
                  "_No verified vulnerability entries yet. Absence of an entry is not evidence of safety._"]

    text = "\n".join(lines) + "\n"
    if args.out:
        path = pathlib.Path(args.out)
        path.write_text(text)
        print(f"wrote {path}")
    else:
        print(text)


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init").set_defaults(func=cmd_init)
    sub.add_parser("seed").set_defaults(func=cmd_seed)

    p = sub.add_parser("add-vuln")
    p.add_argument("--title", required=True)
    p.add_argument("--class", dest="vuln_class", default=None)
    p.add_argument("--component", default=None)
    p.add_argument("--disclosed-by", default=None)
    p.add_argument("--date", default=None)
    p.add_argument("--affected", default=None, help="affected versions as stated by discloser")
    p.add_argument("--fixed-in", default=None)
    p.add_argument("--firmware-14-23", choices=["affected", "not_affected", "unknown"],
                   default="unknown")
    p.add_argument("--grade", choices=list("ABCDU"), default="U")
    p.add_argument("--status", choices=["unverified", "reproduced", "confirmed", "disputed", "retracted"],
                   default="unverified")
    p.add_argument("--source", default=None, help="source id from sources.json")
    p.add_argument("--external-id", default=None)
    p.add_argument("--notes", default=None)
    p.set_defaults(func=cmd_add_vuln)

    p = sub.add_parser("add-lead")
    p.add_argument("--title", required=True)
    p.add_argument("--claim", default=None)
    p.add_argument("--lead-type", default="hypothesis",
                   choices=["public_artifact", "observation", "rumor", "hypothesis",
                            "research_question"])
    p.add_argument("--grade", choices=list("ABCDU"), default="U")
    p.add_argument("--status", default="needs_source",
                   choices=["needs_source", "investigating", "supported", "refuted", "inconclusive"])
    p.add_argument("--source", default=None)
    p.add_argument("--notes", default=None)
    p.set_defaults(func=cmd_add_lead)

    p = sub.add_parser("update-lead")
    p.add_argument("--title", required=True)
    p.add_argument("--claim", default=None)
    p.add_argument("--lead-type", default=None,
                   choices=["public_artifact", "observation", "rumor", "hypothesis",
                            "research_question"])
    p.add_argument("--grade", default=None, choices=list("ABCDU"))
    p.add_argument("--status", default=None,
                   choices=["needs_source", "investigating", "supported", "refuted", "inconclusive"])
    p.add_argument("--source", default=None)
    p.add_argument("--clear-source", action="store_true",
                   help="set source_id to NULL (no single source supports the lead)")
    p.add_argument("--notes", default=None)
    p.set_defaults(func=cmd_update_lead)

    p = sub.add_parser("update-firmware")
    p.add_argument("--version", required=True)
    p.add_argument("--model", default=None)
    p.add_argument("--build", default=None, help="full build string from the console")
    p.add_argument("--release-date", default=None)
    p.add_argument("--hardware-revision", default=None,
                   help="die/board revision, not the model number")
    p.add_argument("--kernel-version", default=None)
    p.add_argument("--hypervisor-version", default=None)
    p.add_argument("--status", default=None,
                   choices=["unverified", "partially_verified", "verified"])
    p.add_argument("--source", default=None, help="source id from sources.json")
    p.add_argument("--notes", default=None)
    p.set_defaults(func=cmd_update_firmware)

    p = sub.add_parser("add-exp")
    p.add_argument("--slug", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--hypothesis", default=None)
    p.add_argument("--status", default="planned",
                   choices=["planned", "running", "completed", "abandoned"])
    p.add_argument("--firmware", default="14.23")
    p.add_argument("--result", default=None)
    p.add_argument("--notes", default=None)
    p.set_defaults(func=cmd_add_exp)

    p = sub.add_parser("list")
    p.add_argument("what", choices=["firmware", "vulns", "leads", "sources", "experiments"])
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("report")
    p.add_argument("--out", default=None)
    p.set_defaults(func=cmd_report)

    return ap


def main() -> None:
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

"""Tests for tools/consistency.py and tools/dashboard.py on throwaway fixtures."""
import pathlib
import sqlite3
import sys
import tempfile
import unittest

TOOLS = pathlib.Path(__file__).resolve().parent.parent / "tools"
sys.path.insert(0, str(TOOLS))
import consistency as c  # noqa: E402
import dashboard  # noqa: E402

SCHEMA = (TOOLS.parent / "db" / "schema.sql").read_text()


def make_db() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.executescript(SCHEMA)
    con.execute("INSERT INTO source (id, title, evidence_grade) VALUES ('s1','S1','B')")
    con.execute("INSERT INTO firmware (version_label, model, verification_status, source_id) "
                "VALUES ('14.23','CFI-1216A','unverified','s1')")
    con.execute("INSERT INTO vulnerability (title, firmware_14_23, evidence_grade) "
                "VALUES ('Bug one', 'not_affected', 'B')")
    con.execute("INSERT INTO lead (title, confidence, status) VALUES (?, 'U', 'investigating')",
                (c.CENTRAL_LEAD,))
    con.execute("INSERT INTO experiment (slug, title) VALUES ('EXP-0001-x', 'x')")
    return con


LEDGER = """# PS5-VULN-0001 — Bug `one`

| Field | Value |
|---|---|
| Firmware 14.23 status | **{status}** — outside the stated range |
| Evidence grade | {grade} |
"""


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        (self.root / "vuln-ledger").mkdir()
        (self.root / "experiments" / "EXP-0001-x").mkdir(parents=True)
        for f in ("README.md", "repro.sh"):
            (self.root / "experiments" / "EXP-0001-x" / f).write_text("x\n")
        (self.root / "data").mkdir()
        self.con = make_db()

    def tearDown(self):
        self.con.close()
        self.tmp.cleanup()

    def ledger(self, status="not_affected", grade="B"):
        (self.root / "vuln-ledger" / "PS5-VULN-0001-one.md").write_text(
            LEDGER.format(status=status, grade=grade))


class GradeTests(unittest.TestCase):
    def test_ceilings(self):
        src = [
            {"id": "ok-vendor", "source_type": "vendor", "evidence_grade": "A"},
            {"id": "ok-social", "source_type": "social", "evidence_grade": "D"},
            {"id": "ok-unknown", "source_type": "researcher", "evidence_grade": "U"},
            {"id": "bad-wiki", "source_type": "tertiary", "evidence_grade": "B"},
            {"id": "bad-type", "source_type": "blog", "evidence_grade": "C"},
        ]
        errs = c.check_grade_ceilings(src)
        self.assertEqual(len(errs), 2, errs)
        self.assertTrue(any("bad-wiki" in e for e in errs))
        self.assertTrue(any("bad-type" in e for e in errs))

    def test_real_registry_passes(self):
        self.assertEqual(c.check_grade_ceilings(c.load_sources()), [])


class LedgerTests(Fixture):
    def test_agreeing_ledger(self):
        self.ledger()
        self.assertEqual(c.check_ledger_vs_db(self.con, self.root), [])
        self.assertEqual(c.ledger_title_drift(self.con, self.root), [])

    def test_status_mismatch(self):
        self.ledger(status="unknown")
        errs = c.check_ledger_vs_db(self.con, self.root)
        self.assertTrue(any("14.23 status 'unknown' != DB 'not_affected'" in e for e in errs), errs)

    def test_grade_mismatch(self):
        self.ledger(grade="C")
        self.assertTrue(c.check_ledger_vs_db(self.con, self.root))

    def test_missing_file(self):
        errs = c.check_ledger_vs_db(self.con, self.root)
        self.assertTrue(any("has no vuln-ledger" in e for e in errs), errs)


class GuardTests(Fixture):
    def test_central_conclusion_holds(self):
        self.assertEqual(c.check_central_conclusion(self.con), [])
        self.assertEqual(dashboard.verdict(self.con), "UNKNOWN / NOT VERIFIED")

    def test_central_conclusion_change_is_flagged(self):
        self.con.execute("UPDATE lead SET status='supported' WHERE title=?", (c.CENTRAL_LEAD,))
        self.assertTrue(c.check_central_conclusion(self.con))
        self.assertTrue(dashboard.verdict(self.con).startswith("CHANGED"))

    def test_firmware_promotion_changes_verdict(self):
        self.con.execute("UPDATE firmware SET verification_status='verified'")
        self.assertTrue(dashboard.verdict(self.con).startswith("CHANGED"))


class LeadSourceTests(Fixture):
    def setUp(self):
        super().setUp()
        self.con.execute("INSERT INTO lead (title, confidence, status, source_id) "
                         "VALUES ('L', 'B', 'supported', 's1')")
        self.lid = self.con.execute("SELECT id FROM lead WHERE title='L'").fetchone()[0]

    def test_unlinked_primary_and_unsupported(self):
        errs = c.check_lead_sources(self.con)
        self.assertTrue(any("not linked as 'primary'" in e for e in errs), errs)
        self.assertTrue(any("no supporting source" in e for e in errs), errs)

    def test_context_only_is_not_support(self):
        self.con.execute("UPDATE lead SET source_id=NULL WHERE id=?", (self.lid,))
        self.con.execute("INSERT INTO lead_source VALUES (?, 's1', 'context')", (self.lid,))
        self.assertTrue(any("no supporting source" in e for e in c.check_lead_sources(self.con)))

    def test_linked_primary_passes(self):
        self.con.execute("INSERT INTO lead_source VALUES (?, 's1', 'primary')", (self.lid,))
        self.assertEqual(c.check_lead_sources(self.con), [])

    def test_bad_role_rejected_by_schema(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute("INSERT INTO lead_source VALUES (?, 's1', 'maybe')", (self.lid,))


class ExperimentTests(Fixture):
    def test_in_sync(self):
        self.assertEqual(c.check_experiments(self.con, self.root), [])

    def test_missing_repro(self):
        (self.root / "experiments" / "EXP-0001-x" / "repro.sh").unlink()
        self.assertTrue(any("missing repro.sh" in e for e in c.check_experiments(self.con, self.root)))

    def test_db_and_dirs_disagree(self):
        self.con.execute("INSERT INTO experiment (slug, title) VALUES ('EXP-0009-ghost', 'g')")
        (self.root / "experiments" / "EXP-0003-orphan").mkdir()
        for f in ("README.md", "repro.sh"):
            (self.root / "experiments" / "EXP-0003-orphan" / f).write_text("x\n")
        errs = c.check_experiments(self.con, self.root)
        self.assertTrue(any("EXP-0009-ghost" in e for e in errs))
        self.assertTrue(any("EXP-0003-orphan" in e for e in errs))


class CsvAndLinkTests(Fixture):
    def test_csv_ids(self):
        (self.root / "data" / "exploit-coverage.csv").write_text("chain,source_id\nA,s1\nB,nope\n")
        errs = c.check_csv_source_ids({"s1"}, self.root)
        self.assertEqual(len(errs), 1)
        self.assertIn("nope", errs[0])

    def test_firmware_matrix(self):
        (self.root / "data" / "firmware-matrix.csv").write_text(
            "version_label,model,verification_status\n14.23,CFI-1216A,verified\n")
        errs = c.check_firmware_matrix_vs_db(self.con, self.root)
        self.assertTrue(any("status" in e for e in errs), errs)

    def test_doc_links(self):
        (self.root / "docs").mkdir()
        (self.root / "docs" / "real.md").write_text("ok\n")
        (self.root / "notes.md").write_text(
            "See `docs/real.md`, [x](docs/real.md), `docs/missing.md`, "
            "`experiments/EXP-XXXX/README.md`, `data/<file>.json`.\n")
        errs = c.check_doc_links(self.root)
        self.assertEqual(len(errs), 1, errs)
        self.assertIn("docs/missing.md", errs[0])


if __name__ == "__main__":
    unittest.main()

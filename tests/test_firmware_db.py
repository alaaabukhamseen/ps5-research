"""Tests for tools/firmware_db.py against a throwaway database."""
import contextlib
import io
import pathlib
import sqlite3
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import firmware_db  # noqa: E402

LEAD = "Firmware 14.23 has a verified public entry point"


class FirmwareDbTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = firmware_db.DB, firmware_db.ROOT
        firmware_db.DB = pathlib.Path(self.tmp.name) / "t.db"
        firmware_db.ROOT = pathlib.Path(self.tmp.name)
        self.run_cli("init")
        self.run_cli("seed")

    def tearDown(self):
        firmware_db.DB, firmware_db.ROOT = self.saved
        self.tmp.cleanup()

    def run_cli(self, *argv):
        args = firmware_db.build_parser().parse_args(list(argv))
        with contextlib.redirect_stdout(io.StringIO()):
            args.func(args)

    def lead(self):
        con = sqlite3.connect(firmware_db.DB)
        try:
            return con.execute("SELECT source_id, status FROM lead WHERE title=?", (LEAD,)).fetchone()
        finally:
            con.close()

    def test_seed_lead_8_has_no_single_source(self):
        self.assertEqual(self.lead(), (None, "investigating"))

    def test_set_then_clear_source(self):
        self.run_cli("update-lead", "--title", LEAD, "--source", "relapse-ars")
        self.assertEqual(self.lead()[0], "relapse-ars")
        self.run_cli("update-lead", "--title", LEAD, "--clear-source")
        self.assertEqual(self.lead()[0], None)

    def test_source_and_clear_source_conflict(self):
        with self.assertRaises(SystemExit):
            self.run_cli("update-lead", "--title", LEAD, "--source", "x", "--clear-source")
        self.assertEqual(self.lead()[0], None)

    def test_lead_8_links_every_coverage_chain_as_context(self):
        con = sqlite3.connect(firmware_db.DB)
        try:
            rows = con.execute(
                "SELECT s.source_id, s.role FROM lead_source s JOIN lead l ON l.id=s.lead_id "
                "WHERE l.title=?", (LEAD,)).fetchall()
        finally:
            con.close()
        import csv
        expected = {r["source_id"] for r in csv.DictReader(firmware_db.COVERAGE.read_text().splitlines())}
        self.assertEqual({sid for sid, _ in rows}, expected)
        self.assertEqual({role for _, role in rows}, {"context"})

    def test_seed_is_idempotent(self):
        con = sqlite3.connect(firmware_db.DB)
        before = [con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                  for t in ("source", "lead", "lead_source", "vulnerability", "experiment")]
        con.close()
        self.run_cli("seed")
        con = sqlite3.connect(firmware_db.DB)
        after = [con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                 for t in ("source", "lead", "lead_source", "vulnerability", "experiment")]
        con.close()
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()

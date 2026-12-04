"""Tests for tools/inventory.py using synthetic files only (no firmware)."""
import contextlib
import gzip
import io
import json
import os
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import inventory  # noqa: E402


def run(*argv: str) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        code = inventory.main(list(argv))
    return code, buf.getvalue()


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = pathlib.Path(self.tmp.name)
        self.subject = base / "subject"
        (self.subject / "nested").mkdir(parents=True)
        (self.subject / "a.elf").write_bytes(b"\x7fELF\x02\x01\x01" + b"\x00" * 100)
        (self.subject / "b.gz").write_bytes(gzip.compress(b"hello" * 1000))
        (self.subject / "zeros.bin").write_bytes(b"\x00" * 200_000)
        (self.subject / "nested" / "random.bin").write_bytes(os.urandom(200_000))
        (self.subject / "notes.txt").write_text("plain text\n")
        os.symlink("a.elf", self.subject / "link")
        self.out = base / "manifests" / "m.json"

    def tearDown(self):
        self.tmp.cleanup()

    def inventory(self):
        code, text = run("inventory", str(self.subject), "--out", str(self.out),
                         "--label", "synthetic test set", "--source-id", "test")
        self.assertEqual(code, 0, text)
        return json.loads(self.out.read_text())

    def by_path(self, manifest):
        return {e["path"]: e for e in manifest["entries"]}

    def test_formats_and_entropy(self):
        e = self.by_path(self.inventory())
        self.assertEqual(e["a.elf"]["format"], "elf")
        self.assertEqual(e["b.gz"]["format"], "gzip")
        self.assertEqual(e["notes.txt"]["format"], "text-utf8")
        self.assertEqual(e["zeros.bin"]["entropy"]["bits_per_byte"], 0.0)
        self.assertGreater(e["nested/random.bin"]["entropy"]["bits_per_byte"], 7.9)
        self.assertGreater(e["nested/random.bin"]["entropy"]["high_entropy_blocks"], 0)

    def test_symlink_recorded_not_followed(self):
        e = self.by_path(self.inventory())
        self.assertEqual(e["link"]["type"], "symlink")
        self.assertEqual(e["link"]["target"], "a.elf")
        self.assertNotIn("sha256", e["link"])

    def test_hash_matches_hashlib(self):
        import hashlib
        e = self.by_path(self.inventory())
        data = (self.subject / "b.gz").read_bytes()
        self.assertEqual(e["b.gz"]["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(e["b.gz"]["size"], len(data))

    def test_files_are_not_modified(self):
        before = {p: (p.stat().st_mtime_ns, p.read_bytes())
                  for p in self.subject.rglob("*") if p.is_file() and not p.is_symlink()}
        self.inventory()
        after = {p: (p.stat().st_mtime_ns, p.read_bytes()) for p in before}
        self.assertEqual(before, after)

    def test_claimed_version_is_never_marked_measured(self):
        m = self.inventory()
        self.assertFalse(m["provenance"]["claimed_version_is_measured"])

    def test_verify_detects_change(self):
        self.inventory()
        code, text = run("verify", str(self.out), "--root", str(self.subject))
        self.assertEqual(code, 0, text)
        (self.subject / "notes.txt").write_text("tampered\n")
        code, text = run("verify", str(self.out), "--root", str(self.subject))
        self.assertEqual(code, 1)
        self.assertIn("CHANGED  notes.txt", text)

    def test_verify_single_file(self):
        target = self.subject / "a.elf"
        code, text = run("inventory", str(target), "--out", str(self.out), "--label", "one file")
        self.assertEqual(code, 0, text)
        code, text = run("verify", str(self.out), "--root", str(target))
        self.assertEqual(code, 0, text)

    def test_compare(self):
        self.inventory()
        old = self.out.with_name("old.json")
        self.out.rename(old)
        (self.subject / "notes.txt").write_text("changed\n")
        (self.subject / "zeros.bin").unlink()
        (self.subject / "new.bin").write_bytes(b"new")
        self.inventory()
        code, text = run("compare", str(old), str(self.out))
        self.assertEqual(code, 0)
        self.assertIn("ADDED    new.bin", text)
        self.assertIn("REMOVED  zeros.bin", text)
        self.assertIn("CHANGED  notes.txt", text)

    def test_refuses_manifest_inside_subject(self):
        code, text = run("inventory", str(self.subject), "--out",
                         str(self.subject / "m.json"), "--label", "x")
        self.assertEqual(code, 2)
        self.assertFalse((self.subject / "m.json").exists())

    def test_refuses_to_overwrite_single_file_subject(self):
        target = self.subject / "a.elf"
        before = target.read_bytes()
        code, _ = run("inventory", str(target), "--out", str(target), "--label", "x")
        self.assertEqual(code, 2)
        self.assertEqual(target.read_bytes(), before)

    def test_verify_detects_added_file(self):
        self.inventory()
        (self.subject / "nested" / "extra.bin").write_bytes(b"extra")
        code, text = run("verify", str(self.out), "--root", str(self.subject))
        self.assertEqual(code, 1)
        self.assertIn("ADDED    nested/extra.bin", text)

    def test_verify_detects_retargeted_symlink(self):
        self.inventory()
        (self.subject / "link").unlink()
        os.symlink("notes.txt", self.subject / "link")
        code, text = run("verify", str(self.out), "--root", str(self.subject))
        self.assertEqual(code, 1)
        self.assertIn("RETARGET link: a.elf -> notes.txt", text)

    def test_verify_detects_file_replaced_by_symlink(self):
        self.inventory()
        data = (self.subject / "notes.txt").read_bytes()
        (self.subject / "notes.txt").unlink()
        (self.subject / "copy.txt").write_bytes(data)
        os.symlink("copy.txt", self.subject / "notes.txt")
        code, text = run("verify", str(self.out), "--root", str(self.subject))
        self.assertEqual(code, 1)
        self.assertIn("TYPE     notes.txt: file -> symlink", text)

    def test_utf8_split_at_sample_boundary_is_text(self):
        path = self.subject / "split.txt"
        path.write_text("a" * 4095 + "\u00e9" + "b" * 10, encoding="utf-8")
        self.assertEqual(inventory.describe_file(path)["format"], "text-utf8")
        self.assertEqual(inventory.identify(b"\xff\xfe\x00abc"), "unknown")

    def test_signature_table_has_references(self):
        for name, _off, magic, ref in inventory.SIGNATURES:
            self.assertTrue(magic, name)
            self.assertTrue(ref.strip(), name)


if __name__ == "__main__":
    unittest.main()

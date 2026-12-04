#!/usr/bin/env python3
"""Read-only file inventory for firmware research. Standard library only.

Records what a file *is* (size, hashes, format signature, entropy) and where it
came from (provenance), so a result can be tied to exact bytes and reproduced.

It never decrypts, decompresses, extracts, executes, or modifies the files it
reads. Files are opened read-only; symlinks are recorded, never followed.

Subcommands:
  inventory PATH --out MANIFEST.json [provenance options]
      hash and identify a file or every regular file under a directory
  verify MANIFEST.json [--root PATH]
      re-hash the files and report any difference (exit 1 on mismatch)
  compare OLD.json NEW.json
      list added, removed, and changed paths between two manifests
  signatures
      print the format-signature table and the reference for each entry
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import platform
import stat
import sys
from collections import Counter

TOOL_VERSION = "1.0.0"
SCHEMA_VERSION = 1
CHUNK = 1 << 20          # read size
BLOCK = 64 * 1024        # entropy block size
HIGH_ENTROPY = 7.9       # bits/byte; compressed OR encrypted, cannot tell which

# (name, offset, magic bytes, reference). Only generic, publicly specified formats.
# Console-specific signatures are deliberately absent: add one only with a
# registered source id in the reference column.
SIGNATURES: list[tuple[str, int, bytes, str]] = [
    ("elf", 0, b"\x7fELF", "System V ABI / ELF specification"),
    ("pe-mz", 0, b"MZ", "Microsoft PE/COFF specification"),
    ("gzip", 0, b"\x1f\x8b", "RFC 1952"),
    ("bzip2", 0, b"BZh", "bzip2 file format"),
    ("xz", 0, b"\xfd7zXZ\x00", "XZ file format specification"),
    ("zstd", 0, b"\x28\xb5\x2f\xfd", "RFC 8878"),
    ("lz4-frame", 0, b"\x04\x22\x4d\x18", "LZ4 frame format specification"),
    ("zip", 0, b"PK\x03\x04", "PKWARE APPNOTE.TXT"),
    ("7z", 0, b"7z\xbc\xaf\x27\x1c", "7z format documentation"),
    ("rar", 0, b"Rar!\x1a\x07", "RAR archive format"),
    ("squashfs-le", 0, b"hsqs", "SquashFS superblock"),
    ("cpio-newc", 0, b"070701", "cpio(5)"),
    ("sqlite3", 0, b"SQLite format 3\x00", "SQLite file format"),
    ("pdf", 0, b"%PDF-", "ISO 32000"),
    ("png", 0, b"\x89PNG\r\n\x1a\n", "RFC 2083 / PNG specification"),
    ("jpeg", 0, b"\xff\xd8\xff", "ITU-T T.81 / JFIF"),
    ("gif", 0, b"GIF8", "GIF89a specification"),
    ("tar-ustar", 257, b"ustar", "POSIX.1-1988 ustar"),
    ("iso9660", 0x8001, b"CD001", "ECMA-119"),
]
MAX_SIG_END = max(off + len(m) for _, off, m, _ in SIGNATURES)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def identify(head: bytes) -> str:
    for name, off, magic, _ref in SIGNATURES:
        if head[off:off + len(magic)] == magic:
            return name
    if len(head) >= 512 and head[510:512] == b"\x55\xaa" and (
        b"FAT" in head[0x36:0x3E] or b"FAT32" in head[0x52:0x5A] or b"EXFAT" in head[3:11]
    ):
        return "fat-or-exfat-boot-sector"
    if not head:
        return "empty"
    sample = head[:4096]
    try:
        sample.decode("utf-8")
    except UnicodeDecodeError as exc:
        # The 4096-byte cut can split a multi-byte character; that is not binary data.
        if exc.reason != "unexpected end of data" or exc.start < len(sample) - 3:
            return "unknown"
    if all(b >= 9 for b in sample):
        return "text-utf8"
    return "unknown"


def _entropy(counts: list[int], total: int) -> float:
    if total == 0:
        return 0.0
    h = 0.0
    for c in counts:
        if c:
            p = c / total
            h -= p * math.log2(p)
    return h


def describe_file(path: pathlib.Path) -> dict:
    """Hash and characterise one regular file without modifying it."""
    sha256, sha512 = hashlib.sha256(), hashlib.sha512()
    totals = [0] * 256
    blocks: list[float] = []
    block_counts = [0] * 256
    block_len = 0
    size = 0
    head = b""
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(CHUNK)
            if not chunk:
                break
            if len(head) < MAX_SIG_END:
                head += chunk[: MAX_SIG_END - len(head)]
            sha256.update(chunk)
            sha512.update(chunk)
            size += len(chunk)
            pos = 0
            while pos < len(chunk):
                take = min(BLOCK - block_len, len(chunk) - pos)
                piece = chunk[pos:pos + take]
                for b, n in _byte_counts(piece).items():
                    block_counts[b] += n
                    totals[b] += n
                block_len += take
                pos += take
                if block_len == BLOCK:
                    blocks.append(_entropy(block_counts, block_len))
                    block_counts = [0] * 256
                    block_len = 0
    if block_len:
        blocks.append(_entropy(block_counts, block_len))
    st = path.stat()
    whole = _entropy(totals, size)
    return {
        "size": size,
        "sha256": sha256.hexdigest(),
        "sha512": sha512.hexdigest(),
        "mtime_utc": dt.datetime.fromtimestamp(st.st_mtime, dt.timezone.utc)
        .replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "format": identify(head),
        "head_hex": head[:16].hex(),
        "entropy": {
            "bits_per_byte": round(whole, 4),
            "block_size": BLOCK,
            "blocks": len(blocks),
            "block_min": round(min(blocks), 4) if blocks else 0.0,
            "block_max": round(max(blocks), 4) if blocks else 0.0,
            "high_entropy_blocks": sum(1 for b in blocks if b >= HIGH_ENTROPY),
        },
    }


def _byte_counts(data: bytes) -> Counter:
    return Counter(data)  # C-accelerated counting


def scan(root: pathlib.Path) -> list[tuple[str, pathlib.Path, str, str | None]]:
    """List (relative path, path, type, symlink target) under a directory, without
    reading file contents. Symlinks are listed, never followed."""
    found = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames.sort()
        for name in sorted(filenames) + [d for d in dirnames if (pathlib.Path(dirpath) / d).is_symlink()]:
            p = pathlib.Path(dirpath) / name
            rel = p.relative_to(root).as_posix()
            mode = p.lstat().st_mode
            if stat.S_ISLNK(mode):
                found.append((rel, p, "symlink", os.readlink(p)))
            elif stat.S_ISREG(mode):
                found.append((rel, p, "file", None))
            else:
                found.append((rel, p, "other", None))
    return found


def walk(root: pathlib.Path) -> list[dict]:
    """Describe root (a file) or every entry under root (a directory)."""
    if root.is_file() and not root.is_symlink():
        entry = {"path": root.name, "type": "file"}
        entry.update(describe_file(root))
        return [entry]
    entries: list[dict] = []
    for rel, p, kind, target in scan(root):
        entry: dict = {"path": rel, "type": kind}
        if kind == "symlink":
            entry["target"] = target
        elif kind == "file":
            entry.update(describe_file(p))
        entries.append(entry)
    return entries


def cmd_inventory(args) -> int:
    root = pathlib.Path(args.path).resolve()
    out = pathlib.Path(args.out).resolve()
    if not root.exists():
        print(f"not found: {root}", file=sys.stderr)
        return 2
    if out == root or root in out.parents:
        # A file subject would be overwritten; a directory subject would include
        # its own manifest. Either breaks the read-only guarantee.
        print("refusing to write the manifest over or inside the inventoried path",
              file=sys.stderr)
        return 2
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "tool": {"name": "inventory.py", "version": TOOL_VERSION},
        "created_utc": utc_now(),
        "host": {"system": platform.system(), "release": platform.release(),
                 "python": platform.python_version()},
        "subject": {
            "label": args.label,
            "root_name": root.name,
            "kind": "file" if root.is_file() else "directory",
        },
        "provenance": {
            "source_id": args.source_id,
            "acquisition_method": args.acquired_via,
            "acquired_at": args.acquired_at,
            "claimed_version": args.claimed_version,
            "claimed_version_is_measured": False,
            "notes": args.notes,
        },
        "entries": walk(root),
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(manifest, indent=2) + "\n")
    files = [e for e in manifest["entries"] if e["type"] == "file"]
    print(f"wrote {out} ({len(files)} files, {sum(e['size'] for e in files)} bytes)")
    return 0


def cmd_verify(args) -> int:
    manifest = json.loads(pathlib.Path(args.manifest).read_text())
    root = pathlib.Path(args.root).resolve()
    problems: list[str] = []
    if manifest["subject"]["kind"] == "file":
        e = manifest["entries"][0]
        if not root.is_file():
            problems.append(f"MISSING  {e['path']}")
        elif describe_file(root)["sha256"] != e["sha256"]:
            problems.append(f"CHANGED  {e['path']}")
    else:
        if not root.is_dir():
            print(f"not a directory: {root}", file=sys.stderr)
            return 2
        expected = {e["path"]: e for e in manifest["entries"]}
        current = {rel: (p, kind, target) for rel, p, kind, target in scan(root)}
        for rel in sorted(set(current) - set(expected)):
            problems.append(f"ADDED    {rel}")
        for rel in sorted(set(expected) - set(current)):
            problems.append(f"MISSING  {rel}")
        for rel in sorted(set(expected) & set(current)):
            e, (p, kind, target) = expected[rel], current[rel]
            if kind != e["type"]:
                problems.append(f"TYPE     {rel}: {e['type']} -> {kind}")
            elif kind == "symlink" and target != e.get("target"):
                problems.append(f"RETARGET {rel}: {e.get('target')} -> {target}")
            elif kind == "file" and describe_file(p)["sha256"] != e["sha256"]:
                problems.append(f"CHANGED  {rel}")
    for line in problems:
        print(line)
    print("VERIFY OK" if not problems else f"VERIFY FAILED: {len(problems)} problem(s)")
    return 0 if not problems else 1
    return 0 if problems == 0 else 1


def cmd_compare(args) -> int:
    def index(path: str) -> dict[str, dict]:
        m = json.loads(pathlib.Path(path).read_text())
        return {e["path"]: e for e in m["entries"]}
    old, new = index(args.old), index(args.new)
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted(p for p in set(old) & set(new)
                     if old[p].get("sha256") != new[p].get("sha256")
                     or old[p].get("type") != new[p].get("type"))
    for label, items in (("ADDED", added), ("REMOVED", removed), ("CHANGED", changed)):
        for p in items:
            print(f"{label:8} {p}")
    print(f"summary: {len(added)} added, {len(removed)} removed, {len(changed)} changed, "
          f"{len(set(old) & set(new)) - len(changed)} identical")
    return 0


def cmd_signatures(_args) -> int:
    for name, off, magic, ref in SIGNATURES:
        print(f"{name:14} offset {off:#07x}  {magic.hex():16}  {ref}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("inventory")
    p.add_argument("path")
    p.add_argument("--out", required=True)
    p.add_argument("--label", required=True, help="short subject label, e.g. 'official PUP download 1'")
    p.add_argument("--source-id", default=None, help="id from sources/sources.json")
    p.add_argument("--acquired-via", default="not recorded",
                   help="e.g. 'Sony support page, browser download'")
    p.add_argument("--acquired-at", default=None, help="UTC timestamp of acquisition")
    p.add_argument("--claimed-version", default=None,
                   help="version as claimed by the source; never inferred from a file name")
    p.add_argument("--notes", default=None)
    p.set_defaults(func=cmd_inventory)
    p = sub.add_parser("verify")
    p.add_argument("manifest")
    p.add_argument("--root", required=True, help="the file or directory that was inventoried")
    p.set_defaults(func=cmd_verify)
    p = sub.add_parser("compare")
    p.add_argument("old")
    p.add_argument("new")
    p.set_defaults(func=cmd_compare)
    sub.add_parser("signatures").set_defaults(func=cmd_signatures)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

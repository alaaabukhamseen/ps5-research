# Firmware research methodology — identification, inventory, provenance

**Phase:** 6. **Written:** 2026-12-04. **Tooling:** `tools/inventory.py` (stdlib,
read-only), tested by `make test` on synthetic data only.

This document gives the method. `firmware-analysis.md` gives the pipeline order.
Every step below is **non-destructive**:
- no decryption, extraction of protected content, or execution;
- no key use;
- no console contact beyond reading its own settings screen.

Downloading an official PUP still needs **separate, explicit owner authorization**
(EXP-0001).

## 1. Firmware version identification

A version is **measured** only from one of these, in order of strength:

| Rank | Evidence | Grade | Notes |
|---|---|---|---|
| 1 | Console screen: Settings → System → System Software → Console Information, photographed | Owner observation; becomes the measured version | Transcribe the full build string exactly. Hash the photo |
| 2 | Sony support page listing the version, checked in a browser on a date | A | The page renders dynamically. A text fetch did not show versions (audit F-09) |
| 3 | SHA-256 of an official PUP, matched by two independent downloads | A (bytes) | Proves which bytes Sony served, not which version they contain |
| — | File name, download-URL path segment, forum post | **not evidence** | `PS5UPDATE.PUP` is the same name for every version. `2026_1125`-style URL segments are not version numbers |

Rules:
- `inventory.py` records `claimed_version` but always writes
  `claimed_version_is_measured: false`. Promotion happens only in the firmware row
  and EXP README, with the evidence above.
- `partially_verified` needs rank 1 **and** rank 3 to agree. `verified` additionally
  needs rank 2. These are the existing schema values; no new status is invented.

## 2. Metadata to record (per artifact)

| Field | Where it goes |
|---|---|
| Subject label, kind (file/dir) | manifest `subject` |
| Source id (registered in `sources/sources.json`) | manifest `provenance.source_id` |
| Acquisition method and UTC time | manifest `provenance.acquisition_method`, `acquired_at` |
| Claimed version (unmeasured) | manifest `provenance.claimed_version` |
| Host OS, Python, tool version | manifest `host`, `tool` (automatic) |
| Size, mtime, SHA-256, SHA-512 | manifest `entries[]` (automatic) |
| Console build string, model, hardware revision | EXP README + `firmware` row, **never** the serial number |

## 3. Cryptographic hashing

- SHA-256 is the identity hash used everywhere in the repository. SHA-512 is
  recorded as a second, independent digest.
- Hash **two independent downloads** to separate paths. If the digests differ, stop:
  the download is unreliable. Do not pick one.
- Use `inventory.py verify` to re-check stored artifacts before reusing them. Run it
  before any comparison.
- Hashes and manifests may be committed. The artifact bytes never are
  (`.gitignore` excludes `*.pup`, `*.bin`, `*.elf`, `data/pup/`, `data/extracted/`,
  `experiments/*/artifacts/`).

## 4. File inventory

```bash
python3 tools/inventory.py inventory /path/outside/repo/PS5UPDATE.PUP \
  --out data/manifests/<date>-<label>.json \
  --label "official PUP, download 1" \
  --source-id sony-ps5-updates \
  --acquired-via "Sony support page, browser download" \
  --acquired-at 2026-12-04T00:00:00Z \
  --claimed-version 14.23
```

- The tool refuses to write a manifest inside the directory it inventories.
- It records symlinks as links and never follows them.
- Directories are walked in sorted order, so manifests diff cleanly.
- Measured cost: about 8.6 s and about 20 MB RAM per 200 MB on this host.
  That is roughly 50 s for a 1.1 GB PUP.

## 5. Static file-format identification

- Generic, publicly specified signatures only (`inventory.py signatures`). Examples:
  ELF, gzip, xz, zstd, zip, SquashFS, ISO 9660, and a FAT/exFAT boot sector. Each
  entry carries its specification reference.
- **Console-specific magic numbers are deliberately absent.** Add one only together
  with a registered source id (grade B or better) in the reference column. An
  unrecognised file is reported as `unknown`, which is a correct result.
- Entropy is reported per file and per 64 KiB block:
  - High entropy (at least 7.9 bits/byte) means compressed **or** encrypted. The two
    cannot be told apart by entropy alone, so do not write "encrypted" from entropy.
  - Low or zero entropy blocks are padding or structured data.
- `head_hex` (first 16 bytes) is recorded for later comparison. It is not
  interpreted.

## 6. Research notes

Use `docs/methodology/templates/research-note.md`. One note per question, dated.
Every note separates:
- **Observation** (what a tool printed, with a manifest hash);
- **Interpretation** (graded A–D/H);
- **Next falsifiable step**.

## 7. Evidence provenance

Each result must trace back along this chain:

```
claim → research note → manifest (sha256 of the manifest file) → artifact sha256
      → acquisition record (source id, method, UTC time) → sources/sources.json entry
```

A broken link anywhere means the claim stays at its source grade or `unknown`.
Corrections are appended to `sources/history/*.jsonl`, never edited in place.

## 8. Reproducibility

- Every experiment directory has `README.md` (pre-registered), `repro.sh`, and
  `artifacts/` (git-ignored).
- `repro.sh` prints tool versions and the UTC date, and takes inputs as arguments.
  It never downloads anything.
- A result counts when `inventory.py verify` passes on the stored artifacts **and**
  a second run of `repro.sh` produces the same digests. Report `n/N`.
- `make check` and `make test` must pass before a result is committed.

## 9. What this method does not cover

Decryption, signature bypass, extraction of protected filesystems, use of leaked
keys, and running anything on the console. All are out of scope (`SCOPE.md`).

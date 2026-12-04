# Firmware analysis pipeline

## Phase 0 — Baseline (do first)

1. Record the exact version string from the console UI.
2. Record model number and hardware revision.
3. Obtain the official update package through official channels.
4. Hash it (`sha256sum`) and record size and date.
5. Extract metadata only; do not redistribute the package.

Output: `data/firmware-matrix.csv` row moved from `unverified` to
`partially_verified`, with hashes in `data/`.

### 14.23-specific checklist

1. Console: **Settings → System → System Software → Console Information** (or the
   equivalent screen). Photograph and transcribe the version label and full build
   string exactly. Do not type an expected value.
2. Rear label: model number and hardware revision. Do not record the full serial.
3. Host browser: open
   `https://www.playstation.com/en-us/support/hardware/ps5/system-software/` and
   confirm manually whether `14.23` is listed. The page is dynamic; a text fetch is
   not sufficient. Record the date and a screenshot hash.
4. Download the official PUP twice from Sony, to separate paths. Hash both. If the
   hashes differ, stop.
5. Store the PUP outside Git and, if the host is tight on space, on external
   storage. The current host had ~13 GB free; a PUP plus extraction can exceed it.
6. Update the CSV and database only with measured values. `partially_verified`
   requires the console string and the PUP hash to agree.
7. Do not run a public exploit on the unit. Phase 0 is capture only.

Template: `experiments/EXP-0001-baseline-14-23/`.

## Phase 1 — Triage

Method and tooling: `docs/methodology/firmware-inventory.md` (`tools/inventory.py`,
read-only). Pre-registered experiment: `experiments/EXP-0002-pup-container-triage/`.

- Identify container format, compression, encryption, and signature blocks.
- Use `file`, entropy plots, `binwalk`, and hex inspection.
- Record offsets and structures in an experiment directory.

## Phase 2 — Extraction

- Extract filesystems and binaries into `data/extracted/` (git-ignored).
- Build a component inventory: kernel, loaders, hypervisor, drivers, userland.
- Hash each component; commit only hashes and metadata.

## Phase 3 — Static analysis

- Load binaries in Ghidra or rizin.
- Recover symbols via signatures, strings, and known FreeBSD structures.
- Map syscall tables, ioctl handlers, device nodes, and parsers.
- Note every hypothesis with an address/offset reference.

## Phase 4 — Differential analysis

- Compare 14.23 against adjacent versions.
- Changed functions are the highest-yield lead source.
- Record candidate functions in the vuln ledger as `lead`, not `vulnerability`.

## Phase 5 — Dynamic / fuzzing

- Emulate isolated components where possible (QEMU/Unicorn).
- Fuzz parsers with AFL++/libFuzzer and sanitizers.
- A crash is a **bug**, not an exploit. Record triage separately.

## Phase 6 — Write-up

- Every experiment gets `README.md`, `artifacts/`, `repro.sh`.
- Negative results are published in the repo.

## Rules

- Never commit firmware images, keys, or extracted copyrighted code.
- Never describe a crash as a vulnerability without a triage note.
- Always attach the firmware build string to a result.

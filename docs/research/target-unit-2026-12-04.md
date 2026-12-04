# Target unit profile — 2026-12-04

**Status:** owner-reported observation, grade **D**. Not independently verified.

> The canonical, current profile is `docs/device-profile.md`. This note is kept as
> the detailed evidence and capture-plan record for 2026-12-04.

## Reported values

| Field | Value | Source | Grade |
|---|---|---|---|
| Manufacturer | Sony Interactive Entertainment | Owner report | D |
| Model | **CFI-1216A** | Owner report, 2026-12-04 | D |
| Edition | Disc | Owner report, 2026-12-04 | D |
| Firmware label | **14.23** | Owner report, 2026-12-04 | D |
| Full build string | not captured | — | U |
| Release date of 14.23 | not verified | — | U |
| Die / board revision | not captured | — | U |
| Kernel version | not captured | — | U |
| Hypervisor version | not captured | — | U |
| Serial number | deliberately not recorded | — | — |

Registry entry: `owner-observation-2026-12-04` in `sources/sources.json`.
Firmware row: `data/firmware-matrix.csv` and the `firmware` table.

## What this establishes

- The owner states that the unit is a **CFI-1216A Disc Edition**.
- The owner states that the console reports firmware **14.23**.
- Those two facts are now the project's working target, so experiments can be
  pre-registered against a named model instead of an anonymous unit.

## What this does **not** establish

- It does **not** confirm that 14.23 exists as an official Sony release. Sony's
  version page is rendered dynamically; no static capture has confirmed it.
- It does **not** provide the full build string, which is the value a vulnerability
  claim must bind to.
- It does **not** identify the die/board revision. `CFI-1216A` is a retail model
  number, not an APU stepping or board revision.
- It does **not** say anything about vulnerability status. No public chain retrieved
  for this project covers 14.23.
- It is **not** independently verified. It is one first-hand report.

## Promotion path

| Current | Becomes | Requirement |
|---|---|---|
| `D/investigating` | `partially_verified` | EXP-0001: on-console version + build string photographed/transcribed, model label confirmed, two matching official PUP hashes |
| `partially_verified` | `verified` | Independent corroboration of the same build/PUP hash, or a second reproducible capture |

Promotion requires measured values. Do not fill the build string or hashes with
expected values.

## Capture checklist (EXP-0001)

1. **Settings → System → System Software → Console Information** (or equivalent).
   Photograph the screen. Transcribe the version label and full build string exactly.
2. Confirm the rear-label model reads `CFI-1216A`. Record the model only; do not
   record the full serial.
3. Record any board/die revision marking that is visible without disassembly. If
   none is visible, leave the field empty rather than guessing.
4. On the host, open Sony's official system-software page in a browser and check
   manually whether `14.23` is listed. Record date and screenshot hash.
5. Download the official PUP twice to separate paths; hash both with SHA-256. If
   the hashes differ, stop and treat the download as unreliable.
6. Update the CSV and database with `tools/firmware_db.py update-firmware`.
7. Do not install an update, attach a PSN account, or run an exploit during capture.

## Related records

- `docs/architecture/hardware.md` — hardware baseline and target section.
- `data/firmware-matrix.csv` — machine-readable row.
- `experiments/EXP-0001-baseline-14-23/` — pre-registered capture experiment.
- `docs/research/lead-verification-2026-12-04.md` — public-chain coverage.

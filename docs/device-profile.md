# Device profile — target PlayStation 5

**Profile date:** 2026-12-04
**Status:** owner-confirmed observation, **not independently verified**

> This profile describes the research target only. No connection to, configuration
> change of, or software installation on the console was performed to produce it.
> No firmware file was downloaded.

## Reported hardware and firmware

| Field | Value | Basis | Verification |
|---|---|---|---|
| Manufacturer | Sony Interactive Entertainment | Owner report | Owner-confirmed |
| Product | PlayStation 5 | Owner report | Owner-confirmed |
| Edition | Disc Edition | Owner report | Owner-confirmed |
| Model | **CFI-1216A** | Owner report, 2026-12-04 | Owner-confirmed |
| Firmware label | **14.23** | Owner report, 2026-12-04 | Owner-confirmed |
| Research date | 2026-12-04 | Project record | Confirmed |
| Research host OS | Ubuntu 24.04.5 LTS | `/etc/os-release` | Confirmed locally |

## Unknown fields (not guessed)

| Field | State | Why it matters |
|---|---|---|
| Firmware build identifier / full build string | **unknown** | A vulnerability claim must bind to the exact build, not just the label |
| Firmware release date | **unknown** | Sony's page renders versions dynamically; no static confirmation |
| Hardware / die revision | **unknown** | `CFI-1216A` is a retail model number, not an APU stepping or board revision |
| Board revision markings | **unknown** | Requires physical inspection; not performed |
| Kernel version | **unknown** | Not read from the console |
| Hypervisor version | **unknown** | Not read from the console |
| Region / SKU suffix details | **unknown** | Only the model string is reported |
| Serial number | **deliberately not recorded** | Privacy; not needed for baseline research |
| PUP SHA-256 | **not captured** | No firmware download was permitted for this task |

## Evidence status

| Claim | Grade | Meaning |
|---|---|---|
| Target is a PS5 Disc Edition, model CFI-1216A | **D** | First-hand owner report; not independently verified |
| Target reports firmware 14.23 | **D** | First-hand owner report; not independently verified |
| 14.23 is an official Sony release | **U** | No static vendor confirmation retrieved |
| Any public exploit covers 14.23 | **U** | **UNKNOWN / NOT VERIFIED.** No verified public artifact or claim covers 14.23; the 2026-11-27/28 video claim is unverified. This is not a safety claim. |

The registry source is `owner-observation-2026-12-04` in
`sources/sources.json`. Under `docs/methodology/evidence-grading.md`, an
unverified observation is grade **D** until corroborated by a reproducible
capture (EXP-0001).

## What the model number does and does not establish

- **Does:** identify the retail configuration reported by the owner, so later
  captures can be tied to a named model.
- **Does not:** identify the APU stepping, board revision, boot ROM version,
  southbridge, or hypervisor configuration.
- **Does not:** imply that any particular firmware vulnerability applies.
  Model and vulnerability status are independent questions.

## Constraints observed for this baseline

- The console was not connected to, queried, or modified.
- No firmware/PUP file was downloaded.
- No software was installed.
- No exploit, jailbreak, payload, or security-bypass work was performed.
- Existing research files were not deleted; this profile adds a canonical record
  and links to the earlier detailed note.

## Promotion path

| Current | Next state | Requirement |
|---|---|---|
| `unverified` (owner-confirmed) | `partially_verified` | EXP-0001 captures the on-console version/build string and the model label; two official PUP hashes agree (if downloads are later authorized) |
| `partially_verified` | `verified` | Independent corroboration of the same build/PUP hash or a second reproducible capture |

Until then, the database row stays `unverified` and unknown fields stay empty.

## Related records

- `docs/research/baseline-2026-12-04.md` — dated baseline research entry.
- `docs/research/target-unit-2026-12-04.md` — detailed evidence and capture plan.
- `docs/architecture/hardware.md` — generic hardware baseline + target section.
- `data/firmware-matrix.csv` — machine-readable firmware row.
- `experiments/EXP-0001-baseline-14-23/` — pre-registered capture experiment.
- `reports/device-baseline.md` — summary and unresolved questions.

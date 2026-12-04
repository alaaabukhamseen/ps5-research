# PS5 hardware — documented baseline

Confidence tags follow `docs/methodology/evidence-grading.md`.

| Property | Value | Source | Confidence |
|---|---|---|---|
| SoC | Custom AMD APU, CPU + GPU on one die | `wikipedia-ps5` (cites Sony/Digital Foundry) | C |
| CPU | 8-core AMD Zen 2, 16 threads, variable up to 3.5 GHz | `wikipedia-ps5` | C |
| GPU | AMD RDNA 2, 36 CUs, up to 2.23 GHz, ~10.28 TFLOPS | `wikipedia-ps5` | C |
| Memory | 16 GB GDDR6, 256-bit, 448 GB/s, unified CPU/GPU | `wikipedia-ps5` | C |
| Internal storage | Custom 12-channel NVMe, 825 GB, 5.5 GB/s raw | `wikipedia-ps5` | C |
| Decompression | Hardware block supporting zlib and Oodle Kraken | `wikipedia-ps5` | C |
| PSU | 350 W internal | `wikipedia-ps5` | C |
| PS5 Pro GPU | 60 CUs, 2.35 GHz, ~18.05 TFLOPS, 2 TB | `wikipedia-ps5` | C |

**Why C, not B:** the cited source is Wikipedia, a tertiary summary. Under
`docs/methodology/evidence-grading.md`, a tertiary source is C. These values become
B only when the underlying Sony/Digital Foundry documents are retrieved and
recorded. The values themselves are widely repeated and unlikely to be wrong; the
grade is about the evidence chain, not plausibility.

## Target unit (owner-reported, grade D)

| Field | Value | Basis |
|---|---|---|
| Model | **CFI-1216A** | Owner report, 2026-12-04 |
| Edition | Disc | Owner report, 2026-12-04 |
| Firmware label | **14.23** | Owner report, 2026-12-04 |
| Full build string | **not captured** | EXP-0001 pending |
| Die / board revision | **not captured** | EXP-0001 pending |
| Serial number | **not recorded** | privacy; do not store |

Source: `owner-observation-2026-12-04` (grade **D**). This is a first-hand owner
report, not an independently verified fact. It becomes `partially_verified` only
when EXP-0001 records the on-console version/build string and the owner manually
confirms the model label. The full profile is
`docs/device-profile.md` (detailed capture plan:
`docs/research/target-unit-2026-12-04.md`).

**Model number ≠ hardware revision.** `CFI-1216A` is a retail model/configuration
identifier. It does not establish the APU stepping, board revision, southbridge
part, boot ROM version, or hypervisor configuration. Do not infer vulnerability
status from the model number.

## Security-relevant blocks (to locate and document)

These are **research targets**, not claims about implementation:

- Boot ROM (immutable, on-die)
- Secure processor / southbridge
- Hypervisor
- AMD SVM / nested page tables (NPT)
- GPU command processor and firmware
- I/O MMU / DMA remapping
- eFuse / key storage
- Update verification path

## What is *not* documented here

- Exact die markings and revision mapping (must be read from your unit).
- Southbridge part number and firmware.
- Whether a discrete security processor exists and how it is isolated.
- Debug interface availability (UART/JTAG) on retail boards.

Each of these is an open task, not a fact.

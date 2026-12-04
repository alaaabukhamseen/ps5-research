# PS5 hardware — documented baseline

Confidence tags follow `docs/methodology/evidence-grading.md`.

| Property | Value | Source | Confidence |
|---|---|---|---|
| CPU | AMD Zen 2 (x86-64), 8 cores / 16 threads, variable frequency up to 3.5 GHz | `sony-ps5-specs-2020` | **A** |
| GPU | AMD RDNA 2-based, ray-tracing acceleration, variable frequency up to 2.23 GHz, 10.3 TFLOPS | `sony-ps5-specs-2020` | **A** |
| GPU compute units | 36 CUs | `wikipedia-ps5` (not stated by Sony's spec post) | C |
| Memory | 16 GB GDDR6, 448 GB/s | `sony-ps5-specs-2020` | **A** |
| Memory bus / sharing | 256-bit, unified CPU/GPU | `wikipedia-ps5` | C |
| Internal storage | 825 GB SSD, 5.5 GB/s raw read | `sony-ps5-specs-2020` | **A** |
| Storage controller | Custom 12-channel NVMe | `wikipedia-ps5` | C |
| SoC | Custom AMD APU, CPU + GPU on one die | `wikipedia-ps5` | C |
| Decompression | Hardware block supporting zlib and Oodle Kraken | `wikipedia-ps5` | C |
| PSU | 350 W internal | `wikipedia-ps5` | C |
| PS5 Pro GPU | 60 CUs, 2.35 GHz, ~18.05 TFLOPS, 2 TB | `wikipedia-ps5` | C |

**Grades.** Rows marked **A** are stated on Sony's own 2020-03-18 spec post
(retrieved 2026-12-04). Rows marked C come only from Wikipedia, a tertiary
summary. Sony's post does not state them. Wikipedia cites Digital Foundry for most
of them, but that article refused automated fetching, so it was not retrieved.
Wikipedia's "~10.28 TFLOPS" and Sony's "10.3 TFLOPS" agree within rounding.

**No security hardware is stated by any retrieved vendor source.** Sony's spec post
says nothing about a secure processor, encryption, or signing hardware. Every
hardware security statement in this repository is still C (model) or H (hypothesis).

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

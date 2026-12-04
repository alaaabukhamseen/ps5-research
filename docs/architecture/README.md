# Architecture documentation — Phase 5 coverage map

**Updated:** 2026-12-04. Grades: A vendor · B credited researcher · C community or
generic model · D unverified · H project hypothesis · U unknown. No row is a claim
about firmware **14.23** unless it says so. 14.23 remains **UNKNOWN / NOT VERIFIED**.

| Topic | Where | Strongest public fact (grade, source id) | Biggest open gap |
|---|---|---|---|
| Orbis OS foundations | `software-stack.md`, `security-architecture.md` §6 | Kernel syscall interface used by `libkernel` (B, `relapse-ntfargo`, `bdj-jb-relapse`) | FreeBSD lineage is C. Sony's OSS notice (`sony-ps5-oss`) does not list FreeBSD |
| CPU / APU | `hardware.md` | Zen 2 8C/16T up to 3.5 GHz, RDNA 2 up to 2.23 GHz, 16 GB GDDR6 448 GB/s, 825 GB SSD (A, `sony-ps5-specs-2020`) | CU count, bus width, SSD channels, decompression still C. No AMD primary document for SVM/NPT (`amd-zen` is a product page, `amd-rdna` has no URL) |
| Secure boot | `boot-chain.md`, `security-architecture.md` §4 | Hypervisor loaded in a separate region from 3.00 (B, `hardwear-byepervisor`) | Boot ROM, loader, and key-hierarchy details are all C or H |
| Trust boundaries | `security-architecture.md` §2 | WebKit/JSC are shipped components (A, `sony-ps5-oss`) | Network, USB, Bluetooth, and media-parser boundaries have no PS5 disclosure |
| Hypervisor | `security-architecture.md` §5, `memory-protection.md` | SVM/NPT/VMCB/GMET roles (B, `hardwear-byepervisor`); S3-resume NPT path ≤13.60 (B, `byepervisor-reborn`) | 14.23 hypervisor configuration (H-H1…H-H4) |
| Userland / kernel separation | `security-architecture.md` §6–7 | WebKit payload runs as uid 1 without kernel access (B, `galberik-userland`) | 14.23 sandbox and syscall filter (H) |
| Hardware security components | `hardware.md` § Security-relevant blocks | None at A/B. Secure processor, fuses, and IOMMU are research targets | Whether a discrete security processor exists (H) |
| System software update | `update-architecture.md` | PUP delivery, USB layout, Safe Mode options (A, `sony-ps5-updates`, `sony-ps5-support-hub`) | Signature location, anti-rollback, encryption (H-U1…H-U5) |
| DevKit / TestKit | `devkit-testkit.md` | None. The partner portal is empty publicly (U, `playstation-partners`) | Kit trust model (H-D1…H-D3) |

## Rules for this directory

1. Every factual row names a source id that exists in `sources/sources.json`. This is
   checked by `make check`.
2. A generic console-design pattern is graded C and labelled "model". It is never
   B or A for the PS5.
3. Mechanism is not configuration. A documented mitigation on 13.60 says nothing
   about 14.23.
4. Hypotheses carry an `H-` id and a stated way to falsify them.

## Recommended next work (Phase 5 → 6)

- Done 2026-12-04 for the values Sony states (`sony-ps5-specs-2020`). Remaining C rows
  need the Digital Foundry 2020-03-18 article, which refused automated fetching.
  Retrieve it manually in a browser.
- Register an AMD primary document for SVM/NPT, such as the AMD64 Architecture
  Programmer's Manual, Vol. 2, to anchor the mechanism descriptions.
- Phase 6 is done: `docs/methodology/firmware-inventory.md`.

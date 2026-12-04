# Official development environments (DevKit / TestKit)

**Phase:** 5 (architecture). **Written:** 2026-12-04.
**Status:** largely **unknown** from public primary sources. This document mainly
records why so little is known, so that community claims are not promoted by default.

## 1. What a primary source says (A/U)

| Item | Finding | Source | Grade |
|---|---|---|---|
| Developer portal | `partners.playstation.net` exists. Its public page shows only the title "PlayStation® Partners". It gives no public description of hardware, eligibility, or kits | `playstation-partners` (retrieved 2026-12-04) | U |
| Retail support pages | Sony's PS5 support pages describe retail update and Safe Mode flows only | `sony-ps5-updates`, `sony-ps5-support-hub` | A |

**No public Sony document retrieved by this project describes PS5 DevKit or TestKit
hardware, firmware, or security differences.**

## 2. Secondary and tertiary mentions (C/D)

- `wikipedia-ps5` (C) mentions industry reports that Sony studios had a devkit version
  of the PS5 Pro by September 2023. It cites The Verge (2024-03-15) and Eurogamer
  (2024-03-19). This project has **not** retrieved those articles. The claim is about
  the existence of a Pro devkit, not about its architecture.
- Community wikis (`psdevwiki-ps5`, C) are commonly used for devkit and testkit naming
  and model numbers. They returned HTTP 403 to automated fetch on 2026-12-04 and are
  **not** cited for any fact here.

## 3. Generic model (C — console industry pattern, not a PS5 fact)

| Kind | Typical purpose | Typical security difference (unverified for PS5) |
|---|---|---|
| DevKit | Building and debugging titles; extra memory and debugging interfaces | Runs developer-signed code; debugger attach |
| TestKit | QA of retail-like builds | Closer to retail; may run submission builds |
| Retail | Consumer unit | Runs only retail-signed code |

## 4. Why this matters to the research

- Several public PS5 chains show a **Debug Settings** menu after exploitation. The
  2026-11-28 relay post claims this too (lead 15, D). This is a retail-unit
  post-exploitation UI state. It is **not** evidence that the unit became a DevKit.
- The security difference between kit types is a trust-model question. Is
  development signing a separate key hierarchy? Are kits fused differently? These
  are open questions with no primary source.

## 5. Hypotheses (H)

| ID | Hypothesis | Evidence needed |
|---|---|---|
| H-D1 | DevKits use a separate signing hierarchy from retail | Primary disclosure |
| H-D2 | Kit type is fixed in hardware (fuses), not switchable by software | Primary disclosure |
| H-D3 | Debug Settings visible on an exploited retail unit is a software flag, not a kit conversion | Credible researcher write-up (B) |

## 6. Boundaries

This project does not acquire, emulate, or impersonate development hardware or
credentials. It does not use partner-portal material, and it does not convert retail
units.

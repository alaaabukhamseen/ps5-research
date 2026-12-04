# Research status dashboard

_Generated 2026-12-04T11:51:33Z by `tools/dashboard.py` from the database and registry. Do not edit by hand; run `make dashboard`._

## Firmware 14.23 verdict: **UNKNOWN / NOT VERIFIED**

Absence of a published exploit is not evidence of immunity. The verdict changes only with new, reproducible evidence (`tools/consistency.py: check_central_conclusion`).

## Target

| Version | Model | Build string | Hardware rev | Status | Source |
|---|---|---|---|---|---|
| 14.23 | CFI-1216A | not captured | not captured | unverified | owner-observation-2026-12-04 |

## Counts

| Sources | Leads | Ledger entries | Experiments | Quality-gate errors |
|---|---|---|---|---|
| 35 | 15 | 4 | 2 | 0 |

## Evidence grades of sources

| Type | A | B | C | D | U | Ceiling |
|---|---|---|---|---|---|---|
| community |  |  | 1 |  |  | C |
| owner_observation |  |  |  | 1 |  | D |
| researcher |  | 10 |  |  |  | B |
| social |  |  |  | 2 |  | D |
| standard | 2 |  |  |  |  | A |
| tertiary |  |  | 6 |  |  | C |
| tool |  | 4 |  |  |  | B |
| vendor | 6 |  | 1 |  | 1 | A |
| video |  |  |  | 1 |  | D |

## Source verification

- Reachable at last check: **32/33** sources with a URL (checked 2026-12-04T11:33:42Z … 2026-12-04T11:34:14Z)
- Failed at last check: `psdevwiki-ps5` (403)
- No URL to fetch: `amd-rdna`, `owner-observation-2026-12-04`
- Has a URL but never fetched (run `make verify`): none
- Content changed between fetches: 22 source(s). Dynamic pages change routinely; a change is a prompt to re-read, not evidence of anything.
- An HTTP 200 proves retrieval, not truth.

## Leads (pointers, not vulnerabilities)

Sources: **bold** = primary; (s) supports, (c) context, (x) contradicts.

| ID | Title | Type | Grade | Status | Sources |
|---|---|---|---|---|---|
| 1 | Orbis OS is FreeBSD-derived | hypothesis | C | investigating | **wikipedia-ps5**, sony-ps5-oss (c) |
| 2 | Hypervisor mediates privileged operations | hypothesis | B | supported | **hardwear-byepervisor**, byepervisor-reborn (s) |
| 3 | ps5-payload-dev provides post-exploitation tooling | public_artifact | B | supported | **ps5-payload-dev** |
| 4 | PPPwn is a PS4 exploit, not PS5 | public_artifact | B | supported | **theofficialflow-pppwn** |
| 5 | BD-J sandbox escape research on PS5 | public_artifact | B | supported | **bdj-jb5**, bdj-jb (s), bdj-jb-relapse (s) |
| 6 | WebKit userland chains on PS5 | public_artifact | B | supported | **galberik-userland** |
| 7 | Boot ROM is immutable and anchors trust | hypothesis | C | investigating | none |
| 8 | Firmware 14.23 has a verified public entry point | research_question | U | investigating | bdj-jb (c), bdj-jb-relapse (c), byepervisor-reborn (c), galberik-userland (c), hardwear-byepervisor (c), mansour-1423-demo (c), notebookcheck-14-22 (c), notebookcheck-prolapse (c), relapse-ars (c), toms-rom-keys (c) |
| 9 | Target unit is CFI-1216A (Disc Edition) on firmware 14.23 | observation | D | investigating | **owner-observation-2026-12-04** |
| 10 | Relapse covers PS5 firmware up to 13.6 | public_artifact | B | supported | **relapse-ntfargo**, bdj-jb-relapse (s), relapse-ars (s) |
| 11 | Byepervisor-Reborn covers firmware 6.xx-13.60 | public_artifact | B | supported | **byepervisor-reborn** |
| 12 | Prolapse failed on 14.00/14.10 hardware | rumor | C | inconclusive | **notebookcheck-prolapse** |
| 13 | 14.22 game dump is not a 14.22 jailbreak | public_artifact | C | supported | **notebookcheck-14-22** |
| 14 | PS5 BootROM keys were reported leaked | public_artifact | C | supported | **toms-rom-keys** |
| 15 | 2026-11-27/28 PS5 14.23 WebKit demo claim | rumor | D | inconclusive | **mansour-1423-demo**, f0il-1423-webkit-demo (s), soflysojoe-1423-relay (s), solverealm-1423-demo (c) |

## Vulnerability ledger

`not_affected` means outside the discloser's stated range or patch (`vuln-ledger/README.md`). It is **not** a safety verdict. No entry has been reproduced by this project.

| ID | Title | Affected (as stated) | 14.23 | Grade | Status |
|---|---|---|---|---|---|
| PS5-VULN-0001 | Relapse aio_multi_wait mode-0 waiter use-after-free | PS5 firmwares up to and including 13.42 (offset tables 7.00-13.60) | not_affected | B | unverified |
| PS5-VULN-0002 | WebKit CSSFontFace lifetime use-after-free (Galberik) | firmware 13.60 through 14.10 | not_affected | B | unverified |
| PS5-VULN-0003 | Byepervisor hypervisor bugs (firmware 2.50 and lower) | 2.50 firmwares and lower | not_affected | B | unverified |
| PS5-VULN-0004 | Byepervisor-Reborn S3-resume NPT/hypercall bug | 6.xx-13.60; fully supported 13.60/13.20, 13.00 untested | not_affected | B | unverified |

## Experiments

| Slug | Status | Result |
|---|---|---|
| EXP-0001-baseline-14-23 | planned | pending |
| EXP-0002-pup-container-triage | planned | pending |

## Open hypotheses in architecture docs

| Document | Distinct H- ids |
|---|---|
| `docs/architecture/README.md` | 6 |
| `docs/architecture/devkit-testkit.md` | 3 |
| `docs/architecture/security-architecture.md` | 21 |
| `docs/architecture/update-architecture.md` | 5 |

## Informational findings (do not fail the gate)

- none

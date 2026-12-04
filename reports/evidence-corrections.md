# Evidence corrections — 2026-12-04 (Phase 4)

**Purpose:** correct the Phase 1–3 use of `disproven`, separate “outside published
support range” from “proven not vulnerable,” and record the 2026-11-27/28 PS5
14.23 WebKit demo claim as an unverified rumor.
**Target:** owner-reported PS5 **CFI-1216A**, firmware **14.23**.
**Method:** documentary review of public repository READMEs, press pages, and
social-post metadata. No exploit code was downloaded or executed; no console was
accessed or modified.
**Result:** the 14.23 public-entry-point question remains **UNKNOWN / NOT
VERIFIED**.

## 1. Why the correction was needed

The earlier audit used one verdict, `disproven`, for several different situations:

- a genuinely false cross-generation attribution (PPPwn on PS5);
- a public artifact whose stated support ends below 14.23;
- a discloser's statement that a bug was patched below 14.23;
- a private claim that was reported to have failed;
- simple absence of a public 14.23 chain.

Those are not equivalent. In particular, an artifact that supports firmware
≤13.60 says nothing by itself about whether the underlying bug survives on 14.23.
The corrected taxonomy is:

| Classification | What it does and does not mean |
|---|---|
| `confirmed_false_claim` | A specific claim is contradicted by retrieved evidence. It applies only to that claim. It is not a general safety verdict. |
| `outside_published_support_range` | The artifact's own stated support ends before 14.23. It does **not** prove the bug is fixed, absent, or unexploitable on 14.23. |
| `patched_per_documented_evidence` | The discloser states the bug/path is fixed below 14.23. Stronger than a range end, but still a literature claim, not an independent 14.23 test. |
| `unverified` | A claim exists, but no reproducible public artifact, write-up, offsets, or primary evidence was established. |
| `unknown` | No version-bound evidence either way. |
| `confirmed_identity_only` | Only the owner-reported model and firmware label are confirmed, at grade D. |

## 2. Lead corrections

| Lead | Prior label | Corrected classification | Basis | What remains unknown |
|---|---|---|---|---|
| L04 PPPwn is a PS4 exploit, not PS5 | `disproven (PS4)` | **Confirmed false claim** — only for the claim that PPPwn is a PS5/14.23 entry point | PPPwn README: PS4 PPPoE RCE, firmware 7.00–11.00; repository is PS4-only | Nothing about 14.23 safety; the PS4-only negative attribution is supported |
| L05 BD-J sandbox escape research on PS5 | `disproven` | **Outside published support range** | BD-JB5 ≤13.42; 13.60+ requires an existing jailbreak; BD-JB-Relapse offsets 7.00–13.60 | Whether the underlying BD-J bugs survive on 14.23 |
| L06 WebKit userland chains on PS5 (Galberik) | `disproven` | **Patched per documented evidence** | README claims 13.60–14.10 support, credits 14.00/14.10 device testing, and states 14.20+ is patched/unsupported | Whether the actual 14.23 WebKit build is patched; project did not reproduce or inspect it |
| L09 Relapse covers PS5 firmware up to 13.6 | `disproven` | **Outside published support range** | README: 7.00–13.60; Ars reports 14.00 patched the public path (secondary) | Whether any Relapse primitive survives on 14.23 |
| L10 Byepervisor-Reborn covers firmware 6.xx–13.60 | `disproven` | **Outside published support range** | README: 6.xx–13.60; 14.00 only “with modifications,” not provided | Whether the hypervisor bug survives on 14.23 |
| L11 Prolapse failed on 14.00/14.10 hardware | `disproven`; `public_artifact`; `supported` | **Unverified**; `rumor` / `inconclusive` | Notebookcheck quotes Jose Coixao: private `aio_multi_delete` attempt, no memory corruption on console, reported 14.20 patch | Original author post; whether the failure is reproducible; anything about 14.23 |
| L12 14.22 game dump | `unknown` | **Unverified** | Notebookcheck says a dump was claimed but a full 14.22 jailbreak is not established | Whether any 14.22/14.23 entry exists |
| L13 BootROM key leak | `unknown` | **Unverified** | Tom's Hardware: reported leak; the leak alone does not jailbreak a console | Whether the leak enables a practical 14.23 chain |
| L08 14.23 public entry point | `unknown` | **Unknown / not verified** | No retrieved public artifact or independently verified claim | The open question itself |
| L22 target identity | `confirmed (identity only)` | **Confirmed identity only** | Owner report, grade D | Build string, release date, die revision, PUP hash |

## 3. The 2026-11-27/28 WebKit demo claim

This is recorded separately as a rumor and is **not** a vulnerability-ledger entry.

| Field | Value |
|---|---|
| Original event post | Mansour (`@iiMansourrr`) on X, **2026-11-27T23:31:02Z**, text “14.23 ….” with video |
| Relay / second demonstration | Soflysojoe (`@soflysojoe`) on X, **2026-11-28T00:30:12Z**, claiming 14.23, browser execution, ELF loader on port 9021, Debug Settings |
| Reporting publication | f0il.com, **2026-11-30**, “Researchers Show a Private WebKit Jailbreak on PS5 Firmware 14.23, Sony's Latest, but No Public Release Is Planned” |
| Commentary publication | Solverealm (YouTube), **2026-11-30T04:29:34-08:00** |
| Claimed platform | PS5 firmware 14.23 |
| Public artifact | **None retrieved** — no write-up, source code, host page, offsets, checksum, or reproducible test |
| Release status | Private; the reporting article says no public release is planned |
| Evidence grade | **D** for the technical claim |
| Classification | **Unverified** |
| Ledger status | **Not added** |

The distinct dates matter: 2026-11-27 is the original post, 2026-11-28 is the
relay/second demonstration, and 2026-11-30 is when the reporting and commentary
were published. Do not collapse them into a single “publication date.”

The OneJailbreak article cited by f0il.com,
<https://onejailbreak.com/blog/ps5-14-23-jailbreak-via-webkit-demo/>, returned
HTTP 403 (Cloudflare challenge) to automated fetch on 2026-12-04 and was not
treated as retrieved evidence.

Page metadata, not video content, was checked on 2026-12-04: the Mansour post page
reports `@iiMansourrr`, description “14.23 ....”, and 2026-11-27T23:31:02Z; the
relay page reports 2026-11-28T00:30:12Z; the f0il article reports
2026-11-30T17:45:05-05:00; the Solverealm video reports 2026-11-30T04:29:34-08:00.
The videos were **not viewed**, and an HTTP 200 does not authenticate the technical
claim.

## 4. Source history preserved

Prior values were written before/while changing the records:

- `sources/history/corrections-2026-12-04.jsonl` — append-only JSONL with the prior
  and new values for L04, L05, L06, L09, L10, L11, the L12 and L13
  reclassifications (`unknown` → `unverified`), plus the four new rumor sources
  and the new rumor lead.
- The history file also records an ID reconciliation and three restatements: the
  earlier L09/L10/L11 entries used the audit labels as `id` values, while the live
  seed ids are 10/11/12. `title` is the stable key. The earlier records are
  preserved; the restatements bind the same prior/new values to the correct ids.
- `sources/classifications.json` — per-source claim class with an append-only
  `history` array for each entry.
- `sources/sources.json` — the new source records were appended; existing records
  were not overwritten.

No source record was deleted. The four existing vulnerability entries retain
their substantive vulnerability data and gained Phase 4 classification rows;
the rumor was not added to the ledger.

## 5. What this correction does not claim

- It does **not** claim that 14.23 is patched, immune, or safe.
- It does **not** claim that any public chain works on 14.23.
- It does **not** claim that the 2026-11-27/28 video is fake; it says the claim is
  unverified and no public artifact was retrieved.
- It does **not** claim that the owner-reported firmware is wrong; it keeps the
  identity at grade D until EXP-0001 captures the build string and PUP hash.

## 6. Remaining unknowns

1. Full 14.23 build string and official release date.
2. Die/board revision and kernel/hypervisor versions of the target unit.
3. Official PUP SHA-256 for the installed firmware.
4. Primary BootROM documentation; the key leak is only a press report.
5. The original Prolapse author post and any reproducible detail.
6. The access-restricted WebKit bug 312202.
7. Any independent reproduction of a public chain on hardware, or of the
   2026-11-27/28 14.23 video claim.

Until one of these is resolved with evidence that satisfies
`docs/methodology/evidence-grading.md`, the 14.23 conclusion stays **UNKNOWN /
NOT VERIFIED**.

## 7. Addendum — 2026-12-04 (label-to-id reconciliation)

Earlier sections are kept as written. Section 2 uses audit labels that do not equal
database ids. Lead **titles** are the stable key:

| Label in section 2 | DB `lead.id` | Title |
|---|---|---|
| L09 | 10 | Relapse covers PS5 firmware up to 13.6 |
| L10 | 11 | Byepervisor-Reborn covers firmware 6.xx-13.60 |
| L11 | 12 | Prolapse failed on 14.00/14.10 hardware |
| L12 | 13 | 14.22 game dump is not a 14.22 jailbreak |
| L13 | 14 | PS5 BootROM keys were reported leaked |
| L08 | 8 | Firmware 14.23 has a verified public entry point |
| L22 | 9 | Target unit is CFI-1216A (Disc Edition) on firmware 14.23 |

Leads 13 and 14 keep DB status `supported`, because each title states a narrow claim
that the cited article does support: a dump is not a jailbreak, and a leak was
reported. The classification `unverified` in section 2 applies to the broader
question of whether either event gives a 14.23 entry point. The schema has no
`unverified` lead status, so no new enum value was invented.

The four ledger entries keep `firmware_14_23 = not_affected`, with the meaning
defined in `vuln-ledger/README.md`: outside the discloser's stated range or patch.
It is **not** a safety verdict. Changing this value needs owner approval
(`reports/phase4-validation-2026-12-04.md` §3).

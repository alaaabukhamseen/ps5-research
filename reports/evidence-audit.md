# Evidence audit — 15 lead records

**Audit date:** 2026-12-04 (Phase 4 classification correction)
**Scope:** all 15 rows in the `lead` table — 14 research/artifact/hypothesis/rumor
leads plus 1 owner observation.
**Question:** what does each retrieved source actually establish, and does it
establish anything about firmware **14.23**?

**Bottom line:** **no retrieved public artifact and no independently verified
claim establishes a public entry point on 14.23.** The correct verdict for the
14.23 entry-point question remains **UNKNOWN / NOT VERIFIED**. Several public
chains stop below 14.23; one WebKit chain reports a 14.20+ patch; one private
attempt is reported to have failed; and a 2026-11-27/28 video claim is
unverified. None of those facts proves that 14.23 is patched, immune, or safe.

No exploit code, payload, or repository was cloned, downloaded, or executed. No
console was accessed or modified. Sources were read through public web pages and
repository metadata/README text. Grades follow
`docs/methodology/evidence-grading.md`.

## 1. How to read the verdicts

Phase 4 replaces the overbroad `disproven` label. “Outside the published support
range” is not the same as “proven not vulnerable.”

| Classification | Meaning in this audit |
|---|---|
| **confirmed false claim** | A specific claim is contradicted by retrieved evidence. Applied only to that claim, not to the whole source and not to 14.23 safety. |
| **outside published support range** | The artifact's own stated support ends before 14.23. This does **not** prove the underlying bug is fixed, absent, or unexploitable on 14.23. |
| **patched per documented evidence** | The discloser states the specific bug or path is fixed at a version below 14.23. Stronger than a range statement, but still a literature claim; it is not an independent 14.23 test. |
| **unverified** | A claim exists but no reproducible public artifact, write-up, offsets, or primary evidence was established. Includes press, social-post, and video claims. |
| **unknown** | No version-bound evidence either way. The source may support an architecture fact or a general statement without establishing 14.23 impact. |
| **confirmed identity only** | Only the reported target identity (model and firmware label) is confirmed, at grade D. This is not a vulnerability finding. |

The `firmware_14_23=not_affected` value in the vulnerability ledger uses the same
narrow meaning: the discloser's stated range ends before 14.23, or the discloser
states a patch below 14.23. It is **not** a safety claim and does not mean the bug
was tested on 14.23.

## 2. Verdict summary

| # | Lead | Platform | Stated coverage | What the evidence proves | Grade | 14.23 classification |
|---|---|---|---|---|---|---|
| 1 | Orbis OS is FreeBSD-derived | PS5 | not version-bound | hypothesis only | C | **unknown** |
| 2 | Hypervisor mediates privileged operations | PS5 | bugs ≤2.50; architecture early FW | architecture disclosure | B | **unknown** |
| 3 | ps5-payload-dev provides post-exploitation tooling | PS5 | version-agnostic, post-exploitation | artifact | B | **unknown** |
| 4 | PPPwn is a PS4 exploit, not PS5 | PS4 | 7.00–11.00 | artifact; PS4-only | B | **confirmed false claim** (cross-attribution only) |
| 5 | BD-J sandbox escape research on PS5 | PS5 | ≤13.42; offsets 7.00–13.60 | artifact + kernel port | B | **outside published support range** |
| 6 | WebKit userland chains on PS5 | PS5 | claimed 13.60–14.10; 14.20+ patched | artifact, userland-only | B | **patched per documented evidence** |
| 7 | Boot ROM is immutable and anchors trust | PS5 | not version-bound | hypothesis only | C | **unknown** |
| 8 | Firmware 14.23 has a verified public entry point | PS5 | 14.23 | none | U | **unknown / not verified** |
| 9 | Relapse covers PS5 firmware up to 13.6 | PS5 | 7.00–13.60 | artifact + public chain | B | **outside published support range** |
| 10 | Byepervisor-Reborn covers firmware 6.xx–13.60 | PS5 | 6.xx–13.60; 14.00 only with mods, not provided | artifact + vulnerability | B | **outside published support range** |
| 11 | Prolapse failed on 14.00/14.10 hardware | PS5 | 14.00/14.10 private attempt; reported 14.20 patch | private claim via press | C | **unverified** |
| 12 | 14.22 game dump is not a 14.22 jailbreak | PS5 | 14.22 | press claim only | C | **unverified** |
| 13 | PS5 BootROM keys were reported leaked | PS5 | root of trust; not version-bound | press report | C | **unverified** |
| 22 | Target unit is CFI-1216A on firmware 14.23 | PS5 | 14.23 | owner observation | D | **confirmed identity only** |
| 70 | 2026-11-27/28 PS5 14.23 WebKit demo claim | PS5 | claimed 14.23 | social video + press report; no artifact | D | **unverified** |

**Counts:** 15 leads — 0 with a verified 14.23 entry point; 3 outside a published
support range; 1 patched per documented evidence; 1 confirmed false claim (the
PPPwn cross-attribution only); 4 unverified; 1 confirmed identity only; 5 unknown
or open. Grade distribution: B = 7, C = 5, U = 1, D = 2.

Lead labels below (L01…L13, L22, L70) are the identifiers used in this audit.
L22 and L70 were the live `lead.id` values before the Phase 4 seed rebuild; a fresh
seed assigns different autoincrement ids (currently observation 9, rumor 15), so the
title is the stable key.

## 3. Lead-by-lead evidence records

### L01 — Orbis OS is FreeBSD-derived

- **Source:** `wikipedia-ps5` — Wikipedia, “PlayStation 5,”
  <https://en.wikipedia.org/wiki/PlayStation_5>; retrieved 2026-12-04.
- **Author / date:** Wikipedia contributors; no fixed publication date.
- **Platform / coverage:** PS5; not version-bound.
- **What it proves:** a tertiary hardware summary (custom AMD APU, Zen 2 CPU,
  RDNA 2 GPU). It does **not** establish the OS lineage. Sony's grade-A OSS notice
  (`sony-ps5-oss`, retrieved 2026-12-04) lists WebKit, WebKit-JavaScriptCore,
  FFmpeg, Eigen, cairo, and the Public Suffix List; the retrieved text does **not**
  list FreeBSD.
- **Limits:** no PS5 binary analysis or primary disclosure was retrieved. Even if
  the lineage is FreeBSD, that is an architecture fact, not a 14.23 entry point.
- **14.23 classification:** **unknown** — no version-bound evidence either way.
- **Grade:** **C** (hypothesis).

### L02 — Hypervisor mediates privileged operations

- **Source:** `hardwear-byepervisor` — SpecterDev, “Byepervisor: How we broke the
  PS5 Hypervisor” / “Byepervisor: Breaking PS5 Hypervisor Security,” hardwear.io
  deck, <https://hardwear.io/wp-content/uploads/2026/03/Byepervisor__Breaking_PS5_Hypervisor_Security.pdf>;
  retrieved 2026-12-04.
- **Author / date:** SpecterDev (`@SpecterDev`). The `PS5Dev/Byepervisor` README
  says the research was presented at **hardwear.io NL 2024**; the PDF is hosted
  under a 2026/03 URL path and contains no creation date. Use “2024 talk; 2026-03
  host path,” not a fabricated publication day.
- **Platform / coverage:** PS5. The two bugs are stated for **2.50 and lower**;
  the architecture description covers early firmware, with the hypervisor loaded
  in a separate region from 3.00.
- **What it proves:** the hypervisor intercepts CRs/MSRs and controls VMCB state,
  NPT, and GMET. It is a credible technical disclosure of the privilege model and
  of two early hypervisor bugs — not a 14.23 vulnerability.
- **Limits:** no 14.23 test or offset table. Architecture statements are not
  vendor documentation. The talk predates 14.23 by years.
- **14.23 classification:** **unknown** — the general architecture may persist, but
  no retrieved evidence measures or exploits it on 14.23.
- **Grade:** **B** (architecture disclosure).

### L03 — ps5-payload-dev provides post-exploitation tooling

- **Source:** `ps5-payload-dev` — GitHub organization,
  <https://github.com/ps5-payload-dev>; organization created 2024-04-05.
  The `elfldr` repository describes “an ELF loader for jailbroken PS5s that accepts
  payloads on port 9021.”
- **Author / date:** ps5-payload-dev; organization metadata 2024-04-05.
- **Platform / coverage:** PS5; version-agnostic post-exploitation tooling.
- **What it proves:** an SDK, ELF loader, and payload servers exist for consoles
  that **already have** an entry point.
- **Limits:** none of this is an entry point. It cannot create kernel access on
  14.23; it assumes access already exists.
- **14.23 classification:** **unknown** — no firmware claim; the tooling could run
  only after a separate 14.23 entry is found.
- **Grade:** **B** (public artifact).

### L04 — PPPwn is a PS4 exploit, not PS5

- **Source:** `theofficialflow-pppwn` — TheOfficialFloW, “PPPwn — PlayStation 4
  PPPoE RCE,” <https://github.com/TheOfficialFloW/PPPwn>; repository created
  2024-04-30, last push 2024-06-16.
- **Author / date:** TheOfficialFloW (Andy Nguyen); repository 2024.
- **Platform / coverage:** **PS4 only.** README: “kernel remote code execution
  exploit for PlayStation 4 up to FW 11.00,” with supported versions from 7.00
  through 11.00.
- **What it proves:** a public PS4 PPPoE RCE. It is retained precisely to prevent
  cross-generation misattribution.
- **Limits:** it is not a PS5 bug and must not be assigned a PS5 firmware range.
- **14.23 classification:** **confirmed false claim** — but only for the claim that
  PPPwn is a PS5/14.23 entry point. The negative-attribution lead itself is
  supported. A PS4-only exploit cannot be a PS5 14.23 entry point.
- **Grade:** **B** (artifact, negative attribution).

### L05 — BD-J sandbox escape research on PS5

- **Sources:** `bdj-jb5` — Gezine, “BD-JB5,”
  <https://github.com/Gezine/BD-JB5>; `bdj-jb-relapse` — zecoxao, EchoStretch,
  Claude, “BD-JB-Relapse,” <https://github.com/zecoxao/BD-JB-Relapse>; and the
  original `bdj-jb` — TheOfficialFloW, <https://github.com/TheOfficialFloW/BD-JB>.
- **Author / date:** BD-JB5 created 2026-03-21; release 2.0 published 2026-08-04;
  archived. BD-JB-Relapse created 2026-11-01; release 2.1.0 published 2026-11-16.
  BD-JB created 2021-10-22.
- **Platform / coverage:** PS5 for the 2026 artifacts (BD-J also exists on PS4;
  do not transfer the PS5 range). BD-JB5 README: “Supported upto 13.42 firmware.”
  BD-JB-Relapse README: firmware “up to and including **13.42**”; per-firmware
  offsets for **7.00–13.60**; development/tested on a 13.42 devkit.
- **What it proves:** a public PS5 BD-J sandbox escape and a BD-J port of the
  Relapse kernel exploit that gains kernel R/W, uid 0, and starts `elfldr` from
  Java — with **no WebKit entry point required**.
- **Limits:** BD-JB5 at **13.60 and higher** requires an already-jailbroken console
  to run `bdj_unpatch.elf`; it is not a standalone entry point there. The original
  BD-JB repo states no firmware range, so no range may be inferred from it.
- **14.23 classification:** **outside published support range** — 14.23 is above
  the stated ≤13.42 support and above the 13.60+ “requires existing jailbreak”
  boundary. That is not proof of a 14.23 patch.
- **Grade:** **B** (artifact + public kernel port, not reproduced).

### L06 — WebKit userland chains on PS5

- **Source:** `galberik-userland` — Andrew-dll and contributors, “PS5 Galberik
  Userland,” <https://github.com/Andrew-dll/galberik-userland>; repository
  created 2026-11-20, last push 2026-11-29.
- **Author / date:** Andrew-dll (`@Andriushkajs`); repository 2026-11.
- **Platform / coverage:** PS5 User's Guide WebView. The README **claims** support
  for firmware **13.60 through 14.10**, credits device testing at 14.00 and 14.10
  to named contributors, and says the offsets were verified against dumps. It is
  not independently reproduced by this project.
- **What it proves:** a public **userland-only** WebKit `CSSFontFace` lifetime UAF
  chain. It stays in the sandboxed WebContent process (uid 1), builds a CFI-valid
  callback and a returning ROP chain, and calls `getpid` and
  `sceKernelSendNotificationRequest`.
- **Limits:** the README explicitly says “NOT A FULL JAILBREAK!” — no kernel
  exploit, no privilege escalation, no ELF loader. The cited WebKit bug 312202
  returns “Bug Access Denied” without an account; the chain was not reproduced
  here. Claimed 14.00/14.10 support and claimed 14.20+ patch are both literature
  claims.
- **14.23 classification:** **patched per documented evidence** — the README states
  **14.20+ is patched upstream, not supported**. 14.23 is beyond that. This is
  stronger than a mere range end, but it is still not an independent 14.23 test.
- **Grade:** **B** (artifact, userland-only).

### L07 — Boot ROM is immutable and anchors trust

- **Source:** none in the registry (`source_id` is null). This is a design
  hypothesis, not a disclosure.
- **Author / date:** n/a.
- **Platform / coverage:** PS5; not version-bound.
- **What it proves:** only the general secure-boot model that a mask-ROM first
  stage is immutable and anchors verification. The PS5 implementation is not
  vendor-published in the retrieved material.
- **Limits:** the reported BootROM key leak (L13) complicates “immutable means
  uncompromised,” but a leak alone does not demonstrate code execution or a
  firmware bypass. No primary PS5 boot-ROM document was retrieved.
- **14.23 classification:** **unknown** — no version-bound evidence.
- **Grade:** **C** (hypothesis).

### L08 — Firmware 14.23 has a verified public entry point

- **Source:** none single; this is the null research question synthesized from the
  chain leads (L05, L06, L09, L10, L11, L12, L70). The DB currently points at
  `relapse-ars` only as an anchor.
- **Author / date:** n/a (project question).
- **Platform / coverage:** PS5 firmware **14.23** specifically.
- **What it proves:** **nothing yet.** No retrieved public artifact or independently
  verified claim confirms 14.23. Full chains stop at 13.60; the furthest
  userland-only chain reaches 14.10; the 14.00/14.10 Prolapse attempt is a private
  claim reported to have failed; the 14.22 game-dump claim is not a jailbreak; and
  the 2026-11-27/28 14.23 video claim has no public artifact.
- **Limits:** absence of a public chain is a statement about public knowledge, not
  a security proof. An unpublished or private 14.23 entry point may exist — the
  video claim, if true, would be one.
- **14.23 classification:** **unknown / not verified** — this is the open question
  itself.
- **Grade:** **U** (research question).

### L09 — Relapse covers PS5 firmware up to 13.6

- **Sources:** `relapse-ntfargo` — ntfargo, Sonic_Iso, Jordy, ufm42 et al., “PS5
  Relapse Exploit,” <https://github.com/ntfargo/Relapse-Exploit>; and
  `relapse-ars` — Kyle Orland, Ars Technica, 2026-09-30.
- **Author / date:** repository created 2026-09-17, last push 2026-09-30,
  archived. Ars Technica published 2026-09-30T15:12:46Z.
- **Platform / coverage:** PS5. README: “Supported firmware: **7.00 through
  13.60**.” Ars reports the public release and support up to **13.6**, and says
  14.00 patched the public path.
- **What it proves:** a public Relapse chain — WebKit/JSC entry, kernel
  `aio_multi_wait` UAF, kernel R/W, and an ELF loader on port 9021. The repo
  credits Sonic_Iso (kernel), Jordy (WebKit and kernel bug), ntfargo and ufm42
  (exploit development).
- **Limits:** the repo is archived; the trade-press summary is secondary; neither
  was reproduced here. The BD-J port has a narrower 13.42 claim (L05).
- **14.23 classification:** **outside published support range** — 14.23 is beyond
  7.00–13.60. The 14.00 patch report is secondary and does not establish 14.23
  status.
- **Grade:** **B** (primary repository, not reproduced).

### L10 — Byepervisor-Reborn covers firmware 6.xx–13.60

- **Source:** `byepervisor-reborn` — PS5Dev, “Byepervisor Reborn,”
  <https://github.com/PS5Dev/Byepervisor-Reborn>; repository created 2026-10-12,
  last push 2026-10-12.
- **Author / date:** PS5Dev; repository 2026-10.
- **Platform / coverage:** PS5. README: hypervisor exploit for **6.xx–13.60**;
  fully supported **13.60, 13.20, 13.00 (untested)**. “With modifications, it
  could work on 14.00 as well, but this is not provided here.”
- **What it proves:** a public hypervisor exploit abusing the S3-resume
  `startup_mp` reset vector and insecure NPT on cores 1–15, yielding hypervisor
  address-space R/W and a kernel dump. The bug was initially found by theflow0.
- **Limits:** explicitly “not useful to regular users” and not a consumer
  jailbreak; it needs an existing kernel exploit to reach `elfldr`; no 14.23
  offsets and no 14.23 claim.
- **14.23 classification:** **outside published support range** — 14.23 is beyond
  the stated 6.xx–13.60 range. The underlying bug's survival on 14.23 is unknown.
- **Grade:** **B** (artifact + vulnerability, not reproduced).

### L11 — Prolapse failed on 14.00/14.10 hardware

- **Source:** `notebookcheck-prolapse` — Adam Corsetti, Notebookcheck,
  “Promising PS5 console jailbreak won't work on recent firmware, as Sony combats
  exploits,” 2026-11-04T17:59:00+01:00.
- **Author / date:** Adam Corsetti; 2026-11-04.
- **Platform / coverage:** PS5; a private attempt reported for **14.00/14.10**;
  reported patched in **14.20**.
- **What it proves:** a negative result reported second-hand. The article quotes
  Jose Coixao saying the `aio_multi_delete` memory-management exploit does not
  cause memory corruption on console; 14.20 patched it, and 14.22 remained
  elusive.
- **Limits:** tertiary reporting that quotes a social post; the original post was
  not retrieved. No public exploit, repository, write-up, or artifact was
  released. It is not a working chain and must not be described as a released
  public exploit.
- **14.23 classification:** **unverified** — a private, publicly unverified claim.
  It does not establish a 14.23 patch or safety.
- **Grade:** **C** (negative private claim via press).

### L12 — 14.22 game dump is not a 14.22 jailbreak

- **Source:** `notebookcheck-14-22` — Adam Corsetti, Notebookcheck, “PS5
  jailbreak progress made on latest firmware 14.22, days before GTA 6 release
  date,” 2026-11-16T06:05:00+01:00.
- **Author / date:** Adam Corsetti; 2026-11-16.
- **Platform / coverage:** PS5 **14.22**.
- **What it proves:** only that a homebrew developer **claimed a game dump** on
  14.22. The article itself says a full 14.22 jailbreak is not established; it
  makes no 14.23 claim.
- **Limits:** the underlying claim is a social post (grade D); no artifact was
  retrieved. A dump is not an entry point.
- **14.23 classification:** **unverified** — the article says nothing about 14.23
  and does not establish a 14.22 jailbreak either.
- **Grade:** **C** (press claim, underlying D).

### L13 — PS5 BootROM keys were reported leaked

- **Source:** `toms-rom-keys` — Jowi Morales, Tom's Hardware, “PlayStation 5 ROM
  keys leaked — jailbreaking could be made easier with BootROM codes,”
  2026-01-01T13:10:37Z.
- **Author / date:** Jowi Morales; 2026-01-01.
- **Platform / coverage:** PS5 root of trust; not version-bound.
- **What it proves:** trade press reported a BootROM key leak around
  2025-12-31/2026-01-01. Tom's Hardware states the leak **alone does not jailbreak
  a console**.
- **Limits:** no key material is stored in this repository; no demonstrated
  exploit, signature bypass, or 14.23 chain was retrieved. It is a root-of-trust
  risk, not a userland/kernel entry.
- **14.23 classification:** **unverified** — a key leak could matter across
  firmware, but nothing retrieved demonstrates 14.23 code execution.
- **Grade:** **C** (press report).

### L22 — Target unit is CFI-1216A (Disc Edition) on firmware 14.23

- **Source:** `owner-observation-2026-12-04` — repository owner; observed
  2026-12-04.
- **Author / date:** owner report; 2026-12-04.
- **Platform / coverage:** PS5 **14.23**; model **CFI-1216A** Disc Edition.
- **What it proves:** the owner reports this identity. It is a first-hand
  observation, not a project measurement.
- **Limits:** no on-console photograph, full build string, release date,
  die/board revision, kernel/hypervisor version, or official PUP SHA-256 has been
  captured. The model number identifies a retail configuration, **not** a die
  revision, and does not imply vulnerability status.
- **14.23 classification:** **confirmed identity only** — at grade D.
- **Grade:** **D** (unverified).

### L70 — 2026-11-27/28 PS5 14.23 WebKit demo claim

- **Sources:** `mansour-1423-demo` — Mansour (`@iiMansourrr`) on X,
  <https://x.com/iiMansourrr/status/2126458808063189338>, original post
  **2026-11-27T23:31:02Z**; `soflysojoe-1423-relay` — Soflysojoe (`@soflysojoe`)
  on X, <https://x.com/soflysojoe/status/2126473699737891181>, relay
  **2026-11-28T00:30:12Z**; `f0il-1423-webkit-demo` — f0il.com, “Researchers Show
  a Private WebKit Jailbreak on PS5 Firmware 14.23, Sony's Latest, but No Public
  Release Is Planned,” published **2026-11-30**; `solverealm-1423-demo` —
  Solverealm, YouTube commentary, published **2026-11-30T04:29:34-08:00**.
- **Author / date:** Mansour (original video); Soflysojoe (relay); f0il.com
  (reporting); Solverealm (commentary). Three distinct dates apply: the original
  event post (2026-11-27), the relay/second-demonstration date (2026-11-28), and
  the reporting/commentary publication date (2026-11-30).
- **Platform / coverage:** claimed PS5 firmware **14.23**.
- **What it claims:** browser-based exploit execution on a 14.23 console, an ELF
  loader listening on port 9021, and access to hidden Debug Settings. f0il.com
  reports that the demo is private and that no public release is planned.
- **What it proves:** only that a claim circulated. The post page metadata
  (title, description “14.23 ....”, author, timestamp) was confirmed by a public
  fetch on 2026-12-04, but the video was **not viewed** and the technical claim
  was not authenticated. No write-up, source code, host page, offsets, checksum,
  or reproducible artifact was retrieved. The OneJailbreak article cited by
  f0il.com, <https://onejailbreak.com/blog/ps5-14-23-jailbreak-via-webkit-demo/>,
  returned HTTP 403 (Cloudflare challenge) to automated fetch on 2026-12-04.
- **Limits:** social video plus tertiary reporting and commentary are **grade D**
  for the technical claim. A private demonstration cannot be verified from public
  material. This is a rumor, **not** a vulnerability-ledger entry.
- **14.23 classification:** **unverified**.
- **Grade:** **D** (rumor).

## 4. Cross-cutting findings

1. **No verified 14.23 entry point.** 0 of the 14 research leads establish one.
   The 14.23 conclusion stays **UNKNOWN / NOT VERIFIED**.
2. **Classifications are not safety claims.** Three leads are outside a published
   support range, one is patched per documented evidence, one is a confirmed false
   claim about PPPwn, and four are unverified (counting the rumor). Six *sources*
   sit outside a support range because several chains cite both a primary artifact
   and secondary reporting. None of those is proof that 14.23 is immune.
3. **The public frontier is 13.60 for full chains and 14.10 for userland-only.**
   Relapse/BD-JB-Relapse reach 13.60/13.42; Byepervisor-Reborn reaches 13.60;
   Galberik claims 14.10 but is userland-only and reports a 14.20 patch; Prolapse
   is a private 14.00/14.10 attempt reported to have failed; the 14.22 dump claim
   is not a jailbreak.
4. **PS4 and PS5 material must stay separate.** PPPwn (PS4 7.00–11.00) and the
   fail0verflow PS4 write-ups are not PS5 evidence. BD-J is cross-generation, but
   the 2026 PS5 artifacts (BD-JB5/BD-JB-Relapse) carry their own ≤13.42 range; do
   not transfer a PS4 range.
5. **Range wording is not a safety proof.** “Outside published support range”
   means the discloser's stated range ends before 14.23. It does not mean the bug
   was fixed on 14.23, tested on 14.23, or that 14.23 is secure.
6. **Private claims are not public exploits.** Prolapse was a private
   `aio_multi_delete` attempt reported by press; no public artifact exists. The
   2026-11-27/28 14.23 WebKit demo is a private claim with no public artifact.
7. **Dates need care.** The Byepervisor deck was presented at hardwear.io NL 2024
   (per the `PS5Dev/Byepervisor` README), while the PDF is hosted under a 2026/03
   URL path. The 14.23 rumor has separate event, relay, and publication dates.
   GitHub “publication” is represented by repository creation and release/push
   metadata.
8. **Remaining evidence gaps:** exact 14.23 build string and release date; a
   primary BootROM document; the original Prolapse author post; the
   access-restricted WebKit bug 312202; the OneJailbreak article (HTTP 403); and
   any independent reproduction of a public chain or the 14.23 video claim.

### 4.1 Vulnerability-ledger cross-check

| Ledger ID | Claim | Stated range | `firmware_14_23` | Audit consistency |
|---|---|---|---|---|
| `PS5-VULN-0001` | Relapse `aio_multi_wait` mode-0 UAF | ≤13.42; offsets 7.00–13.60 | `not_affected` | Consistent: stated range ends before 14.23. |
| `PS5-VULN-0002` | Galberik WebKit `CSSFontFace` UAF | 13.60–14.10; 14.20+ patched | `not_affected` | Consistent: discloser states 14.20+ patched. |
| `PS5-VULN-0003` | Byepervisor hypervisor bugs | ≤2.50 | `not_affected` | Consistent: outside the stated range. |
| `PS5-VULN-0004` | Byepervisor-Reborn S3-resume NPT bug | 6.xx–13.60 | `not_affected` | Consistent: outside the stated supported range. |

The ledger's `not_affected` values are range-derived or patch-statement-derived,
not safety claims. No ledger row was changed by this audit. The 2026-11-27/28
rumor was deliberately **not** added to the ledger.

## 5. Source metadata used

| Source id | Title | Author / publisher | Date | Platform | Stated coverage | Grade |
|---|---|---|---|---|---|---|
| `sony-ps5-oss` | Source Code for OSS Used in PS5 | Sony Interactive Entertainment | retrieved 2026-12-04 | PS5 | shipped components | A |
| `sony-ps5-updates` | PS5 system software updates | Sony Interactive Entertainment | retrieved 2026-12-04 | PS5 | update channel | A |
| `wikipedia-ps5` | PlayStation 5 | Wikipedia contributors | no fixed date | PS5 | hardware summary | C |
| `hardwear-byepervisor` | Byepervisor: Breaking PS5 Hypervisor Security | SpecterDev | hardwear.io NL 2024; PDF host path 2026/03 | PS5 | bugs ≤2.50 | B |
| `ps5-payload-dev` | ps5-payload-dev | ps5-payload-dev | org created 2024-04-05 | PS5 | post-exploitation | B |
| `theofficialflow-pppwn` | PPPwn — PS4 PPPoE RCE | TheOfficialFloW | repo 2024-04-30; push 2024-06-16 | **PS4** | 7.00–11.00 | B |
| `bdj-jb` | BD-JB (The first bd-j hack) | TheOfficialFloW | repo created 2021-10-22 | both (BD-J runtime) | not stated | B |
| `bdj-jb5` | BD-JB5 (PS5 BD-J sandbox escape) | Gezine | created 2026-03-21; release 2.0 2026-08-04 | PS5 | ≤13.42; 13.60+ needs JB | B |
| `bdj-jb-relapse` | BD-JB-Relapse | zecoxao, EchoStretch, Claude | created 2026-11-01; release 2.1.0 2026-11-16 | PS5 | ≤13.42; offsets 7.00–13.60 | B |
| `galberik-userland` | PS5 Galberik Userland | Andrew-dll (`@Andriushkajs`) | created 2026-11-20; push 2026-11-29 | PS5 | claimed 13.60–14.10; 14.20+ patched | B |
| `relapse-ntfargo` | PS5 Relapse Exploit | ntfargo, Sonic_Iso, Jordy, ufm42 | created 2026-09-17; push 2026-09-30 | PS5 | 7.00–13.60 | B |
| `relapse-ars` | The PS5 hacking scene just took a big leap forward | Kyle Orland, Ars Technica | 2026-09-30T15:12:46Z | PS5 | ≤13.6 | C |
| `byepervisor-reborn` | Byepervisor Reborn | PS5Dev | created 2026-10-12 | PS5 | 6.xx–13.60 | B |
| `notebookcheck-prolapse` | Promising PS5 console jailbreak won't work… | Adam Corsetti, Notebookcheck | 2026-11-04T17:59+01:00 | PS5 | private 14.00/14.10 attempt; reported 14.20 patch | C |
| `notebookcheck-14-22` | PS5 jailbreak progress made on latest firmware 14.22 | Adam Corsetti, Notebookcheck | 2026-11-16T06:05+01:00 | PS5 | 14.22 dump claim | C |
| `toms-rom-keys` | PlayStation 5 ROM keys leaked | Jowi Morales, Tom's Hardware | 2026-01-01T13:10:37Z | PS5 | root of trust | C |
| `owner-observation-2026-12-04` | Owner-reported target identification | Repository owner | 2026-12-04 | PS5 | 14.23 / CFI-1216A | D |
| `mansour-1423-demo` | Mansour on X: “14.23 …” (video claim) | Mansour (`@iiMansourrr`) | 2026-11-27T23:31:02Z | PS5 | claimed 14.23 | D |
| `soflysojoe-1423-relay` | Soflysojoe on X: PS5 14.23 ELF loader and Debug Settings shown | Soflysojoe (`@soflysojoe`) | 2026-11-28T00:30:12Z | PS5 | claimed 14.23 | D |
| `f0il-1423-webkit-demo` | Researchers Show a Private WebKit Jailbreak on PS5 Firmware 14.23… | f0il.com (foil) | 2026-11-30T17:45:05-05:00 | PS5 | reported private 14.23 claim | C |
| `solverealm-1423-demo` | PS5 14.23 Jailbreak Demo — Real or Fake? | Solverealm (YouTube) | 2026-11-30T04:29:34-08:00 | PS5 | commentary on the claim | D |
| `webkit-bug-312202` (not registered) | WebKit Bugzilla 312202 | WebKit project | access denied | PS5-relevant | not retrievable | U |
| `fail0verflow-blog` | fail0verflow research blog | fail0verflow | not re-dated | **PS4** | methodology precedent | B |
| `psdevwiki-ps5` | PS Dev Wiki — PS5 | PS Dev Wiki community | 2026-12-04 fetch 403 | PS5 | community reference | C |

## 6. Changes made by this audit

### Phase 4 corrections (2026-12-04)

- Replaced the overbroad `disproven` verdict with six explicit classifications:
  confirmed false claim, outside published support range, patched per documented
  evidence, unverified, unknown, and confirmed identity only.
- Applied `outside published support range` to BD-JB5/BD-JB-Relapse, Relapse,
  Byepervisor-Reborn, and the original Byepervisor disclosures.
- Applied `patched per documented evidence` to Galberik, while recording that its
  14.10 support is claimed/tested per README and not independently reproduced.
- Applied `confirmed false claim` only to the claim that PPPwn is a PS5/14.23
  entry point; the PS4-only artifact remains supported.
- Reclassified Prolapse from `public_artifact/supported` to
  `rumor/inconclusive`; it is a private claim relayed by press, not a released
  public exploit.
- Added the 2026-11-27/28 PS5 14.23 WebKit demo claim as a grade-D rumor lead
  (`2026-11-27/28 PS5 14.23 WebKit demo claim`). It was **not** added to the
  vulnerability ledger.
- Preserved prior values in `sources/history/corrections-2026-12-04.jsonl` and
  per-source history in `sources/classifications.json` before/while changing the
  records.
- History integrity pass: appended records for the L12 and L13 reclassifications
  (`unknown` → `unverified`), an explicit ID-reconciliation map, and three
  restatement records, because earlier entries used the audit labels L09/L10/L11
  as `id` values while the live seed ids are 10/11/12. The earlier entries were
  preserved; the restatements bind the same prior/new values to the correct ids.
- Regenerated `data/status-report.md` and updated `data/exploit-coverage.csv`
  with a `claim_status` column.

### Source registry

- Added four sources for the 14.23 rumor: `mansour-1423-demo` (D),
  `soflysojoe-1423-relay` (D), `f0il-1423-webkit-demo` (C), and
  `solverealm-1423-demo` (D).
- Registry total: **33 sources** (was 29).
- Added `sources/classifications.json` as the additive, history-preserving claim
  classification ledger.

### Lead records

- L04 PPPwn: clarified that only the cross-generation attribution is false.
- L05 BD-J: clarified the ≤13.42 range and the 13.60+ existing-jailbreak
  boundary; classification is outside the published support range.
- L06 Galberik: recorded the claimed 14.00/14.10 device testing and the 14.20+
  patch statement; classification is patched per documented evidence.
- L09 Relapse: clarified the 7.00–13.60 range and the secondary 14.00 patch
  report.
- L10 Byepervisor-Reborn: clarified the 6.xx–13.60 range and the unpublished
  14.00 modification.
- L11 Prolapse: changed to `rumor/inconclusive`.
- Added L70 for the 2026-11-27/28 14.23 WebKit demo claim (`rumor`, grade D,
  `inconclusive`).
- Updated the matching seed entries in `tools/firmware_db.py` so a fresh
  `make db` reproduces the corrected rows.

### Report corrections

- `reports/device-baseline.md`: corrected stale required-file and source counts.
- Regenerated `data/status-report.md` from the database.
- Added `reports/evidence-corrections.md` with a correction-by-correction table.
- Updated `README.md`, `sources/primary-sources.md`, `sources/README.md`,
  `sources/bibliography.bib`, and `docs/research/lead-verification-2026-12-04.md`
  for the new classifications and the rumor record.

## 7. Validation results

Commands run on 2026-12-04 after the Phase 4 edits:

| Check | Result |
|---|---|
| `make check` | **OK** — 18 required files, 33 sources, 2 CSV files, 3 Python tools, 3 shell scripts |
| `make clean && make db` | **OK** — reproducible seed: 33 sources, 4 vulnerabilities, 15 leads, 1 experiment, 1 firmware row; a second `seed` added no duplicates |
| `python3 tools/firmware_db.py report` | 1 firmware row (`14.23 / CFI-1216A / unverified`), **33 sources**, **4 vulnerabilities**, **15 leads**, **1 experiment** |
| `PRAGMA integrity_check` | **ok** |
| `PRAGMA foreign_key_check` | **empty** (no violations) |
| `python3 tools/verify_sources.py` | 31 URLs attempted: **30 × HTTP 200**, **1 × HTTP 403** (`psdevwiki-ps5`); 2 sources have no URL (`amd-rdna`, owner observation) |

Additional checks on the final tree (2026-12-04):

| Check | Result |
|---|---|
| History JSONL | **17 valid records** — 11 corrections, 3 restatements, 1 ID reconciliation, 5 additions |
| History ↔ live DB | Last record per lead title binds to the live `lead.id`; no duplicate lead ids; L12/L13 reclassifications recorded |
| History record schema | Every correction/restatement has `prior`, `new`, `classification`, and `recorded_at` |
| Rumor in ledger | **absent** from `vuln-ledger/`; the four existing entries retain their substantive data and carry Phase 4 classification rows |
| `sources/verification-log.jsonl` | valid JSONL, append-only |
| Firmware 14.23 | `verification_status=unverified`, model CFI-1216A |

The PS Dev Wiki 403 is a known bot-protection failure. The four rumor sources
returned HTTP 200, and their public page metadata was inspected: the Mansour post
page reports author `@iiMansourrr`, description “14.23 ....”, and timestamp
2026-11-27T23:31:02Z; the Soflysojoe relay reports 2026-11-28T00:30:12Z; the f0il
article reports a 2026-11-30T17:45:05-05:00 publication time; the Solverealm video
reports `publishDate`/`uploadDate` 2026-11-30T04:29:34-08:00. No video was viewed.
The OneJailbreak article cited by f0il.com,
<https://onejailbreak.com/blog/ps5-14-23-jailbreak-via-webkit-demo/>, returned
HTTP 403 (Cloudflare challenge) and is not treated as retrieved evidence. An
earlier `soflysojoe-1423-relay` run had a transient HTTP 503, recorded in
`sources/verification-log.jsonl`. No source was treated as verified merely because
it returned HTTP 200; each claim above is tied to retrieved page metadata,
repository README text, or reporting text.

## 8. Limits

- This is a literature and metadata audit, not a reproduction. “Supported” means
  a credible source states it; it does not mean this project ran it.
- No exploit code was cloned, downloaded, executed, or modified. No console was
  connected to or changed.
- Search snippets were used only to locate URLs; claims come from retrieved pages
  and repository README/metadata, except where access was denied (noted).
- Trade-press claims that quote social posts remain C/D even when the underlying
  researcher is credible, because the original post was not retrieved or the
  claim was not reproducible.
- The absence of a public 14.23 chain is a statement about public knowledge, not a
  security proof. The 14.23 conclusion remains **UNKNOWN / NOT VERIFIED**.

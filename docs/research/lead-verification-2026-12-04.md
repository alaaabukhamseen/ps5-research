# Lead verification — 2026-12-04

**Question:** which claims in this repository are supported, which are hypotheses,
and does any public work establish an entry point on firmware **14.23**?

**Short answer:** no. As of 2026-12-04, the **full** public chains this project
could verify stop at **13.60**; the furthest **userland-only** chain claims 14.10
(Galberik) and reports a 14.20+ patch; one private full-chain attempt at
14.00/14.10 (Prolapse) is reported to have failed; one 14.22 game-dump claim is
unverified; and a 2026-11-27/28 video claim of a 14.23 WebKit demo has no public
artifact. **14.23 remains `UNKNOWN / NOT VERIFIED`.** That is not a statement that
14.23 is secure; it is a statement that no public, verified entry point is known
to this project.

> A full 15-lead, source-by-source audit with publication metadata and explicit
> 14.23 applicability is in `reports/evidence-audit.md`. The Phase 4 correction
> table is in `reports/evidence-corrections.md`.

Grades follow `docs/methodology/evidence-grading.md`. "Supported" means an A/B
source states it; it does **not** mean this project reproduced it.

## 1. Confirmed by a primary source

| # | Claim | Evidence | Grade |
|---|---|---|---|
| C1 | The PS5 contains **WebKit** and **WebKit-JavaScriptCore** | Sony PS5 open-source notice, retrieved 2026-12-04: component list includes "Webkit", "Webkit - JavascriptCore", "FFmpeg", "Eigencairo" (Eigen/cairo in the text capture) | A |
| C2 | Sony distributes PS5 system software and a USB update path (`PS5UPDATE.PUP`) through an official support page | Sony support page, retrieved 2026-12-04 | A |
| C3 | The PS5 uses a custom AMD APU with Zen 2 CPU and RDNA 2 GPU | Wikipedia, which cites Sony/Digital Foundry; **not** re-verified against the primary documents | C |
| C4 | The PS5 has a hypervisor that enforces privileged-state controls | Byepervisor deck: "These mitigations are enforced by the hypervisor"; "Hypervisor protects CRs and MSRs" | B |
| C5 | The hypervisor was embedded in the kernel in early versions and isolated from 3.00 | Byepervisor deck: "Earlier versions had the hypervisor embedded in-kernel"; "Starting in 3.00, the hypervisor is loaded in a separate region" | B |

C1 and C2 are the only vendor-primary facts in this document. C3 is deliberately
downgraded from the repository's earlier B tag (see audit F-02).

## 2. Public chains and their stated firmware coverage

The `covers_14_23` column is derived **only** from the range the discloser states.
It is not an independent test.

| Chain | Entry / class | Stated coverage | Fixed / patched | Covers 14.23? | Classification | Grade | Source |
|---|---|---|---|---|---|---|---|
| **BD-JB** (2022) | BD-J sandbox escape → userland | PS5 BD-J; original talk covers early firmware | Later patched; exact range not stated on the repo page | No evidence | `unknown` | B | `TheOfficialFloW/BD-JB` |
| **BD-JB-Relapse** (2026) | BD-J → Relapse kernel exploit → ELF loader | "up to and including **13.42**"; offsets 7.00–13.60 | Not stated | **No** | `outside_published_support_range` | B | `zecoxao/BD-JB-Relapse` README |
| **Relapse** (2026-09-29) | WebKit entry → kernel R/W → ELF loader | "any PS5 up to firmware version **13.6**" | 14.00 patched the path (secondary report) | **No** | `outside_published_support_range` | B | Relapse README; Ars Technica 2026-09-30 |
| **Byepervisor** (original) | Hypervisor bug | "**2.50** firmwares and lower" | 3.00 redesign | **No** | `outside_published_support_range` | B | hardwear.io deck |
| **Byepervisor-Reborn** (2026) | Hypervisor bug on S3 resume → VMCB R/W → kernel dump | "**6.xx – 13.60**"; fully supported 13.60/13.20, 13.00 untested | "could work on 14.00 with modifications, but this is not provided" | **No** | `outside_published_support_range` | B | `PS5Dev/Byepervisor-Reborn` README |
| **Galberik Userland** (2026) | WebKit CSSFontFace UAF → userland ROP only | claimed "**13.60 through 14.10**" | "14.20+ — patched upstream, not supported" | **No** | `patched_per_documented_evidence` | B | `Andrew-dll/galberik-userland` README |
| **Prolapse** (2026-10) | `aio_multi_delete` kernel exploit | private attempt at 14.00/14.10 | Reported patched in 14.20; author reports no memory corruption on hardware | No artifact | `unverified` | C | Notebookcheck 2026-11-04, quoting Jose Coixao |
| **14.22 game dump** (2026-11-16) | Claimed dump, not a jailbreak | 14.22 | n/a | No evidence for 14.23 | `unverified` | D | Notebookcheck, quoting a social post |
| **14.23 WebKit demo claim** (2026-11-27/28) | Claimed browser/WebKit → ELF loader → Debug Settings | claimed 14.23 | No public release planned | Unverified claim | `unverified` | D | Mansour X post; Soflysojoe relay; f0il.com 2026-11-30 |

### Important discrepancies

1. **Relapse's entry point is described differently by different sources.**
   Ars Technica says it "makes use of a long-known WebKit vulnerability ... escalating
   from there to gain write access to the PS5 kernel." The BD-JB-Relapse README says
   the kernel primitive is an `aio_multi_wait` mode-0 waiter use-after-free and that
   the BD-J port needs **no WebKit entry point**. Both can be true if the chain has
   multiple entry options and a shared kernel stage. This project records the kernel
   bug and the entry point as separate objects; it does not collapse them.
2. **Galberik's WebKit bug ID could not be independently checked.**
   `bugs.webkit.org/show_bug.cgi?id=312202` returns "You are not authorized to
   access bug #312202" without an account. The repo's technical detail is
   consistent and specific, but the bug record is access-restricted. Grade B, with
   that limitation noted.
3. **Prolapse is a private, unverified claim, not a chain.** Notebookcheck
   quotes the author saying the private `aio_multi_delete` attempt does not cause
   memory corruption on console and that 14.20 patched it. No public exploit,
   repository, or artifact was released. It is recorded so the claim is not lost,
   not as a working chain or a released public exploit.

## 3. Existing lead-by-lead verdict

| Lead | Verdict | 14.23 classification | Reasoning | New state |
|---|---|---|---|---|
| Orbis OS is FreeBSD-derived | **Hypothesis, C** | `unknown` | Sony's OSS notice lists WebKit/FFmpeg but not FreeBSD. Community analysis is consistent but not a primary disclosure. | `C/investigating` |
| Hypervisor mediates privileged operations | **Supported, B** | `unknown` | Byepervisor documents CR/MSR interception, NPT, VMCB, and hypervisor isolation from 3.00. The two bugs are stated for ≤2.50. | `B/supported` |
| ps5-payload-dev is post-exploitation tooling | **Supported, B** | `unknown` | SDK/elfldr/servers assume an existing kernel entry. Not an entry point. | `B/supported` |
| PPPwn is PS4-only | **Supported, B** | `confirmed_false_claim` (cross-attribution only) | PPPwn targets the PS4 PPPoE stack, firmware 7.00–11.00. Do not attribute it to PS5. | `B/supported` |
| BD-J sandbox escape on PS5 | **Supported, B** | `outside_published_support_range` | `BD-JB` is a public BD-J hack; `BD-JB-Relapse` ports a kernel exploit through BD-JB5. Stated range ≤13.42; 13.60+ needs an existing JB. | `B/supported` |
| WebKit userland chains on PS5 | **Supported, B** | `patched_per_documented_evidence` | Galberik is a public userland-only WebKit chain claiming 13.60–14.10 and stating 14.20+ is patched. Relapse uses a WebKit entry on ≤13.6. | `B/supported` |
| Boot ROM is immutable and anchors trust | **Hypothesis, C** | `unknown` | General secure-boot design. The reported 2025-12/2026-01 key leak complicates "immutable = uncompromised" but does not prove a 14.23 entry. | `C/investigating` |
| 14.23 has a verified public entry point | **Null hypothesis, U** | `unknown / not verified` | Every verified public artifact stops before 14.23. Absence of a public chain is not proof of safety. | `U/investigating` |
| 2026-11-27/28 14.23 WebKit demo claim | **Rumor, D** | `unverified` | Social video and press report; no write-up, source, offsets, or artifact. | `D/inconclusive` |

## 4. PS4 research vs PS5 research

This distinction is mandatory; the repository previously had one PS4 item and
several ambiguous ones.

| Item | Platform | Why it matters here |
|---|---|---|
| **PPPwn** | **PS4** | PPPoE RCE in the PS4 network stack. Not a PS5 bug and not a 14.23 entry. |
| **fail0verflow PS4 boot/peripheral write-ups** | **PS4** | Methodology precedent for boot-chain and peripheral analysis. Not PS5-specific. |
| **BD-JB** | **PS4 and PS5** | Blu-ray Java is present on both; the PS5 variant is the one relevant here. Do not assume identical firmware ranges. |
| **Relapse / BD-JB-Relapse** | **PS5** | Kernel UAF and PS5 offset tables. |
| **Byepervisor / Reborn** | **PS5** | Hypervisor and S3-resume path. |
| **Galberik** | **PS5** | User's Guide WebView; WebKit build `Neko.1340`/`Neko.1400`. |
| **Prolapse** | **PS5** (attempted) | `aio_multi_delete`; failed on hardware. |
| **GoldHEN / PS4 kernel exploits** | **PS4** | Not applicable to PS5 14.23. |

## 5. The 14.23 determination

**Evidence for "no public entry point":**

- Relapse: ≤13.6 (B).
- BD-JB-Relapse: ≤13.42 (B).
- Byepervisor-Reborn: 6.xx–13.60; 14.00 only "with modifications", not provided (B).
- Galberik: claimed 13.60–14.10; 14.20+ explicitly unsupported (B).
- Prolapse: private 14.00/14.10 attempt reported to have failed; reported 14.20 patch (C).
- 14.22 dump claim: no chain, no 14.23 claim (D).
- 14.23 WebKit demo claim: video only; no public artifact, write-up, or release plan (D).

**Evidence for "14.23 is vulnerable":** none retrieved and independently verified.
The 2026-11-27/28 claim, if true, would be evidence, but it is unverified.

**Therefore:** 14.23 remains **UNKNOWN / NOT VERIFIED**. `firmware_14_23` stays
`unknown` for every vulnerability entry whose range does not explicitly exclude
it, and `not_affected` only where the discloser's stated range ends before 14.23
or the discloser states a patch below 14.23. The firmware row stays `unverified`.

### What would change this conclusion

1. A discloser publishes a chain with an explicit `14.23` (or a range containing it)
   and a reproducible artifact.
2. Phase 0 confirms the console's exact build string and it differs from the
   reported 14.23 (for example, a backported fix level).
3. A kernel/hypervisor bug is shown to survive the 14.20+ patches and is demonstrated
   on 14.23 hardware.
4. A BootROM-level compromise is demonstrated to bypass firmware verification on
   14.23 (the key leak alone is not sufficient).

## 6. Claim register

### Confirmed (A)

- PS5 ships WebKit/JSC and FFmpeg (Sony OSS notice).
- Sony operates an official PS5 system-software update channel.

### Supported (B) — stated by a credible discloser, not reproduced here

- PS5 has a hypervisor enforcing CR/MSR/NPT/VMCB controls.
- Hypervisor was in-kernel pre-3.00 and isolated from 3.00.
- Public BD-J, WebKit-userland, kernel, and hypervisor chains exist for firmware
  **below 14.23**.
- Recent PS5 kernels use execute-only `libkernel` text (Relapse port notes).

### Hypotheses (C)

- Orbis OS is FreeBSD-derived.
- Boot ROM is immutable and anchors trust on retail units.
- The 14.20+ patches closed the known public kernel/hypervisor paths.

### Unverified / disputed (D/U)

- **2026-11-27/28 PS5 14.23 WebKit demo claim** — Mansour video, Soflysojoe
  relay, f0il.com report 2026-11-30. No write-up, source code, host page, offsets,
  or reproducible artifact; no public release planned. Grade D, `unverified`.
  This is a rumor, not a vulnerability-ledger entry.
- "14.22 game dump implies a 14.23 jailbreak" (the source itself says a dump is not
  a jailbreak).
- "BootROM key leak means any firmware is unlocked" (Tom's Hardware: the leak alone
  does not jailbreak a console).
- Exact 14.23 release date and build string (not confirmed by Sony's dynamic page).

## 7. Sources retrieved for this verification

| Source | URL | Retrieved | Grade |
|---|---|---|---|
| Sony PS5 OSS notice | https://doc.dl.playstation.net/doc/ps5-oss/index.html | 2026-12-04 | A |
| Sony PS5 system software | https://www.playstation.com/en-us/support/hardware/ps5/system-software/ | 2026-12-04 | A |
| Byepervisor deck | https://hardwear.io/wp-content/uploads/2026/03/Byepervisor__Breaking_PS5_Hypervisor_Security.pdf | 2026-12-04 | B |
| Byepervisor-Reborn | https://github.com/PS5Dev/Byepervisor-Reborn | 2026-12-04 | B |
| BD-JB | https://github.com/TheOfficialFloW/BD-JB | 2026-12-04 | B |
| BD-JB-Relapse | https://github.com/zecoxao/BD-JB-Relapse | 2026-12-04 | B |
| Galberik Userland | https://github.com/Andrew-dll/galberik-userland | 2026-12-04 | B |
| Ars Technica, Relapse | https://arstechnica.com/gaming/2026/09/ps5-jailbreaks-just-got-a-lot-more-useful/ | 2026-12-04 | C |
| Notebookcheck, Prolapse | https://www.notebookcheck.net/Promising-PS5-console-jailbreak-won-t-work-on-recent-firmware-as-Sony-combats-exploits.1442248.0.html | 2026-12-04 | C |
| Tom's Hardware, BootROM keys | https://www.tomshardware.com/video-games/playstation/playstation-5-rom-keys-leaked-jailbreaking-could-be-made-easier-with-bootrom-codes | 2026-12-04 | C |
| Mansour X post (14.23 video claim) | https://x.com/iiMansourrr/status/2126458808063189338 | 2026-12-04 | D |
| Soflysojoe X relay (14.23) | https://x.com/soflysojoe/status/2126473699737891181 | 2026-12-04 | D |
| f0il.com, private 14.23 WebKit demo report | https://www.f0il.com/researchers-show-a-private-webkit-jailbreak-on-ps5-firmware-14-23-sonys-latest-but-no-public-release-is-planned/ | 2026-12-04 | C |
| Solverealm YouTube commentary | https://www.youtube.com/watch?v=E0r7b3TqDtY | 2026-12-04 | D |
| WebKit Bugzilla 312202 | https://bugs.webkit.org/show_bug.cgi?id=312202 | 2026-12-04 | access denied |

## 8. Method limits

- No console was modified, and no exploit was run. Every "supported" claim is a
  literature claim.
- Search snippets were used only to find URLs; the claims above come from the
  retrieved pages, except where a page was inaccessible (noted).
- Trade-press claims that quote X posts are graded C/D even when the underlying
  researcher is credible, because the original post was not retrieved.
- The absence of a public 14.23 chain is a statement about public knowledge, not a
  security proof.

# Primary sources

## Vendor / standards

- **Sony — PS5 system software updates**
  https://www.playstation.com/en-us/support/hardware/ps5/system-software/
  Official update channel and USB `PS5UPDATE.PUP` instructions. Grade A.
  The version list is rendered dynamically; automated text capture does not prove a
  specific version exists. Record the on-console string and the PUP hash.
- **Sony — PS5 open-source notice**
  https://doc.dl.playstation.net/doc/ps5-oss/index.html
  Vendor list of shipped OSS components (WebKit, JSC, FFmpeg, Eigen, cairo, PSL).
  Grade A. Does not list FreeBSD in the retrieved text.
- **Sony — legal / PSN terms**
  https://www.playstation.com/en-us/legal/
  Use for contract and account-risk questions. Grade A.
- **FreeBSD — Security Advisories**
  https://www.freebsd.org/security/advisories/
  Relevant only if a component is confirmed FreeBSD-derived. Grade A as an upstream
  advisory source; it is not proof that PS5 firmware is affected.
- **NVD / CVE**
  https://nvd.nist.gov/ · https://www.cve.org/
  Use for component CVEs (WebKit, FreeBSD, libraries). Grade A.
- **AMD — Zen**
  https://www.amd.com/en/technologies/zen-core
  Microarchitecture context. Grade A for AMD's own architecture, not for PS5
  integration details.
  *RDNA has no verified working primary URL in this registry yet; `amd-rdna` is
  grade C with a null URL until a whitepaper is located.*

## Credited research (methodology precedent)

- **fail0verflow blog** — https://fail0verflow.com/blog/
  PS4 Aux Hax, PS4 kernel exploit write-ups, secure-boot analysis. Grade B.
  *Not PS5-specific.*
- **ps5-payload-dev** — https://github.com/ps5-payload-dev
  SDK, ELF loader, web/FTP servers for already-exploited consoles. Grade B.
- **TheOfficialFloW / PPPwn** — https://github.com/TheOfficialFloW/PPPwn
  PS4 PPPoE RCE. Grade B. **PS4 only.**

## Public PS5 technical disclosures (2022–2026)

- **BD-JB** — https://github.com/TheOfficialFloW/BD-JB
  Original public Blu-ray Java hack (repository created 2021-10-22). Grade B.
  Exact firmware range is not stated on the repo page; do not infer one.
- **BD-JB5** — https://github.com/Gezine/BD-JB5
  PS5 BD-J sandbox escape. README states support up to and including 13.42;
  at 13.60+ it requires an already-jailbroken console to unpatch BD-J. Release
  2.0 published 2026-08-04. Grade B. Not a 14.23 entry point.
- **BD-JB-Relapse** — https://github.com/zecoxao/BD-JB-Relapse
  BD-J port of the Relapse kernel exploit, loaded through BD-JB5. README states
  support up to and including 13.42, offsets 7.00–13.60. Grade B.
- **Relapse** — https://github.com/ntfargo/Relapse-Exploit ·
  https://arstechnica.com/gaming/2026/09/ps5-jailbreaks-just-got-a-lot-more-useful/
  Primary repo supports firmware 7.00–13.60; created 2026-09-17, last push
  2026-09-30, archived. Ars Technica (Kyle Orland, 2026-09-30) reports the public
  release and support up to 13.6. Grade B for the repo, C for the summary.
- **Byepervisor** — https://hardwear.io/wp-content/uploads/2026/03/Byepervisor__Breaking_PS5_Hypervisor_Security.pdf
  Conference deck by SpecterDev, presented at hardwear.io NL 2024; PDF hosted
  under a 2026/03 URL path. Bugs on 2.50 and lower. Grade B.
- **Byepervisor-Reborn** — https://github.com/PS5Dev/Byepervisor-Reborn
  Hypervisor exploit for 6.xx–13.60 via S3 resume. Grade B. Not a consumer
  jailbreak; 14.00 support is not provided.
- **Galberik Userland** — https://github.com/Andrew-dll/galberik-userland
  Userland-only WebKit CSSFontFace UAF chain. README **claims** support for
  13.60–14.10, credits device testing at 14.00/14.10 to named contributors, and
  states 14.20+ is patched upstream. Not independently reproduced by this
  project. Grade B. Classification: `patched_per_documented_evidence`.

**Cross-generation warning:** PPPwn and the fail0verflow PS4 write-ups are **PS4**
research. Do not attribute them to PS5, and do not reuse a PS4 firmware range for a
PS5 claim. The PPPwn cross-attribution is the only `confirmed_false_claim` in the
current classification ledger; it is not a statement about 14.23 safety.

## Private or unverified claims (not public exploits)

- **Prolapse** — covered by Notebookcheck, 2026-11-04.
  A private `aio_multi_delete` attempt reported for 14.00/14.10; the article quotes
  Jose Coixao saying it did not cause memory corruption on console and that 14.20
  patched it. No public exploit, repository, or artifact. Grade C report; claim
  class `unverified`. **Do not describe it as a released public exploit.**
- **14.22 game dump** — covered by Notebookcheck, 2026-11-16.
  A claimed dump, not a jailbreak; the article says a full 14.22 jailbreak is not
  established. Grade C report; claim class `unverified`.
- **BootROM key leak** — covered by Tom's Hardware, 2026-01-01.
  Reported leak around 2025-12-31/2026-01-01; the article says the leak alone does
  not jailbreak a console. Grade C report; claim class `unverified`. No key material
  is stored.
- **PS5 14.23 WebKit demo (Mansour/SaudiDos)** — original X post 2026-11-27,
  relay 2026-11-28, reported by f0il.com 2026-11-30.
  Claimed browser-based chain on 14.23 ending in an ELF loader and Debug Settings.
  No write-up, source code, host page, offsets, or reproducible artifact; no public
  release planned. Grade D; claim class `unverified`. **Rumor, not a vulnerability
  entry.**

## Community

- **PS Dev Wiki — PS5** — https://www.psdevwiki.com/ps5/
  Community hardware/software reference. Grade C. Verify against primary sources.
- **Wikipedia — PlayStation 5** — https://en.wikipedia.org/wiki/PlayStation_5
  Tertiary summary. Grade C. Follow citations.

## Rule

A source's grade is a ceiling on any claim that relies on it alone.

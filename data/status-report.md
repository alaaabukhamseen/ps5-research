# PS5 research status

_generated: 2026-12-04T11:51:32Z_

## Firmware

| Version | Model | Build | Release | Hardware rev | Status |
|---|---|---|---|---|---|
| 14.23 | CFI-1216A | ? | ? | ? | unverified |

## Counts

- sources: 35
- vulnerabilities: 4
- leads: 15
- experiments: 2

## Leads (unverified by definition)

- [C/investigating] Orbis OS is FreeBSD-derived
- [B/supported] Hypervisor mediates privileged operations
- [B/supported] ps5-payload-dev provides post-exploitation tooling
- [B/supported] PPPwn is a PS4 exploit, not PS5
- [B/supported] BD-J sandbox escape research on PS5
- [B/supported] WebKit userland chains on PS5
- [C/investigating] Boot ROM is immutable and anchors trust
- [U/investigating] Firmware 14.23 has a verified public entry point
- [D/investigating] Target unit is CFI-1216A (Disc Edition) on firmware 14.23
- [B/supported] Relapse covers PS5 firmware up to 13.6
- [B/supported] Byepervisor-Reborn covers firmware 6.xx-13.60
- [C/inconclusive] Prolapse failed on 14.00/14.10 hardware
- [C/supported] 14.22 game dump is not a 14.22 jailbreak
- [C/supported] PS5 BootROM keys were reported leaked
- [D/inconclusive] 2026-11-27/28 PS5 14.23 WebKit demo claim

## Vulnerabilities

- [B/unverified] Relapse aio_multi_wait mode-0 waiter use-after-free — affected=PS5 firmwares up to and including 13.42 (offset tables 7.00-13.60), 14.23=not_affected
- [B/unverified] WebKit CSSFontFace lifetime use-after-free (Galberik) — affected=firmware 13.60 through 14.10, 14.23=not_affected
- [B/unverified] Byepervisor hypervisor bugs (firmware 2.50 and lower) — affected=2.50 firmwares and lower, 14.23=not_affected
- [B/unverified] Byepervisor-Reborn S3-resume NPT/hypercall bug — affected=6.xx-13.60; fully supported 13.60/13.20, 13.00 untested, 14.23=not_affected


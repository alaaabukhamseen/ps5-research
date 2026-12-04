# PS5-VULN-0001 — Relapse `aio_multi_wait` mode-0 waiter use-after-free

| Field | Value |
|---|---|
| ID | PS5-VULN-0001 |
| Class | kernel-lpe |
| Component | Orbis kernel (`aio` subsystem) |
| Disclosed by | Relapse authors (PS5 research community); BD-J port by EchoStretch, zecoxao, Claude |
| Disclosure date | 2026-09-29 (public release, per Ars Technica) |
| Primary source | https://github.com/zecoxao/BD-JB-Relapse (README); https://arstechnica.com/gaming/2026/09/ps5-jailbreaks-just-got-a-lot-more-useful/ |
| Affected versions (as stated) | "PS5 firmwares up to and including **13.42**"; offset tables 7.00–13.60 |
| Fixed in (as stated) | Not stated. Ars reports 14.00 patched the public path. |
| Firmware 14.23 status | **not_affected** — the discloser's stated range ends at 13.42/13.6, before 14.23 |
| Classification | `outside_published_support_range` — this is not a safety claim |
| Evidence grade | B |
| Reproduction status | not_attempted |
| Linked experiment | none |

## Summary

Relapse abuses a use-after-free in the `aio_multi_wait` path when called with
`mode = 0` (syscall 663 / `0x297`). The dangling waiter is reclaimed to corrupt a
`sysctl` OID, producing a slow kernel read/write primitive that is upgraded to a
fast pipe-based primitive. The chain then escalates privileges and hands control to
an ELF loader (`elfldr` on port 9021).

The BD-J port loads the kernel stage through BD-JB5, so no WebKit entry point is
required. The kernel bug is the shared object of interest; the entry point is
separate.

## Primary evidence

- URL: https://github.com/zecoxao/BD-JB-Relapse
- Retrieved (UTC): 2026-12-04
- Content hash: not archived (repository can change; record the commit when used)

## Affected-version reasoning

The README states: "PS5 firmwares up to and including **13.42**" and "Per-firmware
offset tables are included for **7.00 – 13.60**." Ars Technica independently
reports the chain works "up to firmware version 13.6."

14.23 is outside the stated range. `not_affected` here means "outside the
discloser's stated range," **not** "audited and found safe."

## Reproduction

- Experiment ID: none
- Result: not attempted
- Deviations from the disclosure: n/a

## Open questions

- Did 14.00 fix the `aio_multi_wait` bug itself, or only the WebKit entry?
- Is the `aio_multi_wait` code path still present in 14.23 with the waiter lifetime
  fixed?
- Does the BD-J entry remain usable on 14.23 independently of the kernel bug?

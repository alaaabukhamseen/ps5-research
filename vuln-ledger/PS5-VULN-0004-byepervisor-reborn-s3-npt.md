# PS5-VULN-0004 — Byepervisor-Reborn S3-resume NPT/hypercall bug

| Field | Value |
|---|---|
| ID | PS5-VULN-0004 |
| Class | hypervisor |
| Component | PS5 hypervisor (S3 resume / `startup_mp`) |
| Disclosed by | PS5Dev; bug initially found by theflow0, later reproduced with LLM assistance |
| Disclosure date | 2026 (repository) |
| Primary source | https://github.com/PS5Dev/Byepervisor-Reborn |
| Affected versions (as stated) | "**6.xx – 13.60**"; fully supported 13.60, 13.20, 13.00 untested |
| Fixed in (as stated) | Not stated. 14.00 "could work with modifications, but this is not provided." |
| Firmware 14.23 status | **not_affected** — outside the stated range |
| Classification | `outside_published_support_range` — this is not a safety claim |
| Evidence grade | B |
| Reproduction status | not_attempted |
| Linked experiment | none |

## Summary

On S3 (rest mode) resume, core 0 invokes the `startup_mp` hypercall to initialize
AP cores 1–15 and passes a reset vector (`rip`) as an argument. During this window,
an insecure Nested Page Table (NPT) configuration is applied on cores 1–15.
Shellcode can therefore run with read/write access to the hypervisor's address
space, including the VM Control Blocks (VMCBs).

After resume, XOM/xotext is disabled and write is enabled, allowing a kernel dump.
The payload is designed to run through `elfldr`. Hypervisor physical base differs
by model: `0x062800000` (non-Pro) and `0x8E0800000` (Pro).

## Primary evidence

- URL: https://github.com/PS5Dev/Byepervisor-Reborn
- Retrieved (UTC): 2026-12-04
- Bug write-up cited by the repo:
  https://github.com/soniciso1/ps5-hv-writeups/blob/main/s3-resume-startup_mp-ap-launch.md

## Affected-version reasoning

The README states: "PS5 hypervisor exploit for 6.xx – 13.60 firmware." It adds:
"With modifications, it could work on 14.00 as well, but this is not provided here,
especially since there is no public 14.00 kernel exploit anyways."

14.23 is outside the stated range. The phrase "could work on 14.00 with
modifications" is a hypothesis by the author, not a demonstrated 14.23 result.

## Reproduction

- Experiment ID: none
- Result: not attempted
- Deviations from the disclosure: n/a

## Open questions

- Did 14.20+ change the S3-resume NPT setup or `startup_mp` argument validation?
- Is the hypervisor physical base on 14.23 the same as 13.60?
- Does 14.23 still permit the rest-mode path the payload depends on?

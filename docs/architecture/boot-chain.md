# Boot chain — model and open questions

This is a **generic secure-boot model**, not a claim about the PS5 implementation.

```
power on
  -> immutable boot ROM
  -> first-stage loader (signature checked)
  -> subsequent loaders (signature checked)
  -> hypervisor
  -> Orbis kernel
  -> userland services
```

## PS5-specific evidence (B)

| Statement | Source |
|---|---|
| Hypervisor was embedded in the kernel in early versions | Byepervisor deck |
| From 3.00, the hypervisor is loaded in a separate region | Byepervisor deck |
| S3 (rest mode) resume invokes `startup_mp` on core 0 and applies an insecure NPT config on cores 1–15 | Byepervisor-Reborn README |
| Recent kernels use execute-only `libkernel` text (XOM) | BD-JB-Relapse README |

**Reported BootROM key leak (2025-12/2026-01, grade C):** trade press reported that
BootROM keys were published. Tom's Hardware states the leak alone does not
jailbreak a console. This repository stores no key material and does not treat the
leak as a 14.23 entry point. It does mean "immutable" should not be read as
"uncompromised."

## Hypotheses to test (none confirmed)

- H1: Each stage verifies the next stage's signature against a key rooted in
  on-die storage.
- H2: The hypervisor is measured/verified before the kernel runs.
- H3: Update packages are verified independently of the running OS.
- H4: There is a recovery or service mode with different verification rules.

## Evidence required before promoting a hypothesis

- A primary disclosure, vendor document, or your own reproducible observation.
- Firmware version and hardware revision attached.
- A description of the method that another researcher could repeat.

## Do not assume

A boot-chain weakness is not implied by the existence of a hypervisor, and the
presence of a hypervisor does not prove the boot chain is sound. Both directions
require evidence.

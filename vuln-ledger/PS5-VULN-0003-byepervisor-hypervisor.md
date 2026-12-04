# PS5-VULN-0003 — Byepervisor hypervisor bugs (firmware 2.50 and lower)

| Field | Value |
|---|---|
| ID | PS5-VULN-0003 |
| Class | hypervisor |
| Component | PS5 hypervisor |
| Disclosed by | Byepervisor authors (hardwear.io talk) |
| Disclosure date | deck uploaded 2026-03; talk covers early firmware |
| Primary source | https://hardwear.io/wp-content/uploads/2026/03/Byepervisor__Breaking_PS5_Hypervisor_Security.pdf |
| Affected versions (as stated) | "**2.50** firmwares and lower" |
| Fixed in (as stated) | 3.00 moved the hypervisor to a separate region; breaking 3.xx+ is described as harder |
| Firmware 14.23 status | **not_affected** — outside the stated range |
| Classification | `outside_published_support_range` — this is not a safety claim |
| Evidence grade | B |
| Reproduction status | not_attempted |
| Linked experiment | none |

## Summary

The deck analyses two hypervisor bugs on firmware ≤2.50:

1. Hypervisor jump tables used by hypervisor code were mapped in guest page tables.
   A guest kernel compromise could build a JOP/ROP chain into hypervisor context.
2. An NPT-construction special case allowed a fuller break of hypervisor and kernel
   integrity.

The chain disables Nested Paging and GMET through VMCB fields, then executes in
hypervisor context.

## Primary evidence

- URL: https://hardwear.io/wp-content/uploads/2026/03/Byepervisor__Breaking_PS5_Hypervisor_Security.pdf
- Retrieved (UTC): 2026-12-04
- Extracted text: `/tmp/opencode/ps5src/byepervisor.txt` (local working copy; not
  committed)
- SHA-256 of PDF: record when archiving; not computed here

## Affected-version reasoning

The deck states: "Hypervisor break is for 2.50 firmwares and lower" and "Starting
in 3.00, the hypervisor is loaded in a separate region." 14.23 is far outside this
range.

`not_affected` means "outside the disclosed range," not "the 14.23 hypervisor was
audited."

## Reproduction

- Experiment ID: none
- Result: not attempted
- Deviations from the disclosure: n/a

## Open questions

- Which of the two bugs, if either, survived the 3.00 redesign in a different form?
- Does the 14.23 hypervisor still map any jump tables into guest page tables?
- Are VMCB flags re-validated after a guest-induced VM exit on 14.23?

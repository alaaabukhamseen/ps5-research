# EXP-0001 — Baseline capture for firmware 14.23

| Field | Value |
|---|---|
| Status | planned |
| Model | CFI-1216A (owner-reported) |
| Edition | Disc (owner-reported) |
| Firmware | 14.23 (owner-reported; full build string: **not captured**) |
| Hardware revision | **not captured** |
| Created | 2026-12-04 |
| Owner | repository owner |

**Current authorization:** capture only. The console must not be connected to or
modified, and no firmware file may be downloaded for this baseline task. The PUP
steps below are conditional on separate, explicit authorization.

## Question

What is the exact identity of the target unit and the official update package:
model number, hardware revision, full firmware build string, and SHA-256 of the
official PUP?

## Hypothesis

- **H1:** The console UI reports a version label of `14.23`, and an official Sony
  PUP corresponding to that version can be retrieved and hashed.
- **H0:** The console reports a different version, or no official PUP can be
  matched to the reported version.

## Prediction (falsifiable)

If H1 is true, the console's system-information screen shows `14.23` (with a full
build string) and the rear label matches the owner-reported model `CFI-1216A`.
If PUP downloads are separately authorized, the official package retrieved through
Sony's support page has a stable SHA-256 across two downloads.

## Falsifier

If the console shows a different version label, or the PUP hash changes between
downloads, or no official PUP can be matched, H1 is refuted for this unit.

## Controls

- The console stays offline during capture; no system update is installed.
- No PSN account is attached.
- No exploit, payload, or modified file is used.
- No PUP is downloaded under the current baseline authorization. PUP handling is
  conditional on separate approval.
- If downloads are authorized, the PUP is stored outside Git and outside the 13 GB
  system disk if space is tight; two independent downloads are hashed to detect a
  truncated or substituted file.

## Method

1. On the console: **Settings → System → System Software → Console Information**
   (or the equivalent screen on this firmware). Photograph the screen; record the
   version label and the full build string exactly.
2. Confirm the rear label reads `CFI-1216A` (owner-reported) and record any visible
   hardware/die revision. Do not record the full serial number; keep only a redacted
   prefix if needed. If no revision marking is visible, leave it unknown.
3. On the host, open Sony's official page:
   `https://www.playstation.com/en-us/support/hardware/ps5/system-software/`.
   Confirm in a browser whether `14.23` is listed. Record the date and a screenshot
   hash. This is a read-only browser check; no file is downloaded.
4. **Conditional on separate authorization:** download the official update PUP
   twice, to separate paths. Do not use third-party mirrors.
5. **Conditional on separate authorization:** hash both files with `sha256sum`.
   Record size and hash. If the hashes differ, stop and treat the download as
   unreliable.
6. Update `data/firmware-matrix.csv` and the `firmware` row only with measured
   values. Move the status from `unverified` to `partially_verified` only after the
   version string and PUP hash agree.
7. Do **not** attempt any public exploit on this unit. This experiment is capture
   only.

## Tools

| Tool | Version | Purpose |
|---|---|---|
| Console UI | 14.23 (reported) | Read version/build/model |
| `sha256sum` | host coreutils | Hash the PUP |
| `stat` | host coreutils | Record size and mtime |
| Browser | host | Manual check of Sony's dynamic page |

## Results

- Observed: **pending**
- Runs: 0/2 downloads
- Artifacts: `artifacts/` (git-ignored for large files; commit hashes only)

## Interpretation

- Supports / contradicts / inconclusive: **pending**
- Alternative explanations: a regional PUP may differ; the console label may be
  obscured; the dynamic Sony page may not list every version.

## Confidence

**U** — no measurement yet. Do not fill this in with expected values.

## Follow-ups

- EXP-0002: PUP container triage (entropy, headers, signature blocks).
- EXP-0003: component inventory and hashes.
- Manual browser verification of the Sony version list.

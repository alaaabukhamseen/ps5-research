# EXP-0002 — Read-only container triage of the official 14.23 PUP

| Field | Value |
|---|---|
| Status | planned (blocked) |
| Depends on | EXP-0001 (measured build string) and **separate download authorization** |
| Firmware | 14.23 (owner-reported; unmeasured) |
| Created | 2026-12-04 |
| Method | `docs/methodology/firmware-inventory.md` §3–5 |

## Question

What can be learned about the official PUP's container from read-only
measurement: size, digests, generic signature at offset 0, and entropy profile?

## Hypothesis

- **H1:** The PUP matches no generic signature in `inventory.py signatures`, and at
  least 95% of its 64 KiB blocks are high-entropy (≥ 7.9 bits/byte). That would mean
  it is compressed and/or encrypted as a whole.
- **H0:** A generic format is recognised at offset 0, or a substantial share of
  blocks is low-entropy (plaintext structures).

## Prediction / falsifier

- H1 is supported if `format = unknown` and `high_entropy_blocks / blocks ≥ 0.95`.
- H1 is refuted by a recognised format or by a high-entropy share below 0.95.
- Either result is publishable. Neither says anything about 14.23's security.

## Controls

- Two independent downloads. Their SHA-256 must match before triage.
- Files are stored outside Git and outside the repository directory.
- No decryption, extraction, key use, or console contact.

## Method

1. `repro.sh /path/to/download1/PS5UPDATE.PUP /path/to/download2/PS5UPDATE.PUP`
2. Confirm the digests match and record both manifests' SHA-256 in **Results**.
3. Transcribe `format`, `entropy.blocks`, and `entropy.high_entropy_blocks` from the
   manifest. Do not round or summarise beyond the recorded values.

## Results

- Observed: **pending**
- Runs: 0/2

## Interpretation

**Pending.** "High entropy" must be written as "compressed or encrypted". It must not
be written as "encrypted".

## Confidence

**U** — no measurement.

# EXP-0000 — <title>

Copy this directory to `experiments/EXP-NNNN-<slug>/`, then add the experiment to
the seed in `tools/firmware_db.py` (`make check` fails if the directory and the DB
row disagree). Pre-register everything above **Results** before running anything.

| Field | Value |
|---|---|
| Status | planned / running / completed / abandoned |
| Firmware | measured build string, or `unknown` (never a value read from a file name) |
| Hardware revision | measured, or `unknown` |
| Created (UTC) | |
| Owner | |
| Depends on | other EXP ids, and any authorization this needs |
| Related lead / ledger id | |

## Question

What single question does this experiment answer?

## Hypothesis

- **H1:**
- **H0:**

## Prediction (falsifiable)

If H1 is true, then <observable> will occur under <condition>.

## Falsifier

If <observable> does not occur, H1 is refuted for this configuration.

## Controls

What is held fixed (firmware, hardware, tool versions, network state)?

## Safety and scope check

- [ ] Non-destructive: nothing is written to the console, and no firmware is installed.
- [ ] No exploit, payload, or jailbreak file is acquired or executed.
- [ ] No key material, serial number, or account data is recorded.
- [ ] Any download is from an official source and separately authorized.

## Method

1.
2.
3.

## Tools

| Tool | Version | Purpose |
|---|---|---|
| `tools/inventory.py` | 1.0.0 | hashes, format signature, entropy, provenance |
| | | |

## Inputs and provenance

| Artifact | Source id | Acquired (UTC, method) | SHA-256 | Manifest |
|---|---|---|---|---|
| | | | | `data/manifests/…` |

## Results

- Observed (raw, no interpretation):
- Runs: n/N (each run's `repro.sh` output hashed)
- `inventory.py verify` on stored artifacts: pass / fail
- Artifacts: `artifacts/` (git-ignored); commit only manifests and hashes

## Interpretation

| Statement | Grade (A/B/C/D/H) | Basis |
|---|---|---|
| | | |

- Supports / contradicts / inconclusive:
- Alternative explanations:

## Confidence

A / B / C / D / U, with rationale. `U` until there is a measurement.

## Follow-ups

-

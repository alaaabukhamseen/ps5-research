# PS5 Security Research Repository

Independent, reproducible research environment for studying the PlayStation 5,
with the current target being a personally owned **PS5 Disc Edition (CFI-1216A)**
reported as **firmware 14.23**.

> **Status (2026-12-04):** source-verified knowledge base, no 14.23 finding.
> 14.23 remains `unverified`. Full public chains retrieved for this audit stop at
> 13.60; the furthest userland-only chain reaches 14.10; one private 14.00/14.10
> attempt is reported to have failed; and a 2026-11-27/28 14.23 video claim is
> unverified. “Outside the published support range” is **not** proof that 14.23 is
> patched or safe. Do not promote a claim without evidence that satisfies
> `docs/methodology/evidence-grading.md`.

**Start here:**

- `docs/device-profile.md` — current target identity and unknowns.
- `reports/device-baseline.md` — baseline report and open questions.
- `reports/evidence-audit.md` — 15-lead evidence audit and 14.23 applicability.
- `reports/evidence-corrections.md` — Phase 4 classification corrections.
- `docs/audit/2026-12-04-project-audit.md` — what was wrong and what changed.
- `docs/research/lead-verification-2026-12-04.md` — claim-by-claim evidence.
- `docs/architecture/security-architecture.md` — evidence-tagged architecture.
- `docs/architecture/README.md` — Phase 5 coverage map (facts vs. hypotheses per topic).
- `docs/architecture/update-architecture.md` — system software update path (vendor facts + hypotheses).
- `docs/architecture/devkit-testkit.md` — what is and is not publicly known about development kits.
- `docs/methodology/firmware-inventory.md` — Phase 6 method: version identification, hashing, inventory, provenance.
- `docs/methodology/quality-gates.md` — Phase 7 gates: what `make check` / `make test` enforce.
- `reports/dashboard.md` — generated status dashboard (`make dashboard`).
- `data/exploit-coverage.csv` — public chains vs. firmware ranges and claim status.

## Principles

1. **No fabrication.** Every factual row in the database points at a source or is
   explicitly marked `unverified`.
2. **Hypotheses are labeled.** A lead, a rumor, and a confirmed finding are
   different objects with different schemas.
3. **Reproducibility first.** Experiments record tool versions, hashes, and
   commands so another person can repeat them.
4. **No piracy, no DRM circumvention, no third-party targets.** See `SCOPE.md`.

## Quick start

```bash
make env      # audit the host toolchain -> data/env-report.txt
make verify   # fetch registered sources, hash them, log status
make db       # create and seed the SQLite research database
make report   # print a Markdown status report
make check    # validate JSON, CSV, Python, and shell files
```

The database lives at `db/ps5_research.db` (generated, not committed).

## Layout

| Path | Purpose |
|---|---|
| `docs/architecture/` | Hardware, software stack, boot chain, memory protection, security architecture |
| `docs/attack-surface/` | Per-surface notes and index |
| `docs/audit/` | Project audits and corrections |
| `docs/research/` | Claim verification, device baseline, and evidence notes |
| `reports/` | Generated and written summaries for the current baseline |
| `docs/methodology/` | Evidence grading, firmware analysis, experiment protocol |
| `docs/legal/` | Legal and disclosure notes (not legal advice) |
| `sources/` | Source registry, bibliography, verification log |
| `data/` | Firmware matrix, exploit coverage, environment report, extracted metadata |
| `vuln-ledger/` | One file per vulnerability entry + template |
| `experiments/` | One directory per experiment + template |
| `tools/` | Environment audit, source verifier, database CLI |
| `db/` | SQLite schema and generated database |

## Current firmware status

| Field | Value |
|---|---|
| Model | `CFI-1216A` (Disc Edition, as reported by owner) |
| Target version label | `14.23` (as reported by owner) |
| Full build string | **not captured** |
| Release date | **not verified** |
| Hardware / die revision | **not captured** |
| Kernel / hypervisor versions | **not verified** |
| Public vulnerability status | **no verified public entry point known to this project** — not "safe", not "vulnerable"; 14.23 = **UNKNOWN / NOT VERIFIED** |
| Nearest public chains | Relapse ≤13.6; BD-JB-Relapse ≤13.42; Byepervisor-Reborn 6.xx–13.60; Galberik 13.60–14.10 (14.20+ patched per discloser); Prolapse private 14.00/14.10 attempt reported failed; 2026-11-27/28 14.23 video claim unverified |

Task 0 is to replace the unknowns with measured values. See
`docs/methodology/firmware-analysis.md`, Phase 0.

## Toolchain

Run `make env` for the live report. The design assumes a Debian/Ubuntu host and
Python 3.12 stdlib only for the repository tooling, so the repo works before any
optional reverse-engineering package is installed. See `docs/toolchain.md`.

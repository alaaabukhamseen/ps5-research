# Source registry and verification

## Files

| File | Purpose |
|---|---|
| `sources.json` | Canonical machine-readable registry |
| `classifications.json` | Evidence class per claim-bearing source, with append-only history |
| `history/corrections-2026-12-04.jsonl` | Append-only record of prior and new lead/source values |
| `primary-sources.md` | Human-readable list with usage notes |
| `bibliography.bib` | BibTeX for citations |
| `verification-log.jsonl` | Append-only record of every fetch (generated) |
| `verification-status.json` | Latest result per source (generated) |

## Adding a source

1. Add an entry to `sources.json` with a stable `id`, URL, publisher, type, and grade.
2. Run `make verify` (or `python3 tools/verify_sources.py --only <id>`).
3. Check `verification-status.json` and the new line in `verification-log.jsonl`.
4. If the URL is blocked to bots, record that and verify manually in a browser;
   note the date and what you saw.

## Claim classifications

`sources/classifications.json` records the 14.23-relevant evidence class for
sources that carry a claim. Tool, standards, and reference-only sources (for example
`ghidra`, `nvd`, `sony-ps5-oss`) intentionally have no entry. It is additive: it does not rewrite `sources.json`,
and each entry keeps a history of prior labels. The classes are:

- `confirmed_false_claim` — a specific claim is contradicted by retrieved evidence;
- `outside_published_support_range` — the artifact's stated support ends before 14.23
  (this is **not** proof that 14.23 is patched or immune);
- `patched_per_documented_evidence` — the discloser states the bug/path is fixed
  below 14.23 (still not an independent 14.23 test);
- `unverified` — a claim exists but no reproducible public artifact was established;
- `unknown` — no version-bound evidence either way;
- `confirmed_identity_only` — only the owner-reported target identity is confirmed.

## What the verifier records

- HTTP status and final URL
- response size (capped) and SHA-256 of the fetched body
- UTC timestamp
- error type if the fetch failed

It does **not** judge truth. It proves *what was retrieved and when*.

## Grading reminder

`A` vendor/primary · `B` credited researcher · `C` community · `D` unverified ·
`U` unknown. See `docs/methodology/evidence-grading.md`.

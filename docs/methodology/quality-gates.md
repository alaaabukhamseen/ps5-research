# Research quality gates (Phase 7)

**Written:** 2026-12-04. A change is ready to commit only when both gates pass. GitHub Actions
(`.github/workflows/quality-gates.yml`) runs the same commands on every push and
pull request, offline:

```bash
make db && make check && make test && make dashboard
```

## 1. `make check` — repository invariants

| Area | Invariant | Implemented in |
|---|---|---|
| Files | Required governance, method, data, and tool files exist | `tools/check_repo.py` |
| Source registry | Valid JSON, unique ids, valid grades, http(s) URLs | `check_repo.py` |
| Evidence grading | A source's grade does not exceed the ceiling for its type (table below) | `consistency.check_grade_ceilings` |
| Classifications | Valid claim classes, ids registered, non-empty history | `check_repo.py` |
| History | `sources/history/*.jsonl` parses; every record has type, date, and object | `check_repo.check_history` |
| CSV | Constant column count; every `source_id(s)` value is registered | `check_repo.py`, `consistency.check_csv_source_ids` |
| Database | `integrity_check` ok; no foreign-key violations; source ids equal `sources.json` | `check_repo.check_database` |
| Target | Firmware 14.23 stays `unverified`; `data/firmware-matrix.csv` agrees with the DB | `check_database`, `consistency.check_firmware_matrix_vs_db` |
| Central conclusion | Lead "Firmware 14.23 has a verified public entry point" is not `supported` or `refuted` | `consistency.check_central_conclusion` |
| Rumor isolation | The 14.23 WebKit demo rumor is not in or linked to the vulnerability ledger | `check_database` |
| Ledger | `vuln-ledger/PS5-VULN-000N-*.md` pairs with `vulnerability.id = N`. The 14.23 status and evidence grade must match | `consistency.check_ledger_vs_db` |
| Experiments | Each `experiments/EXP-*` has `README.md` and `repro.sh`. Directories and DB rows agree | `consistency.check_experiments` |
| Lead sources | A lead's `source_id` is linked in `lead_source` as `primary`. A `supported` lead needs at least one `primary` or `supports` link; `context` links alone are not support | `consistency.check_lead_sources` |
| Rebuild | A fresh `make db` reproduces the live DB exactly. A correction made only with `update-lead` would be lost on rebuild, so it must also go in the seed | `consistency.check_seed_reproduces_db` |
| Documentation | Repo paths named in Markdown exist, except placeholders and git-ignored locations. Phase 5 docs cite only registered source ids | `consistency.check_doc_links`, `check_repo.check_doc_source_ids` |
| Code | Python compiles; shell scripts pass `bash -n` | `check_repo.py` |

### Grade ceilings by source type

| Source type | Highest grade |
|---|---|
| vendor, standard | A |
| researcher, tool | B |
| community, tertiary | C |
| social, video, owner_observation | D |

`U` (unknown) is always allowed. A claim may be **promoted** only by the rules in
`evidence-grading.md`, through a new claim record. The source keeps its grade.

## 2. `make test` — tool behavior

Unit tests use synthetic files and in-memory databases only. They never use
firmware, network, or the console.
- `tests/test_inventory.py` covers hashing, format and entropy, read-only behavior,
  symlinks, verify, and compare.
- `tests/test_firmware_db.py` covers the seed, idempotent reseeding, and `update-lead --clear-source`.
- `tests/test_consistency.py` checks that every gate above fails when it should. It
  also checks that the dashboard verdict changes if the central lead or the firmware
  status changes.

## 3. `make dashboard` — status at a glance

`reports/dashboard.md` is generated from the DB, the registry, the verification log,
and the architecture docs. It is never edited by hand. It shows:
- the 14.23 verdict;
- target identity;
- counts and the grade × type grid;
- source reachability and content drift;
- leads, ledger, experiments, and open `H-` hypotheses;
- informational findings that do not fail the gate.

## 4. Changing the central conclusion

The 14.23 verdict is guarded on purpose. To change it:
1. Have new, reproducible evidence (`evidence-grading.md`, "confirmed" rules).
2. Append a correction record to `sources/history/`.
3. Update the lead with `firmware_db.py update-lead`.
4. Update `check_central_conclusion` in the same commit, with the reason.

A failing gate is the system working, not an obstacle to route around.

# Phase 4 validation — 2026-12-04

**Scope:** mechanical and consistency checks run against the repository as it stood
after the audit. No console, network download, or exploit material was used.
**Result:** all mechanical checks pass. Four semantic inconsistencies remain open
and need an owner decision (listed in section 3). Firmware 14.23 remains
**UNKNOWN / NOT VERIFIED**.

## 1. Command results (actual output)

| Check | Command | Result |
|---|---|---|
| Repository check | `make check` | `CHECK OK: 18 required files, 33 sources, 2 CSV files, 3 Python tools, 3 shell scripts` (exit 0) |
| SQLite integrity | `PRAGMA integrity_check` on `db/ps5_research.db` | `ok` |
| SQLite foreign keys | `PRAGMA foreign_key_check` | no rows |
| Source JSON | `json.load(sources/sources.json)` | valid; 33 ids, equal to DB `source` ids (no json-only or db-only ids) |
| Classification JSON | `json.load(sources/classifications.json)` | valid; 19 entries, unique ids, all with non-empty `history` |
| CSV columns | `data/firmware-matrix.csv`, `data/exploit-coverage.csv` | every row has 10 columns |
| Python syntax | `py_compile tools/*.py` | OK |
| Shell syntax | `bash -n tools/check_env.sh` | OK |
| Lead ids/titles | DB `lead` table | 15 rows, no duplicate titles |
| Allowed statuses | DB CHECK constraints | enforced by schema; no violating rows |
| Firmware row | DB `firmware` | 1 row, `14.23`, `verification_status = unverified` |
| Rumor isolation | DB `vulnerability` titles | 4 rows; none is the 2026-11-27/28 WebKit demo claim |
| History file | `sources/history/corrections-2026-12-04.jsonl` | 17 records, all parse; prior/new values present |
| Environment audit | `make env` | `wrote data/env-report.txt` (read-only script) |
| Status report | `python3 tools/firmware_db.py report` | regenerated to `data/status-report.md` |

## 2. Counts (handoff vs. actual)

| Item | Handoff | Actual DB |
|---|---|---|
| Sources | 29 | 33 |
| Vulnerabilities | 4 | 4 |
| Leads | 14 | 15 (lead 15 is the 2026-11-27/28 rumor) |
| Experiments | 1 | 1 |
| Firmware rows | 1 | 1 |

## 3. Open inconsistencies (not changed; need owner decision)

1. **`not_affected` for 14.23 in the vulnerability ledger.** `vulnerability.firmware_14_23`
   is `not_affected` for all four entries (DB ids 1–4; `vuln-ledger/PS5-VULN-000{1..4}`).
   The Phase 4 taxonomy in `reports/evidence-corrections.md` says an out-of-range
   claim is `outside_published_support_range`, which does **not** prove the bug is
   absent on 14.23. The ledger README allows `not_affected` only as "outside the
   discloser's range". The handoff says to keep the ledger unchanged, so nothing was
   changed. Options: keep `not_affected` with the caveat, or change the four values to
   `unknown` (history record first).
2. **Lead status labels.** Lead 13 (14.22 game dump) and lead 14 (BootROM key leak)
   are `supported` in the DB. The corrections report classifies both as `unverified`.
   The schema has no `unverified` status. Options: map to `needs_source` or
   `inconclusive`, or leave as is with the note in `notes`.
3. **Correction-report labels.** `reports/evidence-corrections.md` calls the 14.22 dump
   "L12" and BootROM "L13". The DB ids and history file use 13 and 14.
   Titles are the stable key.
4. **Source-level classifications.** 14 sources have no entry in
   `sources/classifications.json`. That is not a failure in `check_repo.py`, but it
   should be stated as a policy (claim-bearing sources only) in the README.

## 4. Repository state

- No git commits; `user.name` and `user.email` unset (not changed; no commit made).
- `db/ps5.db` is a 0-byte stray file. `db/ps5_research.db` is the real database.
  It is not removed; deletion needs owner approval.
- Disk: 13 GB free on `/` (95% used), not ~25 GB as the handoff states.
- `tools/__pycache__/` (gitignored, regenerable) was removed after the syntax check.

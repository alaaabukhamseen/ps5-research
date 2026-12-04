# Project audit — 2026-12-04

**Scope:** read-only inspection of the repository as it existed before this audit,
plus live retrieval of the sources needed to check its claims.
**Target:** personally owned PS5 reported as firmware **14.23** (still `unverified`).
**Method:** every file was read; claims were checked against discloser-controlled
pages where possible. No console was touched. No package was installed.

## 1. Inventory and state

| Area | Files | State |
|---|---|---|
| Governance | `README.md`, `SCOPE.md`, `ETHICS.md`, `docs/legal/README.md` | Sound; scope and prohibitions are explicit |
| Architecture | `docs/architecture/{hardware,software-stack,boot-chain,memory-protection}.md` | Useful baseline, but several confidence tags are too high |
| Methodology | `docs/methodology/{evidence-grading,firmware-analysis,experiment-protocol}.md` | Strong; grading and pre-registration rules are usable |
| Sources | `sources/sources.json`, `primary-sources.md`, `bibliography.bib`, verification logs | Registry works; one stale URL and several missing primary sources |
| Data | `data/firmware-matrix.csv`, `data/env-report.txt` | 14.23 correctly `unverified`; no exploit-coverage matrix |
| Database | `db/schema.sql`, `tools/firmware_db.py` | Schema is coherent; leads cannot be updated in place; `firmware_14_23` is hard-coded |
| Ledger | `vuln-ledger/{README,template}.md` | Good template; zero entries |
| Experiments | `experiments/README.md`, `EXP-0000-template/` | Template only; Phase 0 not started |
| VCS | `.git` | Repository initialized, **no commits** |

The design principle is correct: `lead` is explicitly not `vulnerability`, and the
firmware row starts `unverified`. That should not be weakened.

## 2. Findings

Severity is about research risk (chance of publishing a wrong claim), not code risk.

### F-01 — Stale Sony URL (medium) — **corrected**

`sources/primary-sources.md` cited
`https://www.playstation.com/en-us/support/system-updates/ps5/`, which returns
**HTTP 404** (checked 2026-12-04). The working page is
`https://www.playstation.com/en-us/support/hardware/ps5/system-software/`
(HTTP 200, already correct in `sources/sources.json`).

**Action:** replaced the stale URL and added a note that the page renders version
numbers dynamically.

### F-02 — Hardware confidence inflated (high) — **corrected**

`docs/architecture/hardware.md` labels every row **B** while citing
`wikipedia-ps5`. Under `docs/methodology/evidence-grading.md`, Wikipedia is a
tertiary source and therefore **C**. The underlying Sony/Digital Foundry
citations were not retrieved, so B was not earned.

**Action:** downgraded the table to **C** and stated that B requires following the
Wikipedia citations to the primary source.

### F-03 — Generic secure-boot model presented as PS5 evidence (high) — **corrected**

`docs/architecture/software-stack.md` gave the boot ROM and signed loaders **B**
with the caveat "general console design; PS5 specifics not vendor-published."
A generic model is not B-grade evidence about the PS5. This is the same error as
F-02 in a different form.

**Action:** downgraded to **C** and added an explicit "generic model, not a PS5
claim" label.

### F-04 — FreeBSD lineage is not vendor-confirmed (medium) — **kept as C**

Sony's PS5 open-source notice
(`https://doc.dl.playstation.net/doc/ps5-oss/index.html`, retrieved 2026-12-04)
lists **WebKit, WebKit-JavaScriptCore, FFmpeg, Eigen, cairo, Public Suffix List**
and other components. It does **not** list FreeBSD on the page text retrieved.
That does not disprove a FreeBSD lineage; it means the lineage remains a
community/analysis claim, not an A-grade vendor statement.

**Action:** kept at **C**; added the OSS page as the vendor-confirmed component
source. Do not upgrade to B without a primary disclosure or binary evidence.

### F-05 — Four leads were stale or resolvable (high) — **updated**

| Lead | Was | Now |
|---|---|---|
| BD-J sandbox escape | `D/needs_source` | `B/supported` — TheOfficialFloW `BD-JB` (2022), plus `BD-JB-Relapse` (2026) |
| WebKit userland chains | `D/needs_source` | `B/supported` — `galberik-userland` (13.60–14.10, patched 14.20+) |
| Boot ROM immutable | `C/needs_source` | `C/investigating` — still a model, not a PS5-specific disclosure |
| 14.23 public entry point | `U/needs_source` | `U/investigating` — no public chain covers 14.23; null hypothesis remains |

### F-06 — No exploit-coverage artifact (medium) — **added**

The database stores individual leads but cannot answer "which public chain covers
which firmware?" at a glance.

**Action:** added `data/exploit-coverage.csv` with the discloser's stated ranges
and a `covers_14_23` column.

### F-07 — Leads cannot be updated and hold one source (medium) — **tooling extended**

`lead` has a single `source_id`, and `firmware_db.py` had no `update-lead`
subcommand, so the seed's `INSERT OR IGNORE` could never correct a stale lead.

**Action:** added `update-lead`; documented that multi-source support is a known
schema limitation. The schema was not destructively migrated.

### F-08 — Zero vulnerability entries, but public disclosures exist (medium) — **added**

The empty table was the right default, but by 2026-12-04 there are public
disclosures with explicit firmware ranges (Relapse, Galberik, Byepervisor). None
affects 14.23. Recording them as `not_affected` (with the discloser's range in
`affected_versions`) is more useful than leaving the table empty, provided the
`not_affected` value is tied to the stated range and not to a safety claim.

**Action:** added four entries to `vuln-ledger/` and the database. All are
`status=unverified` (we have not reproduced them) and all carry
`firmware_14_23=not_affected` **only because the discloser's range ends before
14.23**. This is not a claim that 14.23 is secure.

### F-09 — 14.23 is not confirmed by a primary source (high) — **unchanged**

The Sony system-software page returns 200 but renders the version list
dynamically; the retrieved text did not contain `14.23`. The release-notes URL
used by older community posts returns 404. A community article claims 14.23
exists, but it could not be retrieved (transport error).

**Action:** 14.23 stays `unverified`. Phase 0 must capture the on-console version
string and the official PUP hash.

### F-10 — BootROM key leak absent from the model (medium) — **added as a lead**

Multiple outlets reported a PS5 BootROM key leak around 2025-12-31/2026-01-01.
Tom's Hardware explicitly notes the leak alone does not produce a jailbroken
console. It matters for the threat model (root-of-trust compromise) but is **not**
evidence of a 14.23 entry point.

**Action:** added a `C/supported` lead and a section in the architecture document.
No key material is stored or reproduced.

### F-11 — No commit, tests, or CI (low) — **unchanged**

`git log` fails with "does not have any commits yet"; `user.name` and `user.email`
are unset. Python files compile and the shell scripts parse, but there is no
automated test suite.

**Action:** documented; no commit was made because identity is not configured.

### F-12 — `firmware_14_23` is target-specific (low) — **documented**

The `vulnerability` table hard-codes the target version. That is acceptable for a
single-target repository but will not generalize to a multi-firmware matrix.

**Action:** noted in the schema comments; no migration.

## 3. What is sound and should not change

- The **lead ≠ vulnerability** separation.
- The **A/B/C/D/U** vocabulary and promotion rules.
- `firmware_14_23` defaulting to `unknown`.
- The rule that a single D source never becomes confirmed.
- The non-destructive experiment template and `repro.sh`.
- Keeping firmware images and keys out of Git.
- The stdlib-only tooling choice (works without `pip`).

## 4. Changes made by this audit

| File | Change | Reason |
|---|---|---|
| `sources/primary-sources.md` | Corrected Sony URL; added OSS page | F-01, F-04 |
| `docs/architecture/hardware.md` | B → C; added note | F-02 |
| `docs/architecture/software-stack.md` | B → C; added OSS/WebKit facts | F-03, F-04 |
| `sources/sources.json` | Added 10 sources | F-05, F-08, F-10 |
| `tools/firmware_db.py` | Added `update-lead`; new seed leads | F-05, F-07 |
| `data/exploit-coverage.csv` | New | F-06 |
| `docs/research/lead-verification-2026-12-04.md` | New | Phase 2 output |
| `docs/architecture/security-architecture.md` | New | Phase 3 output |
| `vuln-ledger/PS5-*.md` | New entries | F-08 |

## 5. Residual risks

1. **False confidence from absence.** No public 14.23 chain does not mean 14.23 is
   safe. The correct statement is "no verified public entry point is known to this
   project as of 2026-12-04."
2. **Secondary-source drift.** Several 2026 claims come from trade press quoting
   X posts. They are graded C/D and must not be promoted without the original post
   or a reproducible artifact.
3. **Dynamic vendor pages.** Automated fetch cannot prove a version exists when the
   page renders client-side. Manual browser capture is required.
4. **Single-source leads.** The schema cannot express "two independent sources
   agree"; that must be written in `notes` until the schema changes.

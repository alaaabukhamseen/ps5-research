# Device baseline report — 2026-12-04

**Target:** Sony PlayStation 5 Disc Edition, model **CFI-1216A**
**Firmware:** **14.23** (owner-confirmed)
**Baseline verdict:** recorded, **not independently verified**

## 1. Summary

The project now has a named research target: a **PS5 Disc Edition, CFI-1216A**,
reported by its owner to run firmware **14.23**. This is a first-hand owner
observation, not a measurement made by the project. No connection to the console,
firmware download, software installation, or exploit research was performed.

The database records the model and firmware label, links them to the
owner-observation source, and keeps `verification_status = unverified`. Unknown
fields remain empty rather than being inferred.

## 2. Evidence status

| Field | Value | Source | Verification |
|---|---|---|---|
| Manufacturer | Sony Interactive Entertainment | Owner report | Owner-confirmed |
| Product | PlayStation 5 | Owner report | Owner-confirmed |
| Edition | Disc Edition | Owner report | Owner-confirmed |
| Model | **CFI-1216A** | Owner report, 2026-12-04 | Owner-confirmed |
| Firmware label | **14.23** | Owner report, 2026-12-04 | Owner-confirmed |
| Research date | 2026-12-04 | Project record | Confirmed |
| Research host | Ubuntu 24.04.5 LTS | `/etc/os-release` | Confirmed locally |

Registry source: `owner-observation-2026-12-04` (grade **D**).

**Grade D means first-hand but unverified.** It does not mean the owner is wrong;
it means the project has not independently corroborated the values with an
on-console capture or a second source.

## 3. Unknown fields

These were deliberately left unknown:

- full firmware build identifier / build string;
- firmware release date;
- hardware / die revision (the model number is not a die revision);
- board revision markings;
- kernel version;
- hypervisor version;
- region/SKU details beyond the model string;
- official PUP SHA-256 (no download was permitted);
- serial number (deliberately not recorded).

## 4. Database state after the update

Actual state from `python3 tools/firmware_db.py report`:

- firmware rows: 1
- model on the `14.23` row: `CFI-1216A`
- verification status: `unverified`
- sources: 29
- vulnerabilities: 4 (unchanged; all `unverified`)
- leads: 14 (one new observation lead)
- experiments: 1 (`EXP-0001-baseline-14-23`, planned)

The baseline update used only the existing schema: the nullable `model` column on
`firmware`, one new `source` row, one new `lead` row, and an update to the existing
firmware row. A later evidence audit on the same date added two registry sources
(`bdj-jb5`, `relapse-ntfargo`) and corrected two lead mappings; see
`reports/evidence-audit.md`. No table was added, removed, or redesigned.

## 5. Documentation check

Searched the repository for conflicting model or edition assumptions
(`CFI-1xxx`, `CFI-2xxx`, "Slim", "Digital Edition", "1 TB", "825 GB",
"1200 series", "1000 series").

- No document claims the target is a different model or edition.
- `docs/architecture/hardware.md` contains a **generic** PS5/PS5 Pro hardware
  baseline; its "PS5 Pro" row is explicitly labelled and is not a claim about the
  target.
- The target-specific section was added to `docs/architecture/hardware.md`.
- `docs/research/target-unit-2026-12-04.md` already described the same unit; it now
  points to `docs/device-profile.md` as the canonical profile.
- `experiments/EXP-0001-baseline-14-23/README.md` was updated to name the model and
  to mark PUP download steps as conditional on separate authorization.

**No incorrect model/firmware assumption was found.**

## 6. Unresolved questions

1. What is the exact full build string shown by the console?
2. Is `14.23` listed on Sony's official system-software page on 2026-12-04?
3. What hardware/die revision is present (if visible without disassembly)?
4. Does the rear label match `CFI-1216A`?
5. If downloads are later authorized, what is the official PUP SHA-256, and is it
   stable across two downloads?

## 7. Recommended next research task

Run **EXP-0001 baseline capture** with the owner, capture-only:

- photograph/transcribe the console information screen;
- confirm the rear-label model;
- record the full build string and any visible revision;
- manually check Sony's version page in a browser;
- update the CSV and DB only with measured values.

Do **not** install updates, attach a PSN account, run an exploit, or download
firmware under the current authorization.

## 8. Validation

| Check | Result |
|---|---|
| `make check` | **OK** — 18 required files, 33 sources, 2 CSVs, 3 Python tools, 3 shell scripts |
| `firmware_db.py list firmware` | `14.23  unverified  model=CFI-1216A  build=?  release=?  hw_rev=?` |
| `make clean && make db` | **OK** — 33 sources, 4 vulnerabilities, 15 leads, 1 experiment; second seed added no duplicates |
| CSV column consistency | **OK** (checked by `make check`) |
| JSON validity | **OK** (checked by `make check`) |
| Python/shell syntax | **OK** (checked by `make check`) |

## 9. Constraints observed

- Console not connected to or modified.
- No firmware files downloaded.
- No software installed.
- No existing research deleted.
- No exploit, jailbreak, payload, or security-bypass investigation performed.

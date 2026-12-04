# Vulnerability ledger

One Markdown file per entry, named `PS5-VULN-XXXX-<slug>.md`, plus a matching
row in the SQLite `vulnerability` table. Use `vuln-ledger/template.md`.

## Rules

- A **lead** is not a vulnerability. Leads live in the database `lead` table and
  carry `needs_source` or `investigating`.
- A **vulnerability** entry requires a primary disclosure (or your own reproduced
  experiment) and an explicit affected-version statement from that source.
- `firmware_14_23` defaults to **`unknown`**. Set `affected` or `not_affected`
  only with evidence.
- `not_affected` is **not** a safety verdict. It means the discloser's stated
  range ends before 14.23, or the discloser states a patch below 14.23. Every
  entry also carries a `Classification` row using the Phase 4 taxonomy:
  `outside_published_support_range`, `patched_per_documented_evidence`,
  `unverified`, `unknown`, or `confirmed_false_claim`.
- Do not add a rumor or an unverified private claim to this ledger. It belongs in
  the `lead` table with `lead_type=rumor`.
- Never infer an affected range from a filename, a video title, or a forum post.

## Required fields

- Class, component, discloser, disclosure date, primary URL
- Affected versions **as stated by the discloser**
- Fixed-in version, if stated
- Your reproduction status: `not_attempted` / `failed` / `partial` / `reproduced`
- Evidence grade

## Adding an entry

```bash
python3 tools/firmware_db.py add-vuln \
  --title "Example" --class "webkit" --component webkit \
  --disclosed-by "Researcher" --date 2025-01-01 \
  --affected "as stated by source" --fixed-in "unknown" \
  --grade B --status unverified --firmware-14-23 unknown
```

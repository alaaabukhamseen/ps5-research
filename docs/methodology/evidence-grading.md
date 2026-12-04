# Evidence grading

Every source and every claim carries a grade. The database enforces the same
vocabulary (`A`, `B`, `C`, `D`, `U`).

| Grade | Meaning | Examples |
|---|---|---|
| **A** | Primary, authoritative | Vendor documentation, official release notes, CVE/NVD record, standard/spec |
| **B** | Credited technical disclosure | Named researcher write-up, conference talk with slides, peer-reviewed paper, maintained source repository |
| **C** | Community-compiled | Console wiki, curated forum index, Wikipedia (tertiary) |
| **D** | Unverified | Forum rumor, social post, unattributed video |
| **U** | Unknown | No source yet |

## Promotion rules

- A claim starts at its source grade, not higher.
- To promote a `C` claim to `B`, find the underlying primary disclosure.
- To promote any claim to **confirmed**, you need either:
  - two independent `A`/`B` sources that agree, or
  - one `A`/`B` source **and** your own reproducible experiment.
- A single `D` source never becomes confirmed, regardless of repetition.

## Version binding

A claim about a vulnerability is only meaningful with:

- the exact firmware version/build string,
- the hardware revision if relevant,
- the discloser's stated affected range,
- a date.

If any of those is missing, the database field is `unknown`, not a guess.

## Source-type ceilings

A source cannot be graded above its type's ceiling: vendor/standard A, researcher/tool B,
community/tertiary C, social/video/owner observation D. Enforced by `make check`
(see `docs/methodology/quality-gates.md`).

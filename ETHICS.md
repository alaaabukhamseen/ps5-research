# Ethics and research conduct

## Evidence discipline

- Never present a hypothesis as a finding.
- Never fill a database field with a plausible-looking value. Use `unknown`.
- Every source has a grade (A–D) and an access record. See
  `docs/methodology/evidence-grading.md`.
- Negative and inconclusive results are recorded, not deleted.

## Responsible disclosure

1. Confirm the issue on your own hardware and document it reproducibly.
2. Report privately to the vendor (Sony) through its security contact or bounty
   program, if one covers the affected component.
3. Agree a disclosure timeline before publishing details.
4. Publish after a fix or the agreed date, and never include material that
   enables piracy or attacks on third parties.

## Prohibited content

Do not commit or share:

- console-unique keys, per-unit secrets, or decryption keys;
- signed firmware blobs or copyrighted firmware images;
- working exploit code intended to defeat licensing or DRM;
- personal data from other users or consoles.

## Data handling

- Keep firmware images and extracted filesystems outside Git (see `.gitignore`).
- Hash artifacts and commit only the hashes and metadata.
- Use a dedicated offline research console and a separate PSN identity, if any.

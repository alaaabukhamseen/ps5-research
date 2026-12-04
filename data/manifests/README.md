# Manifests

JSON manifests written by `tools/inventory.py`: sizes, SHA-256/SHA-512, generic
format signature, entropy profile, and provenance. They hold **no artifact bytes**
and may be committed. The artifacts themselves stay outside Git.

Name files `<YYYY-MM-DD>-<label>.json`. Never edit a committed manifest. Write a
new one and record the reason in a research note.
See `docs/methodology/firmware-inventory.md`.

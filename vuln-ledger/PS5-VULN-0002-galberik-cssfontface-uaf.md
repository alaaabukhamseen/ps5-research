# PS5-VULN-0002 — WebKit `CSSFontFace` lifetime use-after-free (Galberik)

| Field | Value |
|---|---|
| ID | PS5-VULN-0002 |
| Class | webkit |
| Component | WebKit / User's Guide WebView |
| Disclosed by | Andrew-dll and contributors |
| Disclosure date | not stated in the repository |
| Primary source | https://github.com/Andrew-dll/galberik-userland |
| Affected versions (as stated) | "firmware **13.60 through 14.10**" |
| Fixed in (as stated) | "**14.20+** — patched upstream, not supported" |
| Firmware 14.23 status | **not_affected** — the discloser states 14.20+ is patched and unsupported |
| Classification | `patched_per_documented_evidence` — a literature claim, not an independent 14.23 test |
| Evidence grade | B |
| Reproduction status | not_attempted |
| Linked experiment | none |

## Summary

A lifetime use-after-free in `FontFaceSet::load`. While the native frame holds
`matchingFaces`, a synchronous `FontFace.loaded` resolution runs author script that
removes the `@font-face` rule. On pre-fix builds the face is released and reclaimed
by a 192-byte `ArrayBuffer`; on fixed builds a `Ref` keeps it alive.

The chain turns the reclaimed object into an arbitrary userland read, builds a
CFI-valid native callback, and runs a returning ROP chain that calls `getpid` and
`sceKernelSendNotificationRequest`. It is **userland only** (uid 1): no kernel
exploit, no privilege escalation, no ELF loader.

## Primary evidence

- URL: https://github.com/Andrew-dll/galberik-userland
- Retrieved (UTC): 2026-12-04
- Content hash: not archived
- Upstream reference cited by the repo: WebKit change `db05eacaeb0c` (cherry-pick
  `37857d26`), replacing `Vector<std::reference_wrapper<CSSFontFace>>` with
  `Vector<Ref<CSSFontFace>>`.

The cited WebKit bug (`bugs.webkit.org/show_bug.cgi?id=312202`) returned
"Bug Access Denied" without an account on 2026-12-04, so the bug record could not
be independently checked.

## Affected-version reasoning

The repository's firmware table lists 13.60, 14.00, and 14.10 as supported, and
states "14.20+ — patched upstream, not supported." 14.23 is therefore outside the
vulnerable set **according to the discloser**.

This is a strong statement but still a literature claim: the repo has not been
independently reproduced by this project, and 14.23's WebKit build was not
inspected.

## Reproduction

- Experiment ID: none
- Result: not attempted
- Deviations from the disclosure: n/a

## Open questions

- Does 14.23 ship the same `Neko.1400`-lineage WebKit with the `Ref` fix?
- Is the User's Guide WebView still reachable on 14.23 with the same trust model?
- Are there other `CSSFontFace` lifetime bugs in the 14.23 build?

# System software update architecture

**Phase:** 5 (architecture). **Written:** 2026-12-04.
**Rule:** section 1 is what Sony's support pages say. Sections 2 and 3 are this
project's model and hypotheses. Nothing here describes how to bypass, modify, or
downgrade an update. Grades follow `docs/methodology/evidence-grading.md`.

## 1. Vendor-documented facts (A)

Retrieved 2026-12-04 from `sony-ps5-updates`
(<https://www.playstation.com/en-us/support/hardware/ps5/system-software/>) and
`sony-ps5-support-hub` (<https://www.playstation.com/en-us/support/hardware/ps5/>).
Both returned HTTP 200. This is user-facing support text, not a security design document.

| Fact | Source |
|---|---|
| Updates can arrive automatically, or manually via Settings → System → System Software | `sony-ps5-updates` |
| An offline update uses a USB drive with the folder `PS5/UPDATE/` and the file name `PS5UPDATE.PUP` | `sony-ps5-updates` |
| The USB drive must be FAT32 or exFAT | `sony-ps5-updates` |
| There are two distinct downloads: an **update file** (~1.1 GB) and a **reinstallation file** (~1.2 GB). Both use the name `PS5UPDATE.PUP` | `sony-ps5-updates` |
| The update file is installed through Safe Mode → "Update from USB Storage Device" | `sony-ps5-updates` |
| The reinstallation file is used by Safe Mode → "Reset PS5 (Reinstall System Software)". Sony says this deletes all data | `sony-ps5-updates`, `sony-ps5-support-hub` |
| Sony warns that a console that is altered or modified might not install official update data. It also says to use only Sony's official file | `sony-ps5-updates` |
| Safe Mode has eight options: Restart; Change Video Output; Repair Console Storage; Update System Software; Restore Default Settings; Clear Cache and Rebuild Database; Reset PS5; Reset PS5 (Reinstall System Software) | `sony-ps5-support-hub` |
| To enter Safe Mode, power off, then hold the power button until the second beep. Connect the controller by USB | `sony-ps5-support-hub` |

**Not stated by Sony on the pages retrieved:**
- the current version number;
- release dates;
- whether downgrades are blocked;
- how integrity or signatures are checked.

The download URL contains a path segment `2026_1125`. That is a URL component, not a
stated version or date, and must not be cited as either.

## 2. Architectural reading (C — model, not PS5 fact)

```
Sony CDN ──(network)──┐
                      ├──> PUP container ──> verifier (where? H-U1) ──> install to system partitions
USB PS5/UPDATE ───────┘                                    │
                                                           └──> Safe Mode path (pre-OS? H-U2)
```

- The PUP is the single delivery unit for both online and offline updates. This is
  supported by the shared file name and Safe Mode menu (A). The internal container
  format is **not** vendor-documented.
- Safe Mode can install system software without the normal OS running. The update
  verifier therefore has to be trustworthy outside the full OS. That is an
  inference from the Safe Mode menu, not a vendor statement.
- Sony's "altered or modified" warning implies some form of integrity or state check
  before installation. The mechanism is not stated.

## 3. Hypotheses (H) — each needs a falsifier before promotion

| ID | Hypothesis | Non-destructive evidence that would test it |
|---|---|---|
| H-U1 | PUP signature verification happens below the guest OS (secure processor or loader), not only in Orbis userland | Primary disclosure; static triage of an officially obtained PUP's container headers (no decryption, no key use) |
| H-U2 | Safe Mode runs a reduced, separately verified environment | Primary disclosure or vendor documentation |
| H-U3 | Anti-rollback (downgrade prevention) is enforced, possibly with fuses or a monotonic counter | Primary disclosure; observed behavior is **not** to be tested by attempting a downgrade |
| H-U4 | The update file and reinstallation file differ in scope (delta vs. full image), not in trust model | Size difference (A) supports scope; trust model unknown |
| H-U5 | PUP contents are encrypted as well as signed | Entropy and header triage of an official PUP (`docs/methodology/firmware-analysis.md`) |

## 4. Relevance to 14.23

- The update path is how 14.23 reached the target unit, assuming the owner report is
  correct. The official PUP hash is the strongest available identity anchor. Capture
  is planned in EXP-0001 and is conditional on separate download authorization.
- Nothing in section 1 says anything about 14.23's security status.

## 5. Out of scope

Modifying a PUP, replaying an old PUP, installing unofficial firmware, or using
leaked key material. See `SCOPE.md` and `ETHICS.md`.

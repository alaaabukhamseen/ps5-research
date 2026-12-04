# Scope

## Target

- One personally owned retail PlayStation 5, reported firmware **14.23**.
- Research unit should be **offline** and separate from any primary PSN account.
- Hardware revision, full build string, and SoC markings are to be recorded, not assumed.

## In scope

- Studying publicly documented PS5 hardware and software architecture.
- Building a source-verified knowledge base and vulnerability ledger.
- Static analysis of firmware images obtained through official channels.
- Differential analysis between firmware versions.
- Parser and component fuzzing in isolated, local environments.
- Documenting hypotheses, negative results, and reproducible experiments.
- Studying legitimate development interfaces (DevKit/TestKit, official SDK under NDA).

## Out of scope

- Circumventing DRM, license checks, or disc/package authentication.
- Distributing keys, signed blobs, or piracy-enabling tools.
- Attacking consoles, accounts, or networks you do not own or have written permission to test.
- Developing or releasing a weaponized exploit chain.
- Modifying PSN services or other people's devices.
- Any activity that violates applicable law or the platform terms of service.

## Legal notes

- Anti-circumvention rules (e.g. DMCA §1201 in the US, EUCD in the EU) may apply.
  Interoperability exceptions are narrow and jurisdiction-specific.
- The console EULA and PSN terms govern account and warranty consequences.
- This file is **not legal advice**. Obtain local counsel before publishing or
  distributing anything that could be read as a circumvention tool.

## Success criteria

A reproducible environment where any claim can be traced to a primary source or a
reproducible experiment, and where "unknown" is a valid, recorded state.

# Experiments

Each experiment is a directory `EXP-XXXX-<slug>/` containing:

```
README.md     hypothesis, method, result, interpretation
repro.sh      non-destructive reproduction script
artifacts/    raw output, hashes, logs (large files git-ignored)
```

Copy `EXP-0000-template/` to start. Pre-register the hypothesis before running
anything (see `docs/methodology/experiment-protocol.md`).

## Naming

`EXP-0001-baseline-14-23`, `EXP-0002-pup-triage`, etc. Numbers are never reused.

## Rules

- Record `n/N` for repeated runs.
- A crash is not a vulnerability. Triage it separately.
- Negative results stay in the repository.

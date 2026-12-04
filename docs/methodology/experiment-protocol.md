# Experiment protocol

## 1. Pre-register

Before running anything, write:

- **Question**
- **H1** (the hypothesis)
- **H0** (the null)
- **Prediction**: the observable result that would support H1
- **Falsifier**: the observable result that would refute H1
- **Controls**: what stays fixed

## 2. Run

- Record tool name and version, command line, firmware build, hardware revision.
- Capture raw output to `artifacts/`.
- Run more than once; report `n/N` successes, not a single success.

## 3. Analyze

- Separate observation from interpretation.
- State confidence and why.
- Note alternative explanations.

## 4. Record

- Fill `experiments/EXP-XXXX/README.md`.
- Link artifacts by hash.
- Update the database `experiment` row.

## 5. Review

- A second person (or a later you) must be able to reproduce from `repro.sh`.
- If not reproducible, mark `inconclusive`, not `confirmed`.

## Anti-bias checklist

- Did I look for disconfirming evidence?
- Did I confuse a crash with a controllable primitive?
- Did I assume the firmware version from a filename instead of measuring it?
- Am I citing a primary source or repeating a summary?

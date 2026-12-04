# Memory protection — mechanisms to verify

| Mechanism | Expected role | How to verify | Evidence |
|---|---|---|---|
| ASLR / KASLR | Randomize user/kernel layout | Compare addresses across boots; check for entropy | H |
| NX / W^X | Prevent writable+executable pages | Inspect page permissions; attempt controlled test in a lab VM | H |
| SMEP / SMAP | Block kernel executing/reading user pages | CPU feature flags; behavior under controlled tests | H |
| AMD SVM + NPT | Hypervisor second-level address translation | CPUID, hypervisor presence, page-table behavior | B (mechanism) |
| VMCB flags | Separate hypervisor and guest state | Differential hypervisor analysis | B (mechanism) |
| GMET | Trap guest execution in sensitive pages | Differential hypervisor analysis | B (mechanism) |
| XOM / execute-only text | Prevent reading kernel code | Attempt to read `libkernel` text | B (recent firmware) |
| Stack canaries | Detect stack overflows | Binary inspection for canary patterns | H |
| CFI (if present) | Restrict indirect calls | Binary inspection; compiler artifacts; Galberik describes a "CFI-valid" callback | B (presence) |
| Code signing | Only signed code executes | Test unsigned payload rejection in a lab context | C |
| Sandbox syscall filter | Restrict app syscalls | Enumerate allowed syscalls from userland | H |

**Mechanism ≠ configuration.** Byepervisor documents that these mechanisms exist and
that some were misconfigured on ≤2.50. The table records the mechanism, not the
14.23 configuration.

## Rules

- "Expected role" is a hypothesis based on general platform design, not a PS5 fact.
- A mechanism being present does not mean it is correctly configured.
- A mechanism being absent is itself a finding worth recording.

Record results as experiments, not as prose claims.

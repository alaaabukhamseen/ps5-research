# Attack surface index

The evidence-tagged inventory lives in
`docs/architecture/security-architecture.md` (§8). This directory is for
per-surface notes as experiments produce data.

| Surface | Note | Status |
|---|---|---|
| WebKit / User's Guide WebView | `webkit.md` (to create) | No public 14.23 chain; Galberik covers 13.60–14.10 |
| BD-J / Disc Player | `bd-j.md` (to create) | No public 14.23 chain; BD-JB-Relapse ≤13.42 |
| Kernel syscalls | `kernel.md` (to create) | No public 14.23 chain; Relapse ≤13.6 |
| Hypervisor / S3 resume | `hypervisor.md` (to create) | No public 14.23 chain; Reborn ≤13.60 |
| USB / PUP parser | `update.md` (to create) | Unknown |
| Network stack | `network.md` (to create) | Unknown; PPPwn is PS4-only |
| Media parsers | `media.md` (to create) | Unknown; FFmpeg is shipped |

## Rules

- A surface note records **reachability, inputs, observed behavior, and test
  method**, not a vulnerability claim.
- A crash or parser rejection is a bug until triaged.
- Do not test a surface you cannot isolate from a primary account or third parties.
- Attach the firmware build string to every result.

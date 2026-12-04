# Toolchain

The repository tooling uses **Python 3 standard library only**, so it works on a
fresh Ubuntu install before optional packages are added.

## Core (already expected)

| Tool | Purpose |
|---|---|
| `git` | Version control and provenance |
| `python3` | Repository tooling, database, source verifier |
| `gcc` / `g++` / `make` | Building harnesses and small tools |
| `gdb` | Dynamic debugging |
| `objdump` / `readelf` / `strings` | ELF inspection |
| `file` | Format identification |
| `xxd` / `hexdump` | Byte-level inspection |
| `qemu-system-x86_64` | Emulation of isolated components |
| `openssl` / `sha256sum` | Hashing and crypto inspection |
| `jq` | JSON processing |
| `curl` / `wget` | Artifact retrieval |

## Recommended additions

| Tool | Purpose | Why |
|---|---|---|
| `python3-pip` + `venv` | Python packages | Harnesses, parsing, notebooks |
| `cmake` | Build systems | Many RE tools build with CMake |
| `binwalk` | Firmware container triage | Finds filesystems, compression, signatures |
| `7zip` (`p7zip-full`) | Archive extraction | PUP and container contents |
| `cabextract` | CAB extraction | Some update containers |
| `radare2` / `rizin` | Disassembly | Fast triage, scripting |
| `ghidra` | Decompilation | Deep static analysis |
| `afl++` | Fuzzing | Parser and protocol fuzzing |
| `git-lfs` | Large artifacts | Hash-addressed artifact storage |
| `sqlite3` | DB shell | Inspect `db/ps5_research.db` |
| `tree` | Directory view | Convenience |

## Install (requires sudo password)

```bash
sudo apt update
sudo apt install -y python3-pip python3-venv cmake binwalk p7zip-full \
  cabextract radare2 sqlite3 tree git-lfs
```

Ghidra and AFL++ are usually installed from upstream releases rather than apt.
See the project pages in `sources/sources.json`.

## Disk

Firmware work is storage-heavy: a PUP plus extracted filesystems plus a Ghidra
project can exceed 10–20 GB per version. Keep images and projects on an external
drive and symlink `data/pup/` and `data/extracted/` to it.

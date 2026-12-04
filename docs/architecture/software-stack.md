# PS5 software stack — documented baseline

| Layer | What is known publicly | Confidence |
|---|---|---|
| Boot ROM | Immutable first-stage code; anchors trust | C (generic console model; PS5 specifics not vendor-published) |
| Signed loaders | Verify next stages before execution | C (generic model) |
| Hypervisor | Mediates privileged operations beneath the OS | B (Byepervisor documents CR/MSR, NPT, VMCB, GMET) |
| Orbis OS | Sony's OS; FreeBSD-derived lineage | C (lineage not vendor-confirmed) |
| Userland | Sandboxed apps, WebKit browser, BD-J runtime, media stack | B (WebKit/JSC/FFmpeg confirmed by Sony OSS notice) |
| PSN client | Network services and account integration | C (no vendor architecture document retrieved) |

**Vendor-confirmed components (A):** Sony's PS5 open-source notice
(https://doc.dl.playstation.net/doc/ps5-oss/index.html, retrieved 2026-12-04) lists
WebKit, WebKit-JavaScriptCore, FFmpeg, "Eigencairo" (Eigen/cairo in the text
capture), and the Public Suffix List.
It does **not** list FreeBSD in the retrieved text, so the FreeBSD lineage remains
a C-grade analysis claim.

## Orbis OS

Sony's platform OS is referred to as **Orbis OS**. The PS4 used a FreeBSD 9.0
lineage; the PS5 is widely analyzed as a later FreeBSD-derived system with heavy
modification. The exact base version is **not officially published**. Treat
"FreeBSD 11-based" or similar claims as hypotheses until confirmed from binaries
or a primary disclosure.

## Hypervisor

Public console research describes a hypervisor that sits below the OS and
controls memory and privileged operations. The PS5 implementation is not
vendor-documented. Open questions:

- Which CPU virtualization features are used (AMD-V/SVM, NPT)?
- What is emulated vs. passed through?
- Where is the hypervisor/kernel boundary enforced?
- How are hypervisor patches delivered?

## Userland surfaces

- WebKit browser engine
- Blu-ray Disc Java (BD-J)
- Media/demux parsers
- Network stack and PSN protocols
- USB / Bluetooth / HDMI / M.2 drivers
- Save-data and package formats

Each surface gets its own attack-surface note under `docs/attack-surface/`
(create as research progresses).

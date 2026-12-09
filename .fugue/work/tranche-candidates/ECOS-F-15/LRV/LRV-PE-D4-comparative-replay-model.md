# LRV-PE-D4 Comparative Replay Model

**Status: CANDIDATE — awaiting Authority disposition.**

Parent Commission: AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-EXECUTION-01 (§3 scope: Comparative Evidence Reporting; §7 replay requirements).
Executor: Zed.

---

## 1. Model

Replay evidence in multiplexed mode has two independent layers, both always recorded:

1. **Per-perspective journal replay (J-14).** Each perspective journal carries its own full replay transcript — Original Digest · Replay Digest · Replay Result for every replayable stage of that perspective's run. Transcripts are never merged, shared or deduplicated across perspectives.
2. **Journal-level replay pair.** The multiplexing run itself is re-executed at a second execution timestamp against a distinct base path, producing a second set of per-perspective journals plus a second comparative report. Digest stability across the pair is the timestamp-blindness evidence (AC-H1-6 posture, A1-O2 `*-replay` companion pattern).

The runtime never relies on implicit equality or narrative confirmation: every comparison below is over recorded digests.

## 2. Demonstrated Instance — EX-K1 §13 replay leg (`2026-12-07T23:59:59Z`)

Second invocation, same descriptor of record, base path `journal-exk1-replay.yaml` (fresh path; the recorded S4 replay companion was not touched):

| Declared perspective | Replay journal | Journal Digest | vs execution leg |
| --- | --- | --- | --- |
| `observational` | `journal-exk1-replay-observational.yaml` | `52124fdf3202a1be69f9bc8ff4b143eabb1d7e0f3c62fed71989140eef238b74` | **identical** |
| `historical-interpretation` | `journal-exk1-replay-historical-interpretation.yaml` | `fd62b8cf5397ae4485c2c066b25372683e549f7795880eaf6b475506d1c0c617` | **identical** |
| `modern-scientific-interpretation` | `journal-exk1-replay-modern-scientific-interpretation.yaml` | `e394a7cae88e7241b580c729a2e996306ee614361633dac1e6cf0afe2b90b396` | **identical** |

All six journals carry descriptor digest `bc73f33e2cf75e44220d9f28bf34156593407276e236e027a86fa3e3c7399af7`. All 66 replay entries across the six journals: `Reproduced`; 0 `Diverged`.

## 3. Comparative report stability across the replay pair

| Report | SHA-256 |
| --- | --- |
| `journal-exk1-perspectives.yaml` (execution leg) | `042f05224b2dc2a0b30ea11ebe3238ca76f72b5bcfad82a1a6701392a134e945` |
| `journal-exk1-replay-perspectives.yaml` (replay leg) | `0a37f1fad0df486236963b36cc0a797c0976e5fd632aac1e914237a93454a1c3` |

Byte diff between the two reports: exactly three lines — the recorded `Journal:` path of each perspective execution (the replay leg's journals live at `-replay-` paths). **Every digest line is identical.** The report is timestamp-blind and digest-stable; the only per-leg variation is the disclosed file paths of the underlying journals. This is disclosed rather than normalised away: the report records where evidence lives, and where evidence lives legitimately differs between the original and replay legs.

## 4. Replay posture summary

- Replay Identity: per-perspective journals plus per-leg reports, all digest-carried.
- Replay Outcome: 66/66 stage replays `Reproduced`.
- Replay Audit: every journal verified via `journal.Verify` at write time; every report derived from verified journals only.
- Replay Explanation: lineage complete from descriptor digest through every stage digest; an independent reviewer can reconstruct what each perspective produced without re-running Lattice.

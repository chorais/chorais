# LRV-PE-D3 Per-Perspective Journal Model

**Status: CANDIDATE — awaiting Authority disposition.**

Parent Commission: AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-EXECUTION-01 (§3 scope: Per-Perspective Journal Production; §7 journal requirements).
Executor: Zed.

---

## 1. Model

Every perspective execution produces a **complete, independent J-1..J-15 evidence journal** — not a fragment, not a delta. Each journal:

- carries its own Journal Digest (deterministic, timestamp-blind, AC-H1-6 posture);
- carries its own Perspective Digest, Result Digest, Proposal Digest, Candidate Digest, Governance Digest (§4 digest floor of LRV-H1);
- carries its own full J-14 Replay Transcript;
- carries the **shared** Descriptor Digest of record plus Descriptor Provenance (Schema Version, Identity, Metadata) — the shared-descriptor requirement of commission §7;
- carries the perspective identity at J-5 (`Perspective: fa-perspective-lrv-ex-k1-<declared-perspective>`) and in the J-4 input artefacts — visible to an independent reviewer without runtime access.

Path derivation is generic over descriptor data: `<base-stem>-<lower(declared-perspective)>.yaml`. No example-specific naming.

## 2. Journal identity chain

The declared perspective name enters the lineage at exactly one point — the perspective-record identity — and propagates through the realised digest chain (perspective execution digest → working set → weighted evaluation → lens → interpretive synthesis → goal digest → strategy → provider → proposals → candidates → governance). The executor injected no perspective-specific content anywhere else; the identity difference alone carries the divergence. This keeps commission §4 honoured: the runtime body is untouched.

## 3. Demonstrated Instance — EX-K1 §13 Re-Execution (execution leg, `2026-12-07T00:00:00Z`)

Descriptor of record `lattice/tests/descriptors/EX-K1.yaml` — descriptor digest `bc73f33e2cf75e44220d9f28bf34156593407276e236e027a86fa3e3c7399af7` in **all three** journals (shared, verified).

| Declared perspective | Journal (under `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/`) | Journal Digest | Perspective Record | Replay |
| --- | --- | --- | --- | --- |
| `observational` | `journal-exk1-observational.yaml` | `52124fdf3202a1be69f9bc8ff4b143eabb1d7e0f3c62fed71989140eef238b74` | `fa-perspective-lrv-ex-k1-observational` | 11/11 Reproduced |
| `historical-interpretation` | `journal-exk1-historical-interpretation.yaml` | `fd62b8cf5397ae4485c2c066b25372683e549f7795880eaf6b475506d1c0c617` | `fa-perspective-lrv-ex-k1-historical-interpretation` | 11/11 Reproduced |
| `modern-scientific-interpretation` | `journal-exk1-modern-scientific-interpretation.yaml` | `e394a7cae88e7241b580c729a2e996306ee614361633dac1e6cf0afe2b90b396` | `fa-perspective-lrv-ex-k1-modern-scientific-interpretation` | 11/11 Reproduced |

Common runtime outcome per journal: 11 replay entries · 4 proposals · 4 candidates · 0 raised citations · posture Descriptor-Driven. The base path `journal-exk1.yaml` (recorded S4 evidence) was **not written** — write-once preserved.

## 4. Independence Verification

Each written journal was read back and passed through `journal.Verify` inside the multiplexing run itself (a journal that does not verify cannot enter the comparative report), and independently verified in the RAT-PE-G1..G4 test battery. Journal digests are pairwise distinct; descriptor digests are pairwise identical.

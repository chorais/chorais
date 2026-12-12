# UT-D4 — Replay Integration Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01 (+ Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-UNDERSTANDING-TENSION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does Understanding Tension satisfy Equivalent Inputs → Equivalent Outputs with **Variance = NONE**, integrated with the accepted Understanding Replay, Rehydration and Replay Metadata machinery?

## 2. Replay posture of record

Understanding Tension is **derived, never persisted** (ADR-0160 §7 — the tension primitive does not persist; persistence is Lattice's, preservation Iceberg's). Replay therefore means: the same admitted estate bytes plus the same versioned derivation constants must regenerate the identical assessments — byte-for-byte — on every invocation, on any node, in any order of admission that yields the same estate.

Four replay guarantees are realised:

1. **Revision pinning** — every assessment carries `Policy.Revision = tension-derivation-r1` (`UnderstandingDerivationRevision`). `tension.Replay` refuses to recompute an assessment whose recorded revision differs from the policy revision: the derivation semantics of record are versioned, and older assessments are disclosed as stale rather than silently recomputed (`TestUnderstandingDerivationRevisionPinned`).
2. **Derivation purity** — `DeriveUnderstandingTensionSignals` is a pure function over the estate: no wall clock, no randomness, no map-iteration-order leakage (contributor sets are sorted via `sortContributorSet`; opposition pairs are keyed `first+"\x00"+second` and deduped by unordered pair). Assessment identity, score, band and contributor ordering are fully determined by estate bytes + constants.
3. **R1 deterministic recompute at the surface** — every disclosure (CLI and SDK-adjacent) replays the assessment through `tension.Replay` before printing, and a divergence is disclosed, never repaired (`replay: identity/score/band matched — variance NONE (R1; TIT-3)` on every assessment line of record).
4. **Cross-estate determinism** — the derivation result is identical when the estate is copied byte-for-byte to a fresh location and re-derived (`TestUTT12IcebergCompatibility` uses `copyEstate` to prove estate-location independence).

## 3. Integration with accepted machinery

| Accepted machinery | Integration |
|---|---|
| Understanding Replay (formation replay pins) | The `reasoning-goal` pin — the formation-scope identity of record — is consumed as declared carriage; a missing/empty pin is a typed refusal, never an assumed scope |
| Replay Metadata (`CanonicalProductionDigest`) | Verified against `understanding.ComputeDigest` before any understanding may contribute; corruption is a typed refusal (UTT-N1) |
| `tension.Replay` / `tension.ReplayReport` / `tension.Witness` | Consumed unchanged — the understanding axis rides the same replay engine the relationship axis already accepted (TI-D3); no new replay code |
| Iceberg (RH-1..RH-5, RP-1..RP-4) | Understanding Tension assessments are RP-compatible derived artefacts: replayable from rehydrated estate state (RH-2/RH-3) with the same variance NONE obligation — evidenced cross-estate in `TestUTT12IcebergCompatibility` |

## 4. Acceptance evidence (UTT-4, UTT-10, UT-G3)

Required gate evidence — replay traces, replay fingerprints, identity preservation, with the pass condition *equivalent replay inputs → equivalent tension outputs, Variance NONE*:

| Test | What it proves | Outcome |
|---|---|---|
| `TestUTT4ReplayConsistencyVarianceNone` | 3× `tension.Replay` over the same assessment: `ReplayReport.Match()` true every time; variance NONE | PASS |
| `TestUTT7AdvisoryIntegrity` (purity arm) | two full `AssessUnderstandingTension` invocations over the same estate produce identical assessment sets | PASS |
| `TestUTT12IcebergCompatibility` | estate copied to a fresh root re-derives the identical assessments (cross-estate determinism + RP/RH compatibility) | PASS |
| `TestSynthesisTensionDisclosure` (`cmd/lattice/synthesis_test.go`) | two identical CLI invocations produce byte-identical disclosure output (purity at the surface); every disclosure line carries the R1 replay line with variance NONE | PASS |
| `TestUTTN1CorruptReplayMetadata` | corrupted digest carriage → typed refusal, no tension generated | PASS (negative battery) |

## 5. Finding / Evidence / Determination / Implication

- **Finding**: Understanding Tension is fully replay-integrated — revision-pinned, pure over estate bytes, R1-replayed at every disclosure, and estate-location independent.
- **Evidence**: the test set in §4, all PASS; `tension.Replay`, `ReplayReport.Match`, `tension.Witness` consumed unchanged from the accepted tension plane.
- **Determination**: equivalent inputs → equivalent outputs holds with Variance NONE across repeated, cross-estate and surface-level replay.
- **Implication**: Understanding Tension inherits the accepted replay doctrine wholesale; Understanding Replay remains PERPETUAL under IPD-PD doctrine, and tension replay obligations ride the same ladder.

## 6. Determination

Replay integration is complete and evidenced: Variance = NONE for Understanding Tension across repeated replay, cross-estate re-derivation and CLI-surface disclosure, with revision pinning and digest verification enforcing fail-closed replay discipline. No Iceberg replay regressions were introduced (AC-UT-14 — `internal/iceberg` suite green, untouched).

# TI-D3 — Replay Suite

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01
Deliverable: TI-D3 (Replay Suite)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable records the replay realisation of the accepted model of
record (TDI-D5): **R1 Deterministic Recompute** and **R2 Witnessed
Disclosure**, with acceptable variance = none for score, band and identity
under equivalent inputs.

## 2. R1 — Deterministic Recompute

`tension.Replay(policy, pinned TensionAssessment) ReplayReport` re-assesses
the pinned contributor set under the declared policy and compares
field-by-field: `Revision`, `Identity`, `Score`, `Band`. Replay **reuses
`Assess`** — replay is the same derivation, never a second implementation
of it. Any divergence is a disclosed divergence line, never a silent
tolerance. The report carries `IdentityMatch`, `ScoreMatch`, `BandMatch`
and the divergence corpus; `Match()` is true exactly when zero divergences
stand.

Disclosed divergence classes: revision divergence (derivation-revision
participation, TDI-D1), identity divergence (deterministic content-scoped
identity), score divergence and band divergence.

## 3. R2 — Witnessed Disclosure

`tension.Witness(a TensionAssessment) string` renders the assessment's
complete derivation witness — the deduplicated, deterministically ordered
contributor set with types, identifiers, content digests, sides, weights
and drivers — so any assessment can be reconstructed and audited without
external investigation. Witness rendering is deterministic and pinned by
test.

## 4. Replay Evidence of Record

| Test | Posture proven |
|---|---|
| `TestTIT3ReplayConsistency` | R1 replay over equivalent inputs reproduces score, band and identity with zero divergence. |
| `TestReplayDisclosesRevisionDrift` | A pinned assessment carrying a drifted revision is disclosed as a revision divergence — never silently accepted. |
| `TestWitnessDisclosureDeterminism` | Witness rendering is deterministic across invocations. |
| `TestTIT13MassContradictionEvent` | 50 scopes at CE-8 scale: every assessment replays with zero divergence under mass-event load. |
| `TestTIR11AdvisoryIntegrity` | Every assessment derived from the CE-7 CRITICAL posture replays under the policy of record with zero divergence — derivable and replayable simultaneously, with no estate or governance write. |
| `TestReplayComplete` (Synthesis) | The tension-carried formation replays with zero divergence: tension participates in no replay stage (TI-5A TIT-19). |

## 5. Doctrine Preservation

- Replay consumes contributor sets, never persisted tension state: there is
  no tension state to replay (Derived Only, CAV-3).
- Replay equivalence is exact — no acceptable variance exists for any
  assessment field of record (TDI-D5).
- Replay is evidence-grade: any future materialised assessment artefact
  must carry a matching R1 recomputation to stand as evidence (TDI-PD-3).

## 6. Evidence

All replay tests passing across `internal/tension`,
`internal/synaptic/tension_test.go` and
`internal/synthesis/synthesis_test.go` (TI-D7).

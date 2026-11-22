# ECOS-F:5:5 D-6 — M-3 Verification Report

Work unit ECOS-F:5:5. Deliverable D-6 per the commission: verification
of the tranche milestone M-3 Semantics Executable against the approved
charter (charter definition: "recorded semantics execute"), with
criteria M3-1 through M3-5 dispositioned individually. No achievement
presumed. Status: Submitted for Authority Disposition Review
(no self-acceptance).

## 1. M3-1 — Layer-2 engine operational over the 259 invariants at Register Revision 11

Evidence:

- `internal/semantic/classify.go` documents the 259-invariant
  population at Revision 11.
- `internal/semantic/engine_test.go:73-74` asserts
  `Invariants == 259`; `:108-109` asserts 259 matrix rows — both
  executed fresh and PASS.
- The engine package is `ok` in the fresh battery (VB-3).
- CP-1 re-execution (VB-7) confirms Register Revision 11 unchanged.

Determination: M3-1 — ACHIEVED (evidence-backed).

## 2. M3-2 — Family behaviours execute (fact status, relationships, collections, lifecycle, trust, visibility)

Evidence:

- `internal/behaviour` package `ok` in the fresh battery: 116 top-level
  tests PASS (130 executions including subtests).
- Executable runtime code exists for each family: `ladder.go` (B-2),
  `relationship.go` (B-3), `collection.go` (B-4), `machine.go` (B-5),
  `trust.go` (B-6), `visibility.go` (B-7) — inventory and claim→reality
  in D-5 §2.
- EB/FBR posture: behaviours are executable runtime code exercised by
  tests, not specifications (repository-truth inspection, D-5).

Determination: M3-2 — ACHIEVED (evidence-backed).

## 3. M3-3 — Routed obligations implemented in the engine (OBS-4:3-C, OBS-4:4-C, TemporalInstant bare-shape)

Evidence:

- OBS-4:3-C and OBS-4:4-C implemented as the single reconciled
  obligation (`outcome.go:6-7` documents the merged surface) —
  consistent with the ECOS-F:5:0 reconciliation and the ECOS-F:5:1
  implementation.
- TemporalInstant bare-shape enforcement implemented at
  `engine.go:161` (`evaluateTemporalInstants`, ISO-8601 instant
  semantics).
- Negative tests (`TestTemporalInstantNegative`,
  `TestTemporalInstantRequiresExplicitOffset`) PASS fresh.

Determination: M3-3 — ACHIEVED (evidence-backed).

## 4. M3-4 — Behaviour suites PASS including negative and fail-closed paths

Evidence:

- Behaviour battery: 116/116 PASS fresh (VB-4), including negative and
  fail-closed tests (`TestTrustInheritFailClosed`,
  `TestUnitDuplicatePersistFailClosed`, invalid-transition rejection
  tests, dark-path and ambiguity tests).
- Full unit battery: 13 packages ok, 0 FAIL (VB-3, with PostgreSQL
  running — D-5 §5 OBS-5:5-A).
- Corpus gate: 0 orphans, empty diff (VB-5).

Determination: M3-4 — ACHIEVED (evidence-backed).

## 5. M3-5 — Model/contracts/fixtures/register unregressed (CP-1 PASS, regeneration byte-stable, layer-1 unchanged)

Evidence:

- CP-1 re-executed fresh: `CERTIFICATION: PASS` at Register Revision 11
  with LINKAGE/REGENERATION/ERROR TAXONOMY/PATH/DRIFT all PASS (VB-7).
- `registergen -verify` → `REGENERATION GATE: PASS (empty diff)` (VB-6).
- `behaviourgen -verify` → `BEHAVIOURAL CORPUS GATE: PASS (empty diff,
  0 orphans)` (VB-5).
- `internal/contract/gen` and `internal/store` untouched (D-5 §3):
  layer-1 unchanged.

Determination: M3-5 — ACHIEVED (evidence-backed).

## 6. Milestone Determination

| Criterion | Disposition |
|---|---|
| M3-1 | ACHIEVED |
| M3-2 | ACHIEVED |
| M3-3 | ACHIEVED |
| M3-4 | ACHIEVED |
| M3-5 | ACHIEVED |

Recommended milestone posture: **M-3 Semantics Executable — ACHIEVED**.
The determination is submitted for Authority confirmation at ECOS-F:5:5
Disposition Review; the execution team asserts no milestone authority.

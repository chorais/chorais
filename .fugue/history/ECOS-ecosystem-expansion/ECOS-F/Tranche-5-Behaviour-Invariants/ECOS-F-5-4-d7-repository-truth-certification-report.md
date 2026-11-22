# ECOS-F:5:4 D-7 — Repository Truth Certification Report

Work unit ECOS-F:5:4; scope Repository Truth Requirement (commission:
"The corpus must validate executable artefacts … shall certify
executable runtime behaviour"). Deliverable D-7 per the commission.
Status: Submitted for Authority Disposition Review (no self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Truth claim under inspection | the ECOS-F:5:4 corpus expansion is mechanical, deterministic, add-only, boundary-preserving and gate-verified |
| Method | artefact inspection against the working tree of `lattice` (implementation repository); battery re-execution |
| Working-tree position | both repositories uncommitted at execution time (expected programme posture; lattice working tree carries the full 5:1..5:4 execution history) |

## 2. Artefacts Changed by ECOS-F:5:4 (complete list)

| Artefact | Change | Lines |
|---|---|---|
| `lattice/internal/behaviourgen/generate.go` | extended: declaration schema (`runtimeAction` / `runtimeParams` / `runtimeExpected` on `fixtureSpec` and `indexEntry`), provenance-header runtime line, index carriage; 17 new fixture declarations; 6 retrofits | 483 → 725 |
| `lattice/internal/behaviourgen/runtime_gate_test.go` | NEW — `TestBehaviourRuntimeFixtureGate`, `TestBehaviourRuntimeFixtureDeterminism`, `evaluateRuntime` helper | 145 (new) |
| `lattice/tests/fixtures/generated/behaviour/` | 17 new fixtures, 6 retrofitted fixture headers, regenerated `index_gen.yaml` | 29 fixtures + index |

## 3. Artefacts NOT Changed (boundary certification)

| Surface | Verification | Result |
|---|---|---|
| Register Revision 11 (`contracts/`) | `registergen -verify`: REGENERATION GATE empty diff; register linkage PASS; index 401 entries no orphans | unchanged |
| Layer-1 generated fixtures & index | regeneration empty diff over the full layer-1 fixture estate | unchanged |
| `internal/contract/gen` (DI-4 / OBS-V-01-F trigger surface) | file inspection: no modification in this work unit | untouched — DI-4 trigger NOT MET; no direct-test obligation created |
| `internal/store` (DI-4 trigger surface) | file inspection: no modification in this work unit | untouched — DI-4 trigger NOT MET |
| Layer-1 admission policy | corpus declares layer-1 posture per fixture; `TestLayer1PostureMatchesDeclaration` verifies the engine's refusals are unchanged | unchanged |
| Governance authority | corpus emits proposals only; no fixture or gate grants any governance outcome | preserved |
| Standing pauses | no pause surface touched | all thirteen unlifted |

## 4. Repository-Truth Inspection of the Corpus Itself

The truth claim of this unit is the corpus; the corpus is inspected
directly, not through its documentation:

1. **Every fixture is a mechanical mutation of a real layer-1 positive
   fixture.** `locatePositive` resolves each class's positive by declared
   type; `applyEdits` fails generation on any drifted or ambiguous edit.
   Generation succeeding over all 29 fixtures is itself the proof that
   every fixture descends from register-shaped source.
2. **Every declared expectation is mechanically verified.** The semantic
   gate verifies 29 declared headlines; the runtime gate verifies 22
   declared runtime headlines; the layer-1 gate verifies 29 declared
   postures. A fixture whose declaration drifted from reality would fail
   its gate — the corpus cannot certify narrative.
3. **Every runtime claim executes through live paths.** Runtime fixtures
   execute `behaviour.Runtime.Evaluate` — the same gate chain and
   handlers delivered by ECOS-F:5:1..5:3 — not test doubles.
4. **The corpus is add-only and orphan-free.** Bidirectional index ↔
   directory agreement and empty-diff regeneration prove no artefact was
   silently dropped or hand-edited.
5. **Byte-stability is proven, not asserted.** Generation determinism
   (30/30 artefacts) and runtime evidence determinism (22/22 fixtures)
   both verified by execution.

## 5. Documentation-vs-Implementation Discipline (C-8 posture)

No claim in D-1..D-6 rests on documentation alone: every reported
outcome is reproducible by the battery commands in D-5 §4, and every
behaviour claim traces through D-4 to code, test and fixture artefacts
present in the working tree. Documentation in this package records the
evidence; it never substitutes for it.

## 6. Result

Repository-truth inspection confirms all ECOS-F:5:4 implementation
claims. The corpus estate is a truthful, mechanical, certification-grade
artefact; no boundary surface was modified; DI-4 trigger NOT MET.

# ECOS-F:5:5 D-1 — CP-2 Certification Report

Work unit ECOS-F:5:5. Deliverable D-1 per the commission: CP-2 executed
in full across C-1 through C-8 (commission S-1..S-9; X-1..X-4 honoured —
executed once, at ECOS-F:5:5, over the complete population, no sampling,
no abbreviation). Status: Submitted for Authority Disposition Review
(no self-acceptance).

## 1. CP-2 C-1 — Behaviour Realisation Completeness

Reconciliation of the chartered behaviour population against executable
repository artefacts (non-sampled):

| Behaviour | Runtime code | Test artefact | Battery status |
|---|---|---|---|
| B-1 Layer-2 Semantic-Invariant Evaluation | `internal/semantic/engine.go` (684 LOC) + `classify.go`, `corpus.go`, `outcome.go`, `view.go` (1,381 LOC production total) | `internal/semantic/engine_test.go` (530 LOC, 22 test functions) | PASS |
| B-2 Fact-Status Ladder Evaluation | `internal/behaviour/ladder.go` (247 LOC) | `internal/behaviour/behaviour_test.go` (ladder tests) | PASS |
| B-3 Relationship Lifecycle Behaviour | `internal/behaviour/relationship.go` (181 LOC) | behaviour + integration tests | PASS |
| B-4 Collection Behaviour | `internal/behaviour/collection.go` (393 LOC) | behaviour + integration tests | PASS |
| B-5 Lifecycle State Machines | `internal/behaviour/machine.go` (244 LOC) | behaviour + integration tests | PASS |
| B-6 Trust Evaluation | `internal/behaviour/trust.go` (338 LOC) | `trust_test.go` (270 LOC, 15 test functions) | PASS |
| B-7 Visibility Evaluation | `internal/behaviour/visibility.go` (241 LOC) | `visibility_test.go` (212 LOC, 10 test functions) | PASS |
| B-12 Non-Mutation Boundary | standing battery gates (`registergen -verify`, `certify` DRIFT) | gate executions in VB-6/VB-7 | PASS |
| X-12 Estate Policy Consumption | `internal/behaviour/estate.go` (150 LOC) | `estate_test.go` (109 LOC, 5 test functions) | PASS |

No behaviour accepted by assumption: every inventory item maps to a
named source file verified present, and to a test function executed in
the fresh battery (VB-3/VB-4). No chartered behaviour is absent; no
fabricated behaviour was introduced.

Determination: C-1 — EXECUTED, COMPLETE.

## 2. CP-2 C-2 — Semantic Correctness

Behavioural outcomes verified by execution, not test presence:

- positive paths: 42 positive fixtures admitted corpus-wide per provider
  (VB-8: positive_accepted=42 in all three provider runs);
- negative paths: 359 negative fixtures rejected corpus-wide per provider
  (negative_rejected=359, failed=0);
- fail-closed paths: `TestTrustInheritFailClosed`,
  `TestUnitDuplicatePersistFailClosed`, ET-1/ET-2 classification across
  absent/invalid/duplicate/corrupt probes (certify ERROR TAXONOMY PASS);
- rejection outcomes: invalid transitions, invalid evaluations, invalid
  trust/visibility outcomes exercised in the behaviour battery
  (116/116 PASS);
- dark paths: ambiguity handling (`VIS-CLASS-AMBIGUITY`), ghost
  references, boundary conditions exercised in behaviour and store dark
  tests.

Determination: C-2 — EXECUTED, COMPLETE.

## 3. CP-2 C-3 — Behaviour Corpus Certification

- `go run ./cmd/behaviourgen -verify` → `BEHAVIOURAL CORPUS GATE: PASS
  (empty diff, 0 orphans)` (fresh execution).
- Corpus population: 29 fixtures + single index (30 files under
  `tests/fixtures/generated/behaviour/`), 22 runtime-declared.
- Index integrity and orphan absence certified by the gate; traceability
  completeness carried from the ECOS-F:5:4 estate and re-verified by the
  gate's empty diff (no fixture drift since certification preparation).

Determination: C-3 — EXECUTED, COMPLETE. (Detail: D-3.)

## 4. CP-2 C-4 — Layer Boundary Integrity

- Schema ≠ Governance: no governance authority exists within layer-2.
  Structural evidence: every proposal-path outcome in the behaviour
  package declares a governance-partition flag whose semantic is
  "proposed for governance determination" (e.g.
  `internal/behaviour/relationship.go` — retirement, stage transitions,
  acceptance evolution and challenge outcomes are all recorded as
  proposals); no code path grants a governance outcome.
- ADR-0140 preserved: layer-1 admission policy untouched
  (`internal/contract/gen` and `internal/store` unmodified — D-5 §3).
- G-7 preserved: layer-2 consumes realised records and invariant
  definitions only; evaluation outcomes are proposals.

Determination: C-4 — EXECUTED, COMPLETE. (Detail: D-4.)

## 5. CP-2 C-5 — Structural Floor Revalidation

The complete CP-1 battery re-executed fresh (VB-7):

```
REGISTER: revision 11 ...
REGISTER LINKAGE: PASS
REGENERATION: PASS — regenerated artefacts diff empty against the repository
ERROR TAXONOMY: PASS — ET-1 fail closed and ET-2 explicit degradation ...
PATH: PASS — admission, retrieval, supersession and preservation certified
DRIFT: PASS — no information outside the Register
CERTIFICATION: PASS
```

A failed CP-1 element would fail CP-2; no element failed. CP-1
certification floor preserved.

Determination: C-5 — EXECUTED, COMPLETE.

## 6. CP-2 C-6 — Provider & Restart Certification

Executed fresh across all three certified providers; no provider
excluded (commission X-2..X-4):

- provider certification (VB-8): filesystem, sqlite, postgres each
  `total=401 positive_accepted=42 negative_rejected=359 failed=0`,
  `CONFORMANCE: PASS`;
- provider equivalence (E2-R1): `EQUIVALENCE filesystem vs sqlite: PASS`,
  `CROSS-PROVIDER EQUIVALENCE postgres vs 2 baseline(s): PASS` — verdict,
  error class and rule identity agree corpus-wide;
- restart certification (SD-1, VB-9): persist phase per provider, verify
  phase in a new process per provider (`RESTART VALIDATION: PASS` ×3),
  cross-provider compare (`filesystem vs sqlite AGREE`,
  `filesystem vs postgres AGREE`, `sqlite vs postgres AGREE`,
  `RESTART EQUIVALENCE: PASS`).

Determination: C-6 — EXECUTED, COMPLETE. (Detail: D-2.)

## 7. CP-2 C-7 — Runtime-Governance Verification

- Engines Propose, Governance Decides: verified structurally and by
  execution (D-4 §2): governance-partition flags mark proposal outcomes;
  no runtime path grants trust, visibility or governance outcomes.
- Trust boundaries: `TestTrustInheritSymmetryProhibited`,
  `TestTrustInheritTransitivityProhibited`, `TestTrustBoundaryNotTransferable`
  PASS — trust evaluation assesses and proposes; it does not grant.
- Visibility boundaries: `TestVisibilityAssertionNoCache`,
  `TestVisibilityCollectionAccess*` PASS — evaluated at access, no path
  caching.
- B-12 non-mutation: `registergen -verify` and `certify` DRIFT both PASS
  in fresh execution — no information outside the Register.

Determination: C-7 — EXECUTED, COMPLETE.

## 8. CP-2 C-8 — Closing Repository Truth Inspection

Non-sampled inspection executed (VB-10): complete inventory of
implementation, tests, fixtures, evidence, generation and documentation;
claim → repository reality verified for every certification claim;
shadow-implementation search clean; documentation never counted as
implementation.

Determination: C-8 — EXECUTED, COMPLETE. (Detail: D-5.)

## 9. Aggregate CP-2 Determination

| Component | Status |
|---|---|
| C-1 Behaviour Realisation Completeness | COMPLETE |
| C-2 Semantic Correctness | COMPLETE |
| C-3 Behaviour Corpus Certification | COMPLETE |
| C-4 Layer Boundary Integrity | COMPLETE |
| C-5 Structural Floor Revalidation | COMPLETE |
| C-6 Provider & Restart Certification | COMPLETE |
| C-7 Runtime-Governance Verification | COMPLETE |
| C-8 Closing Repository Truth Inspection | COMPLETE |

CP-2 executed in full. No component abbreviated, sampled or reused from
cached results (all executions `-count=1` / fresh processes).

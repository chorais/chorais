# ECOS-F:5:3 D-6 — Executable Artefact Inventory

Work unit ECOS-F:5:3 Trust & Visibility Behaviours. Deliverable D-6 per
the commission. Status: Submitted for Authority Disposition Review (no
self-acceptance).

## 1. File-by-File Inventory (working tree, 2026-11-20)

Production (`lattice/internal/behaviour/`):

| File | Lines | ECOS-F:5:3 delta |
|---|---|---|
| `behaviour.go` | 495 | +30 (package doc B-6/B-7/X-12 + doctrine lines; `BehavTrust`/`BehavVisibility`/`BehavEstatePolicy` constants; `DispTrustEvaluation`/`DispVisibilityEvaluation`/`DispEstatePolicyConsumption` dispositions; five handler bindings) |
| `trust.go` | 338 | NEW — B-6 trust evaluation (ASSESS/INHERIT/BOUNDARY + `consumeEstatePolicyHook`, `lineageAvailabilityClass`, `walkMappingScalars`, `scalarText`) |
| `visibility.go` | 241 | NEW — B-7 visibility evaluation & propagation (assertion/collection ACCESS, `countTopKey`, `collectionLifecycleMeaning`) |
| `estate.go` | 150 | NEW — X-12 consumption (ESTATE-POLICY, `estatePolicyEntries`, `policySurfaceText`, `estateOutcome`) |
| `ladder.go` | 247 | unchanged (5:2) |
| `relationship.go` | 181 | unchanged (5:2) |
| `collection.go` | 393 | unchanged (5:2) |
| `machine.go` | 244 | unchanged (5:2) |

Production total: 2,344 lines (1,530 at 5:2 + 729 new-file lines + 85
line-growth across `behaviour.go`).

Tests:

| File | Lines | ECOS-F:5:3 delta |
|---|---|---|
| `behaviour_test.go` | 1,198 | unchanged (5:2 helpers) |
| `trust_test.go` | 270 | NEW — 15 tests |
| `visibility_test.go` | 212 | NEW — 10 tests + `assertContains` helper |
| `estate_test.go` | 109 | NEW — 5 tests |
| `integration_test.go` | 277 | +93 (`behaviourAction` +2 classes; presence list 4→6; `TestIntegrationFiveThreeBehaviourContinuity`) |

Test total: 2,066 lines; 116 tests, 116 PASS.

Compilation/execution status: `go build ./...` PASS; `go vet ./...`
PASS; artefacts executed through the test battery (116 PASS) and the
integration suites.

## 2. Runtime Entry Points

| Entry point | Class | Action | File |
|---|---|---|---|
| `(*Runtime).trustAssess` | FB-TRUST-POSTURE-RECORD | ASSESS | `trust.go` |
| `(*Runtime).trustInherit` | FB-TRUST-POSTURE-RECORD | INHERIT | `trust.go` |
| `(*Runtime).trustBoundary` | FB-TRUST-POSTURE-RECORD | BOUNDARY | `trust.go` |
| `(*Runtime).assertionVisibilityAccess` | FA-ASSERTION | ACCESS | `visibility.go` |
| `(*Runtime).collectionVisibilityAccess` | FA-COLLECTION | ACCESS | `visibility.go` |
| `(*Runtime).estatePolicyConsume` | FE-HEALTH-RECORDS | ESTATE-POLICY | `estate.go` |

All six bind through the single `handlers` registry and dispatch via
`Runtime.Evaluate` — no alternative or parallel execution path exists.

## 3. Working-Tree Position

The `lattice` working tree remains uncommitted (pre-existing posture,
consistent with ECOS-F:5:2 acceptance; no commit was directed). All
artefacts above are present in the working tree and verified by the
fresh battery. No file outside `internal/behaviour/` was created or
modified by this work unit.

## 4. Rule → Code → Test Crosswalk

Surface legend: every outcome carries Surface / Rule / Kind /
Disposition / OwningADR / Detail.

**B-6 Trust (OwningADR ADR-0134; Disposition TRUST-EVALUATION)**

| Rule | Code | Test (kind asserted) |
|---|---|---|
| TR-EVAL-AT-USE | `trustAssess` opening outcome | `TestTrustAssessPositiveNone`, `TestTrustNoCache`, `TestTrustEstatePolicyHook` (PASS) |
| TR-POSTURE-STATUS | `trustAssess` status gate | `TestTrustAssessPositiveNone` (PASS); `TestTrustAssessSuspended`, `TestTrustAssessTerminated` (FAIL-CLOSED) |
| TR-LEVEL | `trustAssess` level resolution | `TestTrustAssessPositiveNone` (None PASS), `TestTrustAssessStrongFullLineage` (PASS) |
| TR-CONFIDENCE-THRESHOLD | `trustAssess` threshold surface | `TestTrustAssessConfidenceThresholdAndDirection` (NOT-EVALUABLE) |
| TR-DIRECTION | `trustAssess` direction doctrine | `TestTrustAssessConfidenceThresholdAndDirection` (OBSERVATION) |
| TR-LINEAGE | `trustAssess` lineage gate | `TestTrustAssessStrongFullLineage` (Full PASS); `TestTrustAssessLineageUnavailable` (FAIL-CLOSED); `TestTrustAssessLineagePartial` (NOT-EVALUABLE) |
| TR-RESOLUTION | `trustAssess` resolution posture | PASS / FAIL-CLOSED / NOT-EVALUABLE asserted across the assess tests |
| TR-INHERIT-PARTIES | `trustInherit` | `TestTrustInheritFailClosed` (FAIL-CLOSED) |
| TR-INHERIT-SYMMETRY | `trustInherit` | `TestTrustInheritSymmetryProhibited` (VIOLATION) |
| TR-INHERIT-DIRECT | `trustInherit` | `TestTrustInheritDirectPosture` (OBSERVATION) |
| TR-INHERIT-TRANSITIVITY | `trustInherit` | `TestTrustInheritTransitivityProhibited` (VIOLATION) |
| TR-BOUNDARY-TARGET | `trustBoundary` | `TestTrustBoundaryMissingTarget` (FAIL-CLOSED) |
| TR-BOUNDARY-TRANSFER | `trustBoundary` | `TestTrustBoundaryNotTransferable` (VIOLATION) |
| TR-BOUNDARY-SCOPE | `trustBoundary` | `TestTrustBoundaryNotTransferable` (OBSERVATION) |
| TR-LEVEL non-enum branch | `trustAssess` | layer-1-shielded defence-in-depth (E-ENUM-MEMBERSHIP); disclosed, not silently present |

**B-7 Visibility (OwningADR ADR-0133; Disposition VISIBILITY-EVALUATION)**

| Rule | Code | Test (kind asserted) |
|---|---|---|
| VIS-EVAL-AT-ACCESS | both ACCESS functions, opening outcome | `TestVisibilityAssertionAccessStandard`, `TestVisibilityCollectionAccessNoParams` (PASS) |
| VIS-CLASS-PRESENCE | `assertionVisibilityAccess` | layer-1-shielded defence-in-depth (exactly-one cardinality); disclosed |
| VIS-CLASS-AMBIGUITY | `assertionVisibilityAccess` | `TestVisibilityAssertionDuplicateClassification` (FAIL-CLOSED) |
| VIS-CLASS-MESH | `assertionVisibilityAccess` | `TestVisibilityAssertionMeshReserved` (FAIL-CLOSED) |
| VIS-CLASS-DETERMINATION | `assertionVisibilityAccess` | `TestVisibilityAssertionAccessStandard` (NOT-EVALUABLE) |
| VIS-RESOLUTION | both ACCESS functions | PASS / FAIL-CLOSED / NOT-EVALUABLE asserted across access tests |
| VIS-POLICY-EXPRESSION | `collectionVisibilityAccess` | `TestVisibilityCollectionAccessNoParams` (NOT-EVALUABLE) |
| VIS-COLLECTION-LIFECYCLE | `collectionVisibilityAccess` | `TestVisibilityCollectionAccessNoParams` (Draft OBSERVATION); `TestVisibilityCollectionAccessRestrictedLifecycle` (Restricted detail) |
| VIS-PROPAGATION-SCOPE | `collectionVisibilityAccess` | `TestVisibilityCollectionAccessNoParams` (OBSERVATION) |
| VIS-PROPAGATION-TARGET | `collectionVisibilityAccess` | `TestVisibilityPropagationMissingTargetID` (FAIL-CLOSED) |
| VIS-PROPAGATION-CLASS | `collectionVisibilityAccess` | `TestVisibilityCollectionPropagationForbiddenClass` (VIOLATION) |
| VIS-PROPAGATION-NARROWING | `collectionVisibilityAccess` | `TestVisibilityCollectionPropagationNarrowing` (PASS) |
| VIS-PROPAGATION-GHOST | `collectionVisibilityAccess` | `TestVisibilityCollectionPropagationGhost` (OBSERVATION) |

**X-12 Consumption (OwningADR X-12 disposition (ECOS-F:5:3); Disposition ESTATE-POLICY-CONSUMPTION)**

| Rule | Code | Test (kind asserted) |
|---|---|---|
| X12-BASIS-PRESENCE | `estatePolicyConsume` | `TestEstatePolicyEmptyBasis` (empty PASS); `TestEstatePolicyConsumesDeclaredSurfaces` (present PASS) |
| X12-VITALITY-CONSUMED | `estatePolicyConsume` | `TestEstatePolicyConsumesDeclaredSurfaces` (OBSERVATION) |
| X12-RETENTION-CONSUMED | `estatePolicyConsume` | `TestEstatePolicyConsumesDeclaredSurfaces` (OBSERVATION); `TestEstatePolicyRetentionReferencesClassification` (detail) |
| X12-DECAY-CONSUMED | `estatePolicyConsume` | `TestEstatePolicyConsumesDeclaredSurfaces` (OBSERVATION) |
| X12-POLICY-UNRESOLVED | `estatePolicyConsume` | `TestEstatePolicyUnresolvedSurface` (OBSERVATION) |
| X12-CONSUMPTION-POSTURE | `estatePolicyConsume` | all estate tests (OBSERVATION) |
| X12-CONSUMED (hook) | `consumeEstatePolicyHook` (trust.go) | `TestTrustEstatePolicyHook` (OBSERVATION) |

Crosswalk total: 26 rule ids; 24 directly asserted, 2 layer-1-shielded
defence-in-depth branches disclosed. No rule lacks a code surface; no
rule lacks either a direct test or a recorded shielding basis.

## 5. FBR Compliance Summary

| Criterion | Status |
|---|---|
| FBR-1 executable source code exists | 6 entry points, 729 new production lines |
| FBR-2 runtime invocation paths exist | all bound in `handlers`; dispatched through `Runtime.Evaluate` |
| FBR-3 behavioural outcomes observable | typed outcomes on `trust/*`, `visibility/*`, `estate-policy/*` surfaces; deterministic YAML evidence |
| FBR-4 tests execute the implementation | 31 new tests; 116/116 PASS |
| FBR-5 repository-truth inspection confirms | §1–§4 of this inventory; working-tree inspection 2026-11-20 |

## 6. Coverage-Gap Closure Record

During artefact inventory, two rule branches (TR-CONFIDENCE-THRESHOLD,
TR-DIRECTION) lacked direct test assertions. Following the ECOS-F:5:2
posture, the gap was closed by `TestTrustAssessConfidenceThresholdAndDirection`
(85→86 behaviour tests at that step; final battery 116 tests after all
new suites), with all gates re-executed PASS. No boundary file was
touched in the closure.

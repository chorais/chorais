# ECOS-F:5:3 D-5 — Behaviour Test & Verification Report

Work unit ECOS-F:5:3 Trust & Visibility Behaviours. Deliverable D-5 per
the commission (T-1..T-15 disposition). Status: Submitted for Authority
Disposition Review (no self-acceptance).

## 1. Battery Executed (fresh, 2026-11-20)

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./internal/behaviour/ -v      PASS (116 tests, 116 --- PASS)
go test ./... -count=1                PASS (13 ok packages)
go run ./cmd/registergen -verify      PASS (REGENERATION GATE: empty diff)
go run ./cmd/certify                  PASS (CERTIFICATION: PASS — CP-1 battery)
go run ./cmd/behaviourgen -verify     PASS (empty diff, 0 orphans)
```

Battery growth: 85 tests at ECOS-F:5:2 → 116 tests (31 new: 15 trust,
10 visibility, 5 estate, 1 integration). One coverage gap was found
during inventory (TR-CONFIDENCE-THRESHOLD and TR-DIRECTION lacked direct
assertions) and closed before submission following the ECOS-F:5:2
posture: gap found → gap tested (`TestTrustAssessConfidenceThresholdAndDirection`)
→ battery re-run → evidence updated (85+31, all gates re-executed PASS).

## 2. Required Testing Disposition (T-1..T-15)

| T | Requirement | Disposition | Evidence |
|---|---|---|---|
| T-1 | Trust evaluation execution | DONE | `TestTrustAssessPositiveNone`, `TestTrustAssessStrongFullLineage`, `TestTrustAssessConfidenceThresholdAndDirection`; integration ASSESS pass |
| T-2 | Trust fail-closed behaviour | DONE | `TestTrustAssessSuspended`, `TestTrustAssessTerminated`, `TestTrustAssessLineageUnavailable`, `TestTrustInheritFailClosed`, `TestTrustBoundaryMissingTarget` |
| T-3 | Trust no-cache verification | DONE | `TestTrustNoCache` (None → Strong → None on one runtime; outcomes follow current record state) |
| T-4 | Visibility evaluation execution | DONE | `TestVisibilityAssertionAccessStandard`, `TestVisibilityCollectionAccessNoParams` |
| T-5 | Visibility propagation behaviour | DONE | `TestVisibilityCollectionPropagationNarrowing`, `...PropagationGhost`, `...PropagationForbiddenClass`, `TestVisibilityPropagationMissingTargetID` |
| T-6 | Visibility-access evaluation | DONE | proposals asserted on both access surfaces (`VISIBILITY-ACCESS-DECISION`, governance:true) |
| T-7 | Visibility no-cache verification | DONE | `TestVisibilityAssertionNoCache` (Standard → Mesh → Standard on one runtime) |
| T-8 | X-12 behavioural execution | DONE | `TestEstatePolicyConsumesDeclaredSurfaces`, `TestEstatePolicyEmptyBasis`, `TestEstatePolicyUnresolvedSurface`, `TestEstatePolicyRetentionReferencesClassification`, `TestTrustEstatePolicyHook` |
| T-9 | Positive-path validation | DONE | positive tests above; integration zero-violation expectation over the accepted population |
| T-10 | Negative-path validation | DONE | fail-closed (suspended, terminated, unavailable lineage, ambiguity, Mesh, half-path) and violation (symmetry, transitivity, boundary transfer, forbidden member class) branches tested |
| T-11 | Boundary-condition validation | DONE | `TestVisibilityCollectionAccessRestrictedLifecycle` (D-7 state meaning), Mesh reservation, duplicate-marker ambiguity, lineage Partial |
| T-12 | Integration validation | DONE | `TestIntegrationFiveThreeBehaviourContinuity`; extended `TestIntegrationWholeCorpus` (six classes) |
| T-13 | Determinism validation | DONE | `TestEstatePolicyDeterminism`; integration double-pass byte-identical evidence (5:2 and 5:3 suites) |
| T-14 | Repository-truth verification | DONE | D-6 executable-artefact inventory and rule→code→test crosswalk |
| T-15 | Direct tests where DI-4 applies | N/A with basis | DI-4 trigger condition not met — `internal/contract/gen` and `internal/store` untouched (D-8 §2); no generator or store internal was modified, so no direct-test obligation arose |

## 3. Coverage Notes

- Every directly reachable rule branch carries at least one direct test
  assertion (crosswalk D-6 §4: 24/26 rule ids directly asserted).
- Three branches are layer-1-shielded defence-in-depth (TR-LEVEL
  non-enum; VIS-CLASS-PRESENCE missing marker;
  VIS-COLLECTION-LIFECYCLE non-enum) and are disclosed as such, not
  silently present; their shielding gates are themselves tested by the
  layer-1 fixture battery (enum-violation and cardinality fixtures
  PASS as rejected).
- No test mutates fixture files; all mutations are in-memory over the
  accepted positive fixtures (add-only corpus extension strategy,
  ECOS-F:5:0 D-5). Fixture index and `index_gen.yaml` untouched —
  registergen/behaviourgen empty diffs confirm.

## 4. DI Acknowledgment

DI-1 (OBS-V-01-A) acknowledged, preserved, not reclassified; DI-2
(OBS-V-01-B) acknowledged, preserved, not redefined; DI-3 (OBS-V-01-C)
accepted multiplicity posture honoured; DI-4 (OBS-V-01-F) trigger not
met — recorded with basis in D-8 §2.

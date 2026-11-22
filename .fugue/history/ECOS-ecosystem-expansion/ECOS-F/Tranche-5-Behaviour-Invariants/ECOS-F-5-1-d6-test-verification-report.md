# ECOS-F:5:1 — D-6 Test & Verification Report

## Status

Submitted for Authority Acceptance Review (Required Testing T-1..T-8;
AC-9..AC-14). All results below were executed fresh this session
(2026-11-20) against the final implementation state.

## 1. Unit Test Suites — 28 tests, all PASS

### 1.1 `internal/semantic` — 22 tests PASS (AC-9..AC-12)

| Test | Requirement |
|---|---|
| TestCorpusClassificationIntegrity | corpus classification completeness (S-2) |
| TestEvaluatePositiveFAAssertion | T-1 positive invariant execution |
| TestRoutedObligationsExecuted | T-4 routed-obligation execution |
| TestTemporalInstantNegative | T-4 TemporalInstant negative |
| TestTemporalInstantRequiresExplicitOffset | T-4 offset-less instant violation |
| TestClosedEnumSequenceNegative | T-4 OBS-4:3-C element violation |
| TestClosedEnumSequencePositiveMappingElement | T-4 mapping-element member check |
| TestEpistemicKeyProhibition | T-2 negative direct-kind execution |
| TestEpistemicKeyDeclaredFieldBoundary | T-1 declared-field boundary holds |
| TestIdentityDuplicateKeyDetection | T-2 node-level identity detection |
| TestMinimumReferenceSurfaces | T-1/T-2 min-refs binding + withholding |
| TestFailClosedMalformedYAML | T-3 fail-closed gate |
| TestFailClosedNonConformantDocument | T-3 layer-1-conformance gate |
| TestFailClosedUnknownClass | T-3 unknown-class gate |
| TestGhostWithoutViewIsSkipped | T-3-adjacent nil-view skip (no false evidence) |
| TestGhostObservationAgainstEmptyView | OBS-V-01-D observation path |
| TestGhostResolvedAgainstPopulatedView | OBS-V-01-D resolution control |
| TestCorpusUniqueSingleRecord | T-1 corpus-unique single record |
| TestCorpusUniqueCollision | T-2 composite-key collision (order-independent) |
| TestCorpusUniqueWithoutView | T-3-adjacent view-withheld skip |
| TestEvidenceDeterminism | T-5 determinism (identical inputs → identical evidence) |
| TestProviderRoundTripEvaluation | T-7 provider round-trip evaluation |

### 1.2 `internal/behaviourgen` — 6 tests PASS (AC-13)

| Test | Requirement |
|---|---|
| TestGenerationDeterminism | T-5/T-6 deterministic generation |
| TestCorpusGateEmptyDiffZeroOrphans | T-6 corpus gate (empty diff, 0 orphans) |
| TestFixturesCarryProvenance | TR-1 provenance on every fixture |
| TestLayer1PostureMatchesDeclaration | GE-3 add-only / layer-1 posture |
| TestBehaviouralCorpusEvaluation | T-6 corpus evaluates per declared expectations |
| TestProviderRoundTripEvaluation | T-7 provider round-trip over behaviour corpus |

## 2. Full Repository Battery (layer-1 floor held)

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./...                         PASS (12 packages)
go run ./cmd/registergen -verify      PASS — REGENERATION GATE: PASS
                                      (empty diff; layer-1 corpus
                                      byte-identical)
go run ./cmd/certify                  PASS — CP-1 battery over 401
                                      fixtures: CERTIFICATION: PASS
go run ./cmd/behaviourgen -verify     PASS — BEHAVIOURAL CORPUS GATE:
                                      PASS (empty diff, 0 orphans)
```

The `certify` result re-executes the complete CP-1 gate set over the
realised model at this behaviour advance, holding the CP-1 floor
(charter O-5; CP-2 C-5) and evidencing that Register Revision 11 and
layer-1 are unchanged (AC-15, AC-16).

## 3. Requirement Mapping (T-1..T-8)

| Req | Evidence | Result |
|---|---|---|
| T-1 positive invariant execution | TestEvaluatePositiveFAAssertion; routed-positive and ghost-resolved fixtures | PASS |
| T-2 negative invariant execution | epistemic / identity / corpus-unique / closed-set / temporal negatives (tests + fixtures) | PASS |
| T-3 fail-closed behaviour | 3 gate tests + fail-closed fixture (L1-rejected → engine-gate refusal recorded) | PASS |
| T-4 routed-obligation execution | TestRoutedObligationsExecuted + temporal/closed-set tests + fixtures | PASS |
| T-5 determinism verification | TestEvidenceDeterminism; TestGenerationDeterminism; deterministic matrix rerun | PASS |
| T-6 corpus verification | TestBehaviouralCorpusEvaluation; behaviourgen -verify (0 orphans) | PASS |
| T-7 provider verification where applicable | TestProviderRoundTripEvaluation (both suites) — fresh provider per fixture (identity-idempotent persist discipline) across fs/sqlite/postgres; full pairwise/restart populations remain 5:2..5:5 | PASS |
| T-8 direct tests for modified generator/store internals | **NOT TRIGGERED** — `internal/contract/gen` and `internal/store` untouched (DI-4, D-4 §2) | N/A |

## 4. Non-Success & Failure-Path Evidence (S-5)

- engine-gate refusals recorded as FAIL-CLOSED outcomes (3 test paths
  + 1 fixture) — never silent, never corrected;
- NOT-EVALUABLE withholding recorded rather than guessed (min-refs
  fixture);
- OBSERVATION proposals recorded rather than decided (ghost fixtures);
- nil-view skips count zero — no fabricated ghost evidence;
- violation > not-evaluable > pass aggregation deterministic.

The engine is observable and testable: evidence output is deterministic
YAML (T-5), and `cmd/semantic-matrix` reproduces the D-2 classification
byte-for-byte.

## 5. Disposition

**Testing & Verification — COMPLETE.** 28/28 new tests PASS; full
battery PASS including the CP-1 certification floor; T-1..T-7
evidenced; T-8 not triggered (mandate conditions absent, disclosed in
D-4 §2).

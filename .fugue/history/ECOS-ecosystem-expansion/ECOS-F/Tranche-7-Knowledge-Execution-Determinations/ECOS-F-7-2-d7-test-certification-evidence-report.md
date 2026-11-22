# ECOS-F:7:2
# D-7 Test & Certification Evidence Report

## Status

Deliverable of ECOS-F:7:2. This report inventories the executed test
estate, records the verification battery, and states the CP-4
evidence-reuse posture for the determination surface.

## Verification Battery (fresh execution, final code state, all green)

```text
go build ./...                          PASS
go vet ./...                            PASS
go test ./... -count=1                  20 packages ok (35 determination
                                        tests; PostgreSQL provider
                                        equivalence and restart legs ran
                                        and passed — not skipped)
go run ./cmd/registergen -verify        PASS — empty diff
go run ./cmd/behaviourgen -verify       PASS — empty diff, 0 orphans
```

## Live Invocation Evidence

Production CLI executions during this session against a durable filesystem
store (population carried from the certified restart chain):

```text
lattice propose ...   deterministic propose outcome; candidate persisted
                      (record_ref FF-EVOLUTION-CANDIDATE/
                      ff-evolution-candidate-smoke-002; round-trip
                      verified; proposal digest recorded)
lattice determine ... deterministic determine outcome; governance record
                      persisted (record_ref FB-GOVERNANCE-RECORDS/
                      fb-governance-records-smoke-001; decision accepted
                      transcribed; round-trip verified)
duplicate-identity    re-proposal with the same record id collided
re-execution          fail-closed (ET-1 record identity) at the CLI
                      surface — the production invocation path carries
                      the store's collision posture
```

The surfaces are invocation-reachable, not test-only.

## Determination Test Estate (35 tests, all passing)

```text
Positive paths            TestProposeAssertionPositive,
                          TestProposeRelationshipPositive,
                          TestDeterminePositive
Artefact verification     TestProposeCandidateRecordVerification
                          (candidate record decode; input records
                          unmutated)
Denial postures           TestProposeSubjectNotRealisedDenial,
                          TestProposeEvidenceNotRealisedDenial,
                          TestDetermineProposalNotRealisedDenial,
                          TestDetermineSubjectNotRealisedDenial,
                          TestVisibilityDeniedContentFree (both surfaces,
                          content-free, nothing persists)
Parse gates               TestUnknownRootKey, TestDuplicateRootKey,
                          TestUnknownBodyKey, TestMalformedRequestYAML,
                          TestMissingProposalMapping,
                          TestMissingTransitionKey,
                          TestUnknownProposalLevelKey,
                          TestDuplicateProposalLevelKey,
                          TestUnknownRungFailsClosed,
                          TestSubjectClassGate, TestEvidenceClassGate,
                          TestRedundantTransitionFailsClosed,
                          TestEvidenceSubjectMismatch,
                          TestUnsafeComponentsFailClosed,
                          TestMalformedInstantFailsClosed,
                          TestDetermineGatesFailClosed,
                          TestDetermineMissingAttribution,
                          TestDetermineRolesNotSequence
Determinism               TestDeterminism (two fresh stores byte-identical)
Collision                 TestReExecutionCollidesFailClosed
Trust                     TestTrustConsumptionResolvedNone,
                          TestTrustNoCacheTriPhase,
                          TestTrustDivergenceAmbiguous
Governance                TestZeroGrantPaths
Provider equivalence      TestDeterminationProviderEquivalence,
                          TestDeterminationCrossProviderTrustOrdering
                          (PostgreSQL ran and passed)
```

## Restart Test Estate

`internal/restart` package: 24 tests passing, including the determination
chain across all three providers (PostgreSQL leg ran) and the
three-way comparison agreement surface (detail in D-6).

## CP-4 Evidence-Reuse Posture

Per the ECOS-F:7:0 D-6 CP-4 planning report, the following evidence is
produced in reusable form for the future CP-4 certification (still a
separately commissioned stage — :7:5):

```text
CP4-C1 knowledge execution realised      D-1 runtime reality; D-7 live
                                         invocation evidence
CP4-C2 determination correctness         D-3 lifecycle + ladder discipline;
                                         D-7 positive/gate test estate
CP4-C3 trust consumption                 D-4 (tri-phase no-cache,
                                         divergence, TRUST-USE-DECISION);
                                         D-5 D-3 evidence forms
CP4-C4 governance-boundary verification  D-5 (D-1/D-2/D-7 doctrine
                                         evidence forms; zero grant paths)
CP4-C5 CP-1/CP-2/CP-3 floor revalidation preserved this session (full
                                         battery green; register and
                                         behaviour gates empty diff) —
                                         re-execution remains CP-4's
                                         obligation
CP4-C6 provider and restart certification D-2 provider equivalence; D-6
                                         SD-1 chain + three-way compare
CP4-C7 evolution-candidate certification D-3 proposal lifecycle; D-6
                                         reproduction measurements
CP4-C8 repository truth inspection       claim → code → test → fixture →
                                         evidence routing recorded in D-8
```

## Regression Posture

```text
CP-1 (structural floor)      preserved — register gate empty diff
CP-2 (behavioural floor)     preserved — full suite green including all
                             ECOS-F:4/5 behaviour tests
CP-3 (certification floor)   preserved — ECOS-F:6 discovery/query/enumeration
                             estates all green; restartcheck full chain
                             green on all three providers
M-4 Discoverable & Queryable preserved
```

## Conclusion

The commissioned test estate is fully executed and green from the final
code state; the determination surface carries reusable CP4-C1..C4 evidence
and preserves all certification floors.

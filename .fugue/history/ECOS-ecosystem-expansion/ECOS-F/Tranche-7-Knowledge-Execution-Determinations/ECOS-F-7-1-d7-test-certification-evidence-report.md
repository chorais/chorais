# ECOS-F:7:1
# D-7 Test & Certification Evidence Report (S-8)

## Status

Deliverable of ECOS-F:7:1 B-11 Assessment Runtime, commissioned under the
approved ECOS-F:7 charter (S-8: Certification Evidence Preparation; M-5
active; CP-4 active target). This report inventories the executed test
estate, maps it to the commissioned T-1..T-21 obligations and the
AC-1..AC-21 acceptance criteria, records the verification battery
results, and states the CP-4 evidence-reuse posture.

## Verification Battery (executed this session, all green)

```text
go build ./...                          PASS
go vet ./...                            PASS
go test ./... -count=1                  19 packages ok (25 assessment
                                        tests; PostgreSQL provider
                                        equivalence ran and passed)
go run ./cmd/registergen -verify        PASS — REGENERATION GATE:
                                        empty diff
go run ./cmd/behaviourgen -verify       PASS — BEHAVIOURAL CORPUS GATE:
                                        empty diff, 0 orphans
```

Live invocation evidence: `go run ./cmd/lattice assess -provider
filesystem -location … -file request.yaml` executed through the
production command during the session and returned a deterministic
assessment outcome — the surface is invocation-reachable, not test-only.

## Required Testing — Commissioned Mapping (T-1..T-21)

```text
Runtime
T-1  evolution positive path   TestEvolutionAssessmentPositive
T-2  maturity positive path    TestMaturityAssessmentPositive
T-3  dissonance positive path  TestDissonanceAssessmentPositive
T-4  boundary conditions       TestSubjectNotRealisedDenial,
                               TestMaturityOnAssertionFailsClosed,
                               TestUnknownAssessmentKind,
                               TestUnknownRequestKey,
                               TestDuplicateRequestKey,
                               TestMalformedRequestYAML,
                               TestMissingRequestID,
                               TestNoSignalsZeroProposals
T-5  determinism               TestDeterminismAndZeroGrantPaths
                               (byte-equal re-execution)
Trust
T-6  trust consumption         TestTrustConsumptionResolvedNone
T-7  trust no-cache            TestTrustNoCacheTriPhase
T-8  divergent trust           TestTrustDivergenceAmbiguous
Governance
T-9  proposal generation       TestAllProposalsGovernanceBound
                               (+ positive-path proposal assertions)
T-10 proposal provenance       TestAllProposalsGovernanceBound
                               (+ digest assertion in
                               TestEvolutionAssessmentPositive)
T-11 zero grant paths          TestDeterminismAndZeroGrantPaths
                               (full-register sweep) + zero-Persist
                               posture
T-12 assessment never grants   TestAllProposalsGovernanceBound,
                               TestVisibilityDeniedContentFree
Provider
T-13 filesystem execution      TestAssessmentProviderEquivalence
T-14 SQLite execution          TestAssessmentProviderEquivalence
T-15 PostgreSQL execution      TestAssessmentProviderEquivalence
                               (ran and passed; not skipped)
T-16 provider equivalence      TestAssessmentProviderEquivalence +
                               TestAssessmentCrossProviderInputOrdering
Regression
T-17 CP-1 verification         full battery + regeneration gate
                               (structural floor preserved)
T-18 CP-2 verification         full test suite (behavioural floor
                               preserved)
T-19 CP-3 verification         full battery + both regeneration
                               gates (certification floor preserved)
T-20 register verification     registergen -verify (empty diff;
                               Register Revision 11 unchanged)
T-21 behaviour verification    behaviourgen -verify (empty diff,
                               0 orphans)
```

## Acceptance Criteria Mapping (AC-1..AC-21)

```text
AC-1  B-11 runtime exists            D-1; integration files
AC-2  evolution assessment exists    T-1
AC-3  maturity assessment exists     T-2
AC-4  dissonance assessment exists   T-3
AC-5  reachable via invocation       dispatch + CLI smoke evidence
AC-6  proposal generation exists     T-9; D-3
AC-7  proposal provenance exists     T-10; D-3
AC-8  proposals deterministic        T-5; D-3
AC-9  assessment never grants        T-11/T-12; D-5
AC-10 zero grant paths demonstrated  T-11; zero-Persist posture
AC-11 Schema ≠ Governance preserved ET-1 gates; T-20; D-5
AC-12 Engines Propose / Governance  T-9; D-5
      Decides preserved
AC-13 trust consumed at use         T-6/T-7; D-4
AC-14 trust never cached            T-7
AC-15 trust divergence handled      T-8
AC-16 provider equivalence          T-13..T-16; D-6
AC-17 CP-1 preserved                battery (T-17)
AC-18 CP-2 preserved                battery (T-18)
AC-19 CP-3 preserved                battery + gates (T-19)
AC-20 Register Revision 11          regen gates (T-20)
      unchanged
AC-21 completion statement          D-8
```

No commissioned acceptance criterion is unmet.

## CP-4 Evidence Reuse Posture (S-8)

Evidence produced by :7:1 is structured for reuse at CP-4 execution:

```text
CP4-C1  knowledge execution realised    D-1/D-2 runtime evidence;
                                        positive-path tests T-1..T-3;
                                        invocation reachability
CP4-C2  determination correctness       proposal-correctness evidence
                                        accrued (T-1..T-3, T-5, T-9,
                                        T-10); determination-correctness
                                        evidence accrues at :7:2 when
                                        determination artefacts exist
CP4-C3  trust consumption certified     D-4; T-6/T-7/T-8
CP4-C4  governance-boundary             D-5; T-11/T-12; ET-1 gates
        verification
```

CP-1, CP-2 and CP-3 remain preserved certification floors (T-17..T-19);
no CP-4 certification execution occurred (E-10 posture of :7:0 carried
forward — this unit prepares evidence only).

## Exclusions Held

No certification execution, no registry mode, no repository operations,
no determination or evolution-candidate persistence, Register Revision
11 unchanged. All thirteen standing pauses remain unlifted.

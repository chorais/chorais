# ECOS-F:7:4
# D-7 Test & Verification Report

## Status

Deliverable of ECOS-F:7:4 "Corpus & CP-4 Preparation" (Part II of the
Combined ECOS-F:7:3 Acceptance Determination & ECOS-F:7:4 Commissioning
Authority Act; third Fugue-Fast AF-2 activity). This report indexes the
corpus test estate added by this work unit, records the fresh
verification battery, and indexes the CP-4 preparation evidence
produced — without executing certification.

## Fresh Verification Battery (all green, final code state)

```text
go build ./...                        PASS
go vet ./...                          PASS
go test ./... -count=1                21 packages ok (PostgreSQL legs
                                      ran, not skipped; package count
                                      unchanged from :7:3 — new test
                                      files live in existing packages)
go run ./cmd/registergen -verify      PASS — empty diff (Register
                                      Revision 11 unchanged)
go run ./cmd/behaviourgen -verify     PASS — 0 orphans
```

## Corpus Test Inventory (10 new tests, this work unit)

```text
internal/assessment/corpus_test.go
  TestAssessmentCorpusEstateIntegrity
      index/fixture/seed counts intact (index + 14 fixtures + 7
      seeds); every fixture loads and parses
  TestAssessmentCorpusConformance
      every fixture executes against the assess surface with a STRICT
      ZERO-DELTA population invariant on every record class (read-only
      surface); expected proposal observations asserted
      (governance_proposals 2 on the evolution positive incl. the B-7
      ACCESS evaluation, 1 on the quiet positive, 0 on the dissonance
      positive)
  TestAssessmentCorpusProviderConformance
      the conformance battery re-run on sqlite and postgres legs

internal/determination/corpus_test.go
  TestDeterminationCorpusEstateIntegrity
      index/fixture/seed counts intact (index + 15 fixtures + 5 seeds
      incl. the hand-crafted FF-EVOLUTION-CANDIDATE)
  TestDeterminationCorpusConformance
      fixtures declare executor propose|determine; exact
      candidate_delta / governance_delta class-count deltas asserted;
      verbatim denial reasons asserted; boundary fixture
      det-boundary-record-identity-collision asserts ET-1 at the store
      identity level (op persist, empty rule)
  TestDeterminationCorpusProviderConformance
      the conformance battery re-run on sqlite and postgres legs

internal/evolution/corpus_test.go
  TestFoundationCorpusEstateIntegrity
      index/fixture/seed counts intact (index + 13 fixtures + 10
      seeds)
  TestFoundationCorpusConformance
      every fixture executes through the runner (fixture request body
      wrapped under a `request:` root envelope); fixture-calibrated
      outcomes asserted (governance_proposals, semantic observation
      tallies, verbatim denial sentences, visibility gating)
  TestFoundationCorpusProviderConformance
      the conformance battery re-run on sqlite and postgres legs
  TestFoundationCorpusReExecutionCollision
      runner-level re-execution of a fixture request collides
      fail-closed at the record identity — the record is never
      overwritten
```

Fixture calibration discipline: all fixtures were calibrated against
actual executor output — `governance_proposals` counts, semantic
observation tallies and verbatim denial sentences. No fixture was
weakened to pass.

## Prior Test Estate (intact)

The prior test estate is unchanged and green. `go test ./... -count=1`
reports **21 packages ok — the same package count as :7:3** (the new
corpus test files live in existing packages: `internal/assessment`,
`internal/determination`, `internal/evolution`). The certified
:7:1..:7:3 test estate, including the trust no-cache estate and the
in-process restart tests, is untouched by this work unit.

## Provider Equivalence Coverage in the Corpus Runners

Each of the three corpus estates carries sqlite + postgres legs in its
provider-conformance test, so the fixture-calibrated behaviour battery
runs across all three certified providers:

```text
assessment corpus     filesystem + sqlite + postgres
determination corpus  filesystem + sqlite + postgres
foundation corpus     filesystem + sqlite + postgres
```

## SD-1 / Compare / Smoke Evidence (fresh, OS-process)

```text
11-phase chain (persist → enumerate-verify → discovery-persist →
discovery-verify → determination-persist → determination-verify →
foundation-persist → foundation-verify → query-persist →
query-verify → verify) exit 0 on filesystem (/tmp/lattice-cp4-restart-fs),
sqlite (/tmp/lattice-cp4-restart-sqlite) and postgres
(/tmp/lattice-cp4-restart-pg); foundation-verify 2/2 executions,
FD 5/5 per provider; three-way foundation-compare PASS (all pairs
AGREE; report /tmp/lattice-cp4-compare.yaml); postgres final verify
report /tmp/lattice-cp4-restart-pg/report.yaml: pass: true, failed: 0.
Foundation record SHA-256s identical across providers and identical
to :7:3 recorded values (faf4b4633ea3da16… / 01986c4cde0d61d9…).
Live CLI smoke through the production command `lattice foundation`
(provider sqlite, request fnd-cp4-smoke-001): full outcome — candidate
realised, transition Evidenced→Authorised, linkage 2, proposals 1,
trust consumed/resolved None, visibility gated/denied false, FD record
fd-re-evaluation-trigger-cp4-smoke persisted with round-trip
verification (sha256 50995cd439f530b66212556932c9ad76678f2a40dd50a359d30da7c23a6c0281).
```

## CP-4 Evidence Produced (preparation, not execution)

CP-4 remains a separately commissioned certification stage. The
following reusable evidence was produced toward it by this work unit:

```text
CP4-C1 (knowledge execution realised)        the corpus estates prove
                                             all three surfaces
                                             (assessment, determination,
                                             foundation) execute
                                             against real, fixture-
                                             calibrated estates; the
                                             production CLI remains
                                             invocation-reachable
                                             (live smoke)
CP4-C2 (determination correctness)           determination corpus
                                             conformance: executor
                                             propose|determine split,
                                             exact class-count deltas,
                                             verbatim denial reasons,
                                             store-identity ET-1
                                             boundary fixture
CP4-C3 (trust consumption certified)         foundation corpus trust
                                             observations (resolved at
                                             use, consumed, per
                                             execution, never cached)
                                             extending the certified
                                             :7:1..:7:3 no-cache estate
CP4-C4 (governance-boundary verification)    corpus zero-grant
                                             invariants: assessment
                                             strict zero-delta,
                                             discovery/query zero-delta,
                                             schema-≠-governance
                                             negatives (D-4 report),
                                             doctrine preservation
                                             evidence (D-4 report)
CP4-C6 (provider and restart certification)  provider-conformance legs
                                             on all three estates plus
                                             the fresh 11-phase SD-1
                                             chain on three providers
                                             with three-way equivalence
                                             (D-5 report)
CP4-C5 / CP4-C7 / CP4-C8                     remain future commissioned
                                             work (floor revalidation,
                                             evolution-candidate
                                             certification, repository
                                             truth inspection)
```

**CP-4 certification execution remains ECOS-F:7:5.** No certification
execution occurred in this work unit; CP-1, CP-2 and CP-3 remain
preserved certification floors (fresh battery above).

## Conclusion

The corpus estates add 10 executable tests over 42 fixtures and 22
seeds with sqlite + postgres legs per estate; the fresh battery is
green on the final code state with the package count unchanged from
:7:3; SD-1 preservation evidence and the live CLI smoke are banked;
CP-4 preparation evidence is produced without executing certification.

---

This report is submitted for the ECOS-F:7:4 Disposition Review. All
thirteen standing pauses remain unlifted.

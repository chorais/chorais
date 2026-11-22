# ECOS-F:7:4
# Execution Record — Corpus & CP-4 Preparation

## Status

Execution record for ECOS-F:7:4 Corpus & CP-4 Preparation, executed
under Part II of the Combined ECOS-F:7:3 Acceptance Determination &
ECOS-F:7:4 Commissioning Authority Act (third Fugue-Fast AF-2
activity), commissioned 2026-11-22. Submitted for the ECOS-F:7:4
Disposition Review. No self-acceptance occurs; no authority is
exercised by this record.

## Commissioned Purpose

Per the commission: corpus preparation across realised execution
surfaces (S-1), CP-4 evidence preparation for CP4-C1..C8 (S-2), CP4-C5
floor revalidation preparation (S-3), SD-1 inheritance where required
(S-4), and doctrine verification preservation across all realised
execution paths (S-5) — with explicit exclusions E-1..E-10, including
no CP-4 certification execution (reserved to ECOS-F:7:5) and no
tranche certification determination.

## What Was Executed

1. **Corpus estates (S-1)** — three certification-corpus fixture
   estates built additively over the realised execution surfaces, each
   executed against real production executors via corpus runners:
   - `tests/fixtures/assessment/` — index + 14 fixtures + 7 seeds;
     3 positives (evolution/maturity/dissonance), 1 quiet positive,
     1 boundary (ET-1 E-REF-TYPING), 2 denials, 7 negatives;
     runner `internal/assessment/corpus_test.go` (3 tests) with strict
     zero-delta population invariants (read-only surface).
   - `tests/fixtures/determination/` — index + 15 fixtures + 5 seeds
     (incl. hand-crafted FF-EVOLUTION-CANDIDATE); 3 positives, 2
     denials, 1 store-identity collision boundary (ET-1 op persist),
     9 negatives; runner `internal/determination/corpus_test.go`
     (3 tests); fixtures declare executor propose|determine with exact
     candidate_delta/governance_delta class-count deltas and verbatim
     denial reasons.
   - `tests/fixtures/foundation/` — index + 13 fixtures + 10 seeds;
     2 positives (linkage 2 / linkage 0), 2 denials, 9 negatives
     (incl. E-ENUM-MEMBERSHIP trigger, E-REF-TYPING wrong-candidate-
     class); runner `internal/evolution/corpus_test.go` (4 tests incl.
     runner-level `TestFoundationCorpusReExecutionCollision`); runner
     wraps fixture request bodies under a `request:` root envelope.
   Totals: 42 fixtures, 3 runners, 10 new tests, 22 seeds. Calibration
   against actual executor output (governance_proposals counts,
   observation tallies, verbatim denial sentences); no expectation
   weakened to pass.

2. **CP-4 evidence assembly (S-2)** — the CP4-C1..C8 destination map
   consolidated against the :7:0 planning report; :7:1..:7:3 evidence
   units reconciled; :7:4 additions recorded; explicit non-reuse
   statement recorded (D-2, D-6).

3. **CP4-C5 floor revalidation preparation (S-3)** — fresh full battery
   executed on the final code state (D-3).

4. **SD-1 (S-4)** — the corpus estates introduced no new persisted
   artefact classes, so no chain extension was required; the existing
   11-phase chain was re-executed fresh across filesystem, sqlite and
   postgres as preservation evidence (D-5).

5. **Doctrine preservation (S-5)** — all charter doctrines D-1..D-7
   remain executable obligations; the corpus now carries doctrine
   evidence directly (D-4).

## Verification Battery (fresh, final code state, 2026-11-22)

```text
go build ./...                       PASS
go vet ./...                         PASS
go test ./... -count=1               21 packages ok (PostgreSQL legs ran)
go run ./cmd/registergen -verify     PASS — empty diff
go run ./cmd/behaviourgen -verify    PASS — 0 orphans
corpus runners (3 estates)           PASS — integrity + conformance +
                                     provider legs (sqlite, postgres)
SD-1 chain (11 phases)               PASS x3 providers (fresh
                                     re-execution; separate OS
                                     processes per phase)
foundation-compare                   PASS — three-way, all pairs AGREE
CLI smoke (lattice foundation)       PASS — full outcome produced,
                                     FD record round-trip verified
```

SD-1 detail: persist → enumerate-verify (42 classes) → discovery-
persist/verify (7/7) → determination-persist/verify (candidates 5/5,
governance 3/3) → foundation-persist/verify (FD 5/5; linkage 2/0;
SHAs `faf4b4633ea3da16…` det-001 and `01986c4cde0d61d9…` det-002,
identical across all three providers and to the :7:3 recorded values)
→ query-persist/verify → verify; postgres final verify report
pass: true / failed: 0; three-way foundation-compare AGREE on all
pairs. Live CLI smoke (request `fnd-cp4-smoke-001`, record
`fd-re-evaluation-trigger-cp4-smoke`) produced the full foundation
outcome — candidate realised, subject resolved, Evidenced→Authorised
transition observed (stored Evidenced, drift false), linkage 2 with
accepted decisions, trust consumed at use (resolved None), visibility
gated, governance_proposals 1, FD record persisted with
round_trip_verified true.

## Repository Truth

Every claim routes claim → code → test → fixture → evidence (D-8 §
Repository Truth). New files this unit: the three
`tests/fixtures/{assessment,determination,foundation}/` trees and the
three `internal/*/corpus_test.go` runners — nothing else. No
production code, store, contract or register file was modified; no
commits made. The untracked repo-root binaries are stale and unused;
all evidence derives from `go run ./cmd/...` on the final code state.

## Submission Statements (per commission)

```text
DI-4 Activated / Not Activated:            NOT ACTIVATED
SD-1 Executed / Not Executed:              EXECUTED
Trust Never Cached Preserved:              PRESERVED
Assessment Never Grants Preserved:         PRESERVED
Register Revision 11 Changed / Unchanged:  UNCHANGED
Successor Readiness (SR-1..SR-5):          YES
```

## CP-4 Readiness (mandatory section summary)

```text
CP4-C1  READY      CP4-C5  READY
CP4-C2  READY      CP4-C6  READY
CP4-C3  READY      CP4-C7  READY
CP4-C4  READY      CP4-C8  PARTIALLY READY
```

CP4-C8 (closing repository-truth inspection) remains a protected
ECOS-F:7:5 obligation. No certification was executed; no certification
determination was made.

## Deliverables

```text
D-1    ECOS-F-7-4-d1-corpus-preparation-report.md
D-2    ECOS-F-7-4-d2-cp4-evidence-assembly-report.md
D-3    ECOS-F-7-4-d3-cp4-c5-floor-revalidation-report.md
D-4    ECOS-F-7-4-d4-doctrine-preservation-report.md
D-5    ECOS-F-7-4-d5-restart-inheritance-report.md
D-6    ECOS-F-7-4-d6-evidence-completeness-assessment.md
D-7    ECOS-F-7-4-d7-test-verification-report.md
D-8    ECOS-F-7-4-d8-execution-record-recommendations.md
D-8A   ECOS-F-7-4-d8a-fugue-fast-successor-readiness.md
```

## Exclusions & Preservation

E-1..E-10 all held (D-8 § Exclusions Review). Register Revision 11
unchanged; CP-1/CP-2/CP-3 and M-4 preserved; the thirteen standing
pauses remain unlifted. ECOS-F:7 remains the active tranche with M-5
active and CP-4 the active certification target.

## Completion Statement

The commissioned corpus exists across discovery, query, assessment,
determination and foundation surfaces as executable expectations over
real production executors; CP4-C1..C8 evidence destinations are
consolidated and recorded with a mandatory readiness section; floors
were revalidated fresh; doctrine preservation holds; SD-1 was executed
fresh across three providers with three-way agreement; no CP-4
certification was executed; and the Authority possesses sufficient
evidence for the ECOS-F:7:4 Disposition Review and, if supported, an
ECOS-F:7:5 CP-4 Certification Commission.

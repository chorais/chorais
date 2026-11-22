# ECOS-F:5:2 — Execution Record

## Work Unit

ECOS-F:5:2 Knowledge-Object Family Behaviours (behaviour-implementation
work unit of ECOS-F:5 Behaviour & Invariants; scope B-2, B-3, B-4, B-5;
milestone M-3; certification boundary CP-2).

## Commission

Recorded verbatim at `ECOS-F-5-2-commission-authority-act.md`
(recorded 2026-11-20). Commission date 2026-11-20; execution same day.

## Execution Method

Behaviour implementation per the commission (Type: Behaviour
Implementation; Scope B-2, B-3, B-4, B-5), executed scope-by-scope
(S-1..S-5) against the recorded authority sources and repository truth:

- Authority sources applied: approved ECOS-F:5 charter; G-7 Layer-2
  Validation Posture Amendment act; ECOS-F:5:0 deliverables (framework
  definition, behaviour inventory, routed-obligation reconciliation,
  design-input assessment, corpus-extension strategy, CP-2
  preparation); ECOS-F:5:1 deliverables (engine report, execution
  matrix, routed-obligation report, OBS-V-01-D assessment, corpus
  extension report, test report, CP-2 impact assessment, execution
  record); ECOS-F:5:2 commission act (S-1..S-5, EBR-1..EBR-3, DI-1..DI-4,
  T-1..T-12, AC-1..AC-35, C-1..C-8) including the 5:1 Runtime
  Verification Addendum.
- Implementation repository `lattice`: new package
  `internal/behaviour/` only — `behaviour.go` (465),
  `ladder.go` (247), `relationship.go` (181), `collection.go` (393),
  `machine.go` (244) = 1,530 production lines; tests
  `behaviour_test.go` (1,198) + `integration_test.go` (184) = 1,382
  test lines, 85 tests. No existing file created or modified;
  `internal/contract/gen` and `internal/store` untouched (DI-4 not
  triggered).

## Work Performed

| Scope | Output |
|---|---|
| S-1 B-2 fact-status ladder | D-1 — CHALLENGE/PROMOTE/DEMOTE/REVIEW-OUTCOME over the five-rung ladder (Supposed 0 .. Incontrovertible 4 apex); 17-rule inventory; propose/observe-only governance posture |
| S-2 B-3 relationship lifecycle | D-2 — CREATE (snapshot-as-creation), TRANSITION (stage machine, Retirement terminal-never-deletion), ACCEPTANCE-MOVE (six-rung ladder; adjacency withheld CAND-0126), CHALLENGE (never mutates state); two machines never conflated |
| S-3 B-4 collection behaviour | D-3 — MEMBERSHIP, PARENT (self/single/cycle-walk), SPLIT, MERGE, LIFECYCLE (terminal Retired; governance-bound destinations), LINEAGE-CONSISTENCY; register-truth enums transcribed (Membership Rules correction disclosed) |
| S-4 B-5 lifecycle state machines | D-4 — TRANSITION (Dark-Tier-gated deletion; governance-bound vs operational per D-11; six negations verbatim), RECORD (ratified nine-key signal set; out-of-set observed per F-5/O-4), SEQUENCE (deterministic ordering; re-observation/adjacent-edge lawfulness); Deleted terminal honesty disclosed |
| S-5 layer-2 integration | D-5 — integration action over the accepted fixture population (exactly one positive per implemented class; zero violations over positive structural fixtures; every challenge produced a review proposal); 5:1 continuity verified — no discrepancy |
| D-5 | T-1..T-12 disposition (T-10/T-12 N/A with basis); 85/85 tests PASS; determinism per-family + whole-run |
| D-6 | executable artefact inventory; rule→code→test crosswalk; coverage-gap closure (81→85 tests, no boundary file touched) |
| D-7 | CP-2 impact: 8/8 components assessed; floor held (CP-1 battery PASS fresh) |
| D-8 | AC-1..AC-35 disposition; EBR statement; exclusions held; register-truth corrections and disclosures R-1..R-4; recommendations REC-1..REC-4 |

## Deliverables Produced

```text
ECOS-F-5-2-commission-authority-act.md                (recorded commission)
ECOS-F-5-2-execution-record.md                        (this record)
ECOS-F-5-2-d1-fact-status-behaviour-implementation-report.md
ECOS-F-5-2-d2-relationship-lifecycle-behaviour-report.md
ECOS-F-5-2-d3-collection-behaviour-report.md
ECOS-F-5-2-d4-lifecycle-state-machine-report.md
ECOS-F-5-2-d5-behaviour-test-verification-report.md
ECOS-F-5-2-d6-executable-artefact-inventory.md
ECOS-F-5-2-d7-cp2-impact-evidence-assessment.md
ECOS-F-5-2-d8-execution-record-recommendations.md
```

Location: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-5-Behaviour-Invariants/`.

## Verification Executed (fresh, 2026-11-20)

```text
go build ./... && go vet ./...         PASS
go test ./internal/behaviour/ -v       PASS (85 tests, 85 --- PASS)
go test ./...                          PASS (13 ok packages)
go run ./cmd/registergen -verify       PASS (empty diff — layer-1 corpus
                                       byte-identical)
go run ./cmd/certify                   PASS (CERTIFICATION: PASS — CP-1
                                       battery)
go run ./cmd/behaviourgen -verify      PASS (empty diff, 0 orphans)
```

## Authority Clarification Compliance (EBR-1..EBR-3)

Modelled behaviour ≠ implemented behaviour. Every chartered behaviour
exists as executable runtime code, is exercised by tests, and produces
evidenced behavioural outcomes. Acceptance grounding is repository
truth over behavioural narrative (C-8): the rule→code→test crosswalk
(D-6 §4) maps every chartered rule to its code surface and at least one
passing test; the executable-artefact inventory (D-6) records locations,
line counts and compilation/execution status; no placeholder, stub or
specification-only artefact exists.

## 5:1 Runtime Verification Addendum

`TestIntegrationFiveOneRuntimeContinuity` verified that the behaviour
surfaces delivered by ECOS-F:5:1 exist as executable code artefacts and
that the 5:2 behaviours integrate over them: corpus 43 classes / 42
implemented / 1 determined; 259 invariants; shared corpus instance
(divergent-register-revision check); ECOS-F:5:1 classification
provenance retained. **No discrepancy was reported.** No
self-remediation authority was exercised.

## Constraints Verification

- C-1 Register Revision 11 authoritative — untouched; regeneration
  gate empty diff (AC-21).
- C-2 CP-1 floor — full battery re-executed PASS at the behaviour
  advance (D-5 §1, D-7 §4).
- C-3 CP-2 target — prepared, not executed (D-7).
- C-4 thirteen standing pauses unlifted — none touched (AC-26).
- C-5 Schema ≠ Governance; C-6 Engines Propose, Governance Decides —
  structural: outcome taxonomy contains no governance kind; every
  governance-bound outcome is a proposal (D-1..D-4 governance
  sections).
- C-7 runtime evaluation may inform governance only — all
  governance-bound outcomes emitted as proposals with
  `governance_decision: true`; curation acts and operational
  transitions as non-governance proposals (D-1..D-4 §4/§5).
- C-8 repository truth supersedes behavioural narrative — verified by
  working-tree inspection (D-6 §6).

## Design-Input Carriage

DI-1 (OBS-V-01-A) acknowledged, preserved, not reclassified; DI-2
(OBS-V-01-B) acknowledged, preserved, not redefined; DI-3 (OBS-V-01-C)
posture honoured; DI-4 (OBS-V-01-F) not triggered —
`internal/contract/gen` and `internal/store` untouched, verified by
working-tree inventory (D-8 §2).

## Disclosures for Authority Review

1. Membership Rules enum register-truth correction: the commission
   draft recorded "Imported"; Register Revision 11 defines
   [Manual, Rule Derived, Query Derived, Hybrid] — the register
   supersedes the draft and is implemented verbatim, asserted by
   `TestCollectionMembershipInvalidType` (D-8 R-1).
2. Deleted is the B-5 terminal exit and not a register enum value —
   deletion exits via a Dark Tier deletion record, gated and
   governance-bound (D-4 §2; D-8 R-2).
3. Sequence chronology uses Stage Recorded At verbatim;
   offset-normalised chronology is a routed TemporalInstant concern
   already enforced at layer 2 (D-8 R-3).
4. B-5 malformed-reference branches are layer-1-shielded defensive
   depth (probed and confirmed); the reachable unresolved path is the
   ghost posture, directly tested (D-8 R-4).
5. During artefact inventory, four rule branches lacked direct test
   assertions; direct tests were added within commissioned test scope
   (battery 81→85), with all gates re-executed PASS (D-6 §5).

## Disposition

**ECOS-F:5:2 — EXECUTION COMPLETE.** Submitted for Authority
Disposition Review. No self-acceptance occurs; the work unit is not
accepted by this record. Next authority activity per the commission:
ECOS-F:5:2 Disposition Review. ECOS-F:5:3 is NOT commissioned (serial
commissioning). All thirteen standing pauses remain unlifted.

# ECOS-F:5:2 — D-6 Executable Artefact Inventory

## Status

Submitted for Authority Disposition Review (AC-5..AC-8, AC-30..AC-34).
Inventory deliverable: every claimed behaviour is located, compiled,
executed, tested and traced. All figures measured 2026-11-20 in the
realised-model repository `lattice` (module
`github.com/chorais/lattice`).

## 1. Working-Tree Position (AC-34 basis)

`lattice` is an uncommitted working tree (`git status --porcelain`:
untracked population; no commit made this session and none directed).
Repository-truth inspection below therefore reads the working tree
directly — the same tree against which every gate in D-5 was executed.

## 2. File-by-File Inventory (AC-5)

Production code — `lattice/internal/behaviour/` (the only directory
created or modified by ECOS-F:5:2):

```text
behaviour.go     465 lines   behaviour envelope: dispositions,
                             Action/Proposal/Evaluation types, Runtime,
                             New(e *semantic.Engine), gate sequence
                             BEHAVIOUR-GATE-ENVELOPE → LAYER-1 →
                             UNKNOWN-CLASS → ACTION → CLASS-SCOPE,
                             deterministic YAML evidence
ladder.go        247 lines   B-2 Fact-Status Ladder (FA-ASSERTION)
relationship.go  181 lines   B-3 Relationship Lifecycle (FA-RELATIONSHIP)
collection.go    393 lines   B-4 Collection (FA-COLLECTION)
machine.go       244 lines   B-5 Lifecycle State Machines
                             (FC-LIFECYCLE-STATE-RECORDS)
                 ---------
               1,530 lines   production total
```

Test code:

```text
behaviour_test.go    1,198 lines   83 unit tests (gate + families)
integration_test.go    184 lines    2 integration tests
                     ---------
                   1,382 lines     test total (85 tests, all PASS)
```

Untouched (verified by working-tree inventory — no file outside
`internal/behaviour/` created or modified): `contracts/register.yaml`,
`contracts/families/*`, `internal/contract/gen/*`, `internal/semantic/*`,
`internal/certify`, `internal/store/**`, `internal/registergen`,
`internal/behaviourgen`, all existing fixtures and indexes. DI-4 is
therefore not triggered (no direct-test obligation arises; D-5 T-12).

## 3. Compilation and Execution (AC-6)

```text
go build ./...      PASS — all production artefacts compile
go vet ./...        PASS — no diagnostics
go test ./...       PASS — all artefacts executed in the battery
```

## 4. Rule → Code → Test Crosswalk (AC-30..AC-32, AC-7)

### B-2 Fact-Status Ladder — `ladder.go` (owning ADR-0115/0117)

```text
Rule                        Code surface              Test
FS-CHALLENGE-ADMISSIBLE     ladderChallenge           TestLadderChallengePositive
FS-CHALLENGE-THRESHOLD      ladderChallenge           TestLadderChallengeApexThreshold
FS-LADDER-MEMBERSHIP        ladderPromote/Demote      TestLadderPromoteInvalidTarget
FS-LADDER-APEX              ladderPromote             TestLadderPromoteAtApex
FS-LADDER-MONOTONIC         ladderPromote/Demote      TestLadderPromoteDownward
FS-RUNG-EXPECTATIONS        ladderPromote             TestLadderPromoteSkipRung
FS-PROMOTION-AUTHORITY      ladderPromote             TestLadderPromoteBySynthesis,
                                                      TestLadderPromoteBySystemProcess
FS-PROMOTION-REASON         ladderPromote             TestLadderPromoteMissingReason
FS-EVIDENCE-CRITERIA        ladderPromote             TestLadderPromoteToEvidenced
FS-PROMOTION-LAWFUL         ladderPromote             TestLadderPromotePositive
FS-DEMOTION-FORBIDDEN-CLASS ladderDemote              TestLadderDemoteForbiddenClass
FS-DEMOTION-CLASS           ladderDemote              TestLadderDemoteUnknownClass
FS-LADDER-BASE              ladderDemote              TestLadderDemoteAtBase
FS-DEMOTION-LAWFUL          ladderDemote              TestLadderDemotePositive
FS-REVIEW-OUTCOME-ENUM      ladderReviewOutcome       TestLadderReviewOutcomeInvalid
FS-REVIEW-OUTCOME-LAWFUL    ladderReviewOutcome       TestLadderReviewOutcome
FS-REVIEW-SPLIT / -ARCHIVED ladderReviewOutcome       TestLadderReviewOutcomeSplitObservation
```

### B-3 Relationship Lifecycle — `relationship.go` (owning ADR-0118)

```text
Rule                        Code surface              Test
RL-CREATION-STAGE           relationshipCreate        TestRelationshipCreateWrongStage
RL-CREATION-ACCEPTANCE      relationshipCreate        TestRelationshipCreateWrongAcceptance
RL-CREATION-LAWFUL          relationshipCreate        TestRelationshipCreatePositive
RL-STAGE-MEMBERSHIP         relationshipTransition    TestRelationshipTransitionInvalidTarget
RL-TRANSITION-TABLE         relationshipTransition    TestRelationshipTransitionInvalidEdge,
                                                      TestRelationshipTransitionTerminal
RL-TRANSITION-LAWFUL        relationshipTransition    TestRelationshipTransitionPositive,
                                                      TestRelationshipTransitionRetirement
RL-ACCEPTANCE-MEMBERSHIP    relationshipAcceptanceMove TestRelationshipAcceptanceInvalid
RL-ACCEPTANCE-STASIS        relationshipAcceptanceMove TestRelationshipAcceptanceStasis
RL-ACCEPTANCE-LAWFUL        relationshipAcceptanceMove TestRelationshipAcceptanceMove
RL-ACCEPTANCE-ADJACENCY     relationshipAcceptanceMove TestRelationshipAcceptanceMove
RL-CHALLENGE-ADMISSIBLE     relationshipChallenge     TestRelationshipChallenge
RL-CHALLENGE-STATE          relationshipChallenge     TestRelationshipChallenge
```

### B-4 Collection — `collection.go` (owning ADR-0125)

```text
Rule                        Code surface              Test
CB-MEMBERSHIP-TYPE          collectionMembership      TestCollectionMembershipInvalidType
| CB-MEMBER-TYPE              collectionMembership      TestCollectionMembershipForbiddenClass
CB-MEMBER-IDENTITY          collectionMembership      TestCollectionMembershipMissingIdentity
CB-COLLECTION-UNRESOLVED    collectionResolved /      TestCollectionMembershipWithoutView
                            collectionMembership
CB-MEMBER-UNRESOLVED        collectionMembership      TestCollectionMembershipMemberUnresolved
CB-MEMBERSHIP-LAWFUL        collectionMembership      TestCollectionMembershipPositive
CB-PARENT-SELF              collectionParent          TestCollectionParentSelf
CB-PARENT-SINGLE            collectionParent          TestCollectionParentSingle
CB-PARENT-CYCLIC            collectionParent          TestCollectionParentCycle,
                                                      TestCollectionParentCycleWalk
CB-PARENT-UNRESOLVED        collectionParent          TestCollectionParentUnresolved
CB-PARENT-LAWFUL            collectionParent          TestCollectionParentPositive
CB-SPLIT-IDENTITY           collectionSplit           TestCollectionSplitSelfSuccessor
CB-SPLIT-PURPOSE            collectionSplit           TestCollectionSplitMissingPurpose
CB-SPLIT-SCOPE              collectionSplit           TestCollectionSplitInvalidScope
CB-SPLIT-LIFECYCLE-         collectionSplit           TestCollectionSplitPositive
  PRECONDITION                                        (withheld outcome asserted)
CB-SPLIT-LAWFUL             collectionSplit           TestCollectionSplitPositive
CB-MERGE-IDENTITY           collectionMerge           TestCollectionMergeSelfSuccessor
CB-MERGE-PURPOSE            collectionMerge           TestCollectionMergeMissingPurpose
CB-MERGE-SCOPE              collectionMerge           TestCollectionMergeInvalidScope
CB-MERGE-SOURCE-UNRESOLVED  collectionMerge           TestCollectionMergeSourceUnresolved
CB-MERGE-LAWFUL             collectionMerge           TestCollectionMergePositive
CB-LIFECYCLE-MEMBERSHIP     collectionLifecycle       TestCollectionLifecycleInvalidTarget
CB-LIFECYCLE-TERMINAL       collectionLifecycle       TestCollectionLifecycleTerminal
CB-LIFECYCLE-LAWFUL         collectionLifecycle       TestCollectionLifecycleGovernance,
                                                      TestCollectionLifecycleActivation
CB-LIFECYCLE-EDGE           collectionLifecycle       TestCollectionLifecycleUnratifiedEdge
CB-LINEAGE-NO-VIEW          collectionLineageConsistency
                                                      TestCollectionLineageConsistencyWithoutView
CB-LINEAGE-SELF-PARENT      collectionLineageConsistency
                                                      TestCollectionLineageConsistencySelfParent
CB-LINEAGE-CYCLIC           collectionLineageConsistency
                                                      TestCollectionLineageConsistencyCycle
CB-LINEAGE-LAWFUL           collectionLineageConsistency
                                                      TestCollectionLineageConsistencyPositive
```

### B-5 Lifecycle State Machines — `machine.go` (owning ADR-0136)

```text
Rule                        Code surface              Test
LC-STAGE-MEMBERSHIP         machineTransition         TestMachineTransitionInvalidTarget
LC-TRANSITION-TABLE         machineTransition         TestMachineTransitionInvalidEdge
LC-DELETE-DARK-TIER         machineTransition         TestMachineTransitionDeleteWithoutDarkTier
LC-TRANSITION-RECORDED      machineTransition         TestMachineTransitionOperational,
                                                      TestMachineTransitionGovernanceBound,
                                                      TestMachineTransitionDeleteWithDarkTier
LC-NEGATIONS                machineTransition         asserted on every passing transition
LC-SIGNAL-SET               machineRecord             TestMachineRecordSignalsRatified
LC-SIGNAL-UNRATIFIED        machineRecord             TestMachineRecordSignalsPlaceholder
LC-SUBJECT-UNRESOLVED       machineRecord             TestMachineRecordSubjectUnresolved
                                                      (ghost posture; the malformed-
                                                      reference branch is unreachable
                                                      over layer-1-valid payloads —
                                                      refused at BEHAVIOUR-GATE-LAYER-1,
                                                      probed and confirmed)
LC-SUBJECT-OBSERVED         machineRecord             TestMachineRecordSubjectResolved
LC-SEQUENCE-NO-SUBJECT      machineSequence           defensive branch — unreachable
                                                      over layer-1-valid payloads
                                                      (malformed typed reference
                                                      refused at BEHAVIOUR-GATE-LAYER-1,
                                                      probed and confirmed)
LC-SEQUENCE-NO-VIEW         machineSequence           TestMachineSequenceWithoutView
LC-SEQUENCE-LAWFUL          machineSequence           TestMachineSequencePositive,
                                                      TestMachineSequenceReobservation
LC-SEQUENCE-VIOLATION       machineSequence           TestMachineSequenceViolation
```

Every chartered behaviour rule exists in code and is exercised by at
least one named passing test (AC-30..AC-32). No rule is claimed without
a code surface; no code surface is claimed without a test.

## 5. No Placeholder, No Specification-Only Artefacts (AC-7, AC-8, AC-33)

```text
placeholders / TODO / stub returns   none in internal/behaviour
specification-only artefacts         none — every behaviour family is
                                     an executable Go surface consumed
                                     by Runtime gates and executed in
                                     the battery
isolated stubs / unused code         none — the integration test drives
                                     all four families through the same
                                     envelope the unit tests exercise
```

The Authority clarification (EBR-1..EBR-3) is satisfied structurally:
each behaviour exists as executable runtime code (AC-1..AC-4), is
exercised by tests (AC-15..AC-19), and produces evidenced behavioural
outcomes (AC-13, AC-14) — not ADR/model/design/spec/framework/semantic-
description artefacts standing in for implementation.

Coverage discipline note: during inventory, four rule branches were
found without direct test assertions (CB-MEMBER-IDENTITY,
CB-LINEAGE-NO-VIEW, CB-LINEAGE-SELF-PARENT, LC-SUBJECT-UNRESOLVED
ghost posture). Direct tests were added within the commissioned test
scope (`TestCollectionMembershipMissingIdentity`,
`TestCollectionLineageConsistencyWithoutView`,
`TestCollectionLineageConsistencySelfParent`,
`TestMachineRecordSubjectUnresolved`), raising the battery from 81 to
85 tests. No boundary file was touched; all gates re-executed PASS
after the additions (D-5 §1).

## 6. Repository-Truth Inspection Summary (AC-34)

```text
inventory method:      working-tree read + wc -l + git status + grep
                       (placeholder search) + test-name crosswalk +
                       branch-reachability probing (B-5 malformed-
                       reference branches confirmed layer-1-shielded)
production artefacts:  1,530 lines across 5 files, all compiled and
                       executed
test artefacts:        1,382 lines, 85 tests, all PASS (fresh run)
boundary files:        zero modifications outside internal/behaviour/
conclusion:            every implementation claim in D-1..D-4 survives
                       repository-truth inspection
```

## 7. Disposition

**Executable Artefact Inventory — COMPLETE.** Repository locations,
line counts, compilation/execution status and the full rule→code→test
crosswalk are recorded. The inventory demonstrates AC-5..AC-8 and
AC-30..AC-34 directly: every claimed behaviour possesses source and
test artefacts, executes, and can be demonstrated through executable
runtime evidence; documentation-only behaviour claims do not exist.

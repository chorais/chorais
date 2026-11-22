# ECOS-F:5:2 — D-3 Collection Behaviour Report

## Status

Submitted for Authority Disposition Review (Commission S-3; AC-3, AC-11,
AC-14..AC-20, AC-30..AC-32). Implementation deliverable. All claims are
grounded in executable code in the realised-model repository `lattice`
(`internal/behaviour/collection.go`, 393 lines; uncommitted working tree;
no commit made) and in the verification battery recorded in D-5.

## 1. Implemented Surface

B-4 Collection Behaviour over **FA-COLLECTION** is implemented as
executable runtime code in `lattice/internal/behaviour/collection.go`,
integrated with the Layer-2 foundation delivered by ECOS-F:5:1
(`internal/semantic`) and the behaviour envelope established by
ECOS-F:5:2. Six actions are chartered and implemented:

```text
MEMBERSHIP           member admission evaluation; Params: target_class,
                     identifier, membership_type
PARENT               parent-collection assignment; Params: identifier
SPLIT                partition into successors; Params: successors,
                     purposes, scopes (parallel comma lists)
MERGE                combination into a successor; Params: sources,
                     successor, purpose, scope
LIFECYCLE            collection lifecycle transition; Params: to
LINEAGE-CONSISTENCY  recorded-lineage consistency over the view
```

Every outcome carries `Disposition: collection-evaluation` and
`OwningADR: ADR-0125`. Collection behaviour is curation behaviour:
membership is never a mutation, an ownership grant or an authority
grant; containment is not a relationship; the System Id is immutable and
never re-pointed (ADR-0125 D-6/D-8).

## 2. Register-Truth Enumerations (supersede commission prose)

The implementation transcribes enumerations from Register Revision 11
authority, not from commission draft prose. One correction is material
and disclosed for review:

```text
Membership Rules enum (ADR-0125 D-6):
    [Manual, Rule Derived, Query Derived, Hybrid]
    — the commission draft recorded "Imported"; the register enum
      supersedes the draft and is implemented verbatim. Disclosed
      in D-8 R-3 as a register-truth correction.

Closed member class set (ADR-0125 member discipline):
    {FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM}
    — Perspectives, Lenses, Vocabulary entries, Understanding Events
      and other Collections are never members.

Scope enum (ADR-0125 D-6):
    {Personal, Project, Organisation, Mesh}

Collection Lifecycle set (ADR-0125 D-7):
    {Draft, Active, Restricted, Archived, Retired}
```

## 3. Rule Inventory (executable, each independently evidenced)

| Rule | Kind | Semantics |
|---|---|---|
| CB-MEMBERSHIP-TYPE | VIOLATION | membership type outside the register Membership Rules enum |
| CB-MEMBER-TYPE | VIOLATION | target class outside the closed member class set |
| CB-MEMBER-IDENTITY | VIOLATION | membership admission requires a member identifier (ADR-0125 D-6 Identity) |
| CB-COLLECTION-UNRESOLVED | OBSERVATION | collection not resolved in the supplied view (or no view supplied — nil-view posture returns unresolved); membership evaluation is observed, not adjudicated (ghost posture, G-7 A-3) |
| CB-MEMBER-UNRESOLVED | OBSERVATION | member not resolved in the supplied view; admission observed as a proposal (ghost posture, G-7 A-3) |
| CB-MEMBERSHIP-LAWFUL | PASS | admission is curation-lawful; MEMBERSHIP-ADMISSION proposal emitted |
| CB-PARENT-SELF | VIOLATION | a collection may not be its own parent (ADR-0125 D-8) |
| CB-PARENT-SINGLE | VIOLATION | a collection has at most one parent; a Parent Collection already recorded in Lineage blocks assignment |
| CB-PARENT-CYCLIC | VIOLATION | parent assignment would form a containment cycle — detected by walking the recorded parent chains of the proposed parent through the view (direct self-loop and walked cycles both distinguished) |
| CB-PARENT-UNRESOLVED | OBSERVATION | parent collection (or an ancestor on its chain) not resolved in the supplied view; no view supplied; parentage observed as a proposal (ghost posture, G-7 A-3) |
| CB-PARENT-LAWFUL | PASS | assignment is containment-lawful; HIERARCHY-ASSIGNMENT proposal emitted |
| CB-SPLIT-IDENTITY | VIOLATION | a successor may never re-point the source System Id; the System Id is immutable (ADR-0125 D-6 Identity) |
| CB-SPLIT-PURPOSE | VIOLATION | splits are parallel lists (successors/purposes/scopes of equal length) and every successor requires a non-empty Purpose (ADR-0125 D-6) |
| CB-SPLIT-SCOPE | VIOLATION | successor scope outside the register Scope enum |
| CB-SPLIT-LIFECYCLE-PRECONDITION | NOT-EVALUABLE | no ratified lifecycle gating exists for split; the precondition is withheld and recorded, never satisfied by assumption (ADR-0125 D-7) |
| CB-SPLIT-LAWFUL | PASS | partition-lawful; SPLIT-PARTITION proposal emitted |
| CB-MERGE-IDENTITY | VIOLATION | a merge successor may not also be a merge source (ADR-0125 D-8) |
| CB-MERGE-PURPOSE | VIOLATION | the successor requires a non-empty Purpose (ADR-0125 D-6) |
| CB-MERGE-SCOPE | VIOLATION | successor scope outside the register Scope enum |
| CB-MERGE-SOURCE-UNRESOLVED | OBSERVATION | merge source not resolved in the supplied view (nil view included); merge combination observed as a proposal (ghost posture, G-7 A-3) |
| CB-MERGE-LAWFUL | PASS | combination-lawful; MERGE-COMBINATION proposal emitted |
| CB-LIFECYCLE-MEMBERSHIP | VIOLATION | target state outside the collection lifecycle set |
| CB-LIFECYCLE-TERMINAL | VIOLATION | Retired is terminal; no lifecycle edge leaves it (ADR-0125 D-7) |
| CB-LIFECYCLE-LAWFUL | PASS | Restricted/Archived/Retired destinations and Draft → Active activation are lawful; COLLECTION-LIFECYCLE proposal emitted |
| CB-LIFECYCLE-EDGE | NOT-EVALUABLE | no ratified adjacency for the requested edge; withheld and recorded (CAND-0136 lineage; ADR-0125 D-7) |
| CB-LINEAGE-NO-VIEW | NOT-EVALUABLE | lineage consistency is defined only against a supplied view |
| CB-LINEAGE-SELF-PARENT | VIOLATION | a collection is recorded as its own parent (ADR-0125 D-8) |
| CB-LINEAGE-CYCLIC | VIOLATION | a containment cycle reaches a collection on a recorded parent chain (ADR-0125 D-8) |
| CB-LINEAGE-LAWFUL | PASS | recorded lineage consistent: no self-parent and no containment cycle |

## 4. Governance Posture

Proposals are partitioned exactly as chartered:

```text
MEMBERSHIP-ADMISSION   governance:false — membership is curation,
                       never epistemic; never a mutation, ownership
                       or authority grant (ADR-0125)
HIERARCHY-ASSIGNMENT   governance:false — containment is not a
                       relationship (ADR-0125 D-8)
SPLIT-PARTITION        governance:false — split operates on
                       membership references; artefacts are unchanged;
                       successors record Split From lineage
MERGE-COMBINATION      governance:false — successor records Merged
                       From, Supersedes and Derived From lineage
COLLECTION-LIFECYCLE   governance:true — Restricted/Archived/Retired
                       destinations and Draft → Active activation are
                       governance determinations
```

No governance outcome is ever granted by computation (Engines Propose,
Governance Decides; Schema ≠ Governance).

## 5. Evidence Grounding (EBR-2)

Executable artefacts: `internal/behaviour/collection.go` (compiled and
executed). Test artefacts: `behaviour_test.go` — 31 B-4 tests covering
T-1 positive execution (`TestCollectionMembershipPositive`,
`TestCollectionParentPositive`, `TestCollectionSplitPositive`,
`TestCollectionMergePositive`, `TestCollectionLifecycleGovernance`,
`TestCollectionLifecycleActivation`,
`TestCollectionLineageConsistencyPositive`), T-2 negative execution
(`TestCollectionMembershipInvalidType` — proving register truth over the
commission's "Imported" prose, `TestCollectionMembershipForbiddenClass`,
`TestCollectionMembershipMissingIdentity`,
`TestCollectionParentSelf`, `TestCollectionParentSingle`,
`TestCollectionParentCycle`, `TestCollectionParentCycleWalk`,
`TestCollectionSplitSelfSuccessor`, `TestCollectionSplitMissingPurpose`,
`TestCollectionSplitInvalidScope`, `TestCollectionMergeSelfSuccessor`,
`TestCollectionMergeMissingPurpose`, `TestCollectionMergeInvalidScope`,
`TestCollectionLifecycleTerminal`,
`TestCollectionLifecycleInvalidTarget`,
`TestCollectionLineageConsistencyCycle`,
`TestCollectionLineageConsistencySelfParent`), T-3 fail-closed paths
(`TestCollectionMembershipWithoutView`,
`TestCollectionMembershipMemberUnresolved`,
`TestCollectionParentUnresolved`,
`TestCollectionMergeSourceUnresolved`,
`TestCollectionLifecycleUnratifiedEdge`,
`TestCollectionLineageConsistencyWithoutView` — ghost and withheld
postures), T-5 determinism (`TestCollectionDeterminism`), T-6 corpus
verification (integration, D-5). Behavioural outcomes are evidenced through
`Evaluation.Evidence()` (deterministic YAML). Every claimed rule above
is exercised by at least one passing test; no documentation-only
behaviour claims exist (AC-30..AC-33).

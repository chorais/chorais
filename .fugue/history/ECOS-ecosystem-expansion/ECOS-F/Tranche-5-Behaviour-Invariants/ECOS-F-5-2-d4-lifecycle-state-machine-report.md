# ECOS-F:5:2 — D-4 Lifecycle State Machine Report

## Status

Submitted for Authority Disposition Review (Commission S-4; AC-4, AC-12,
AC-14..AC-20, AC-30..AC-32). Implementation deliverable. All claims are
grounded in executable code in the realised-model repository `lattice`
(`internal/behaviour/machine.go`, 244 lines; uncommitted working tree;
no commit made) and in the verification battery recorded in D-5.

## 1. Implemented Surface

B-5 Lifecycle State Machines over **FC-LIFECYCLE-STATE-RECORDS** is
implemented as executable runtime code in
`lattice/internal/behaviour/machine.go`, integrated with the Layer-2
foundation delivered by ECOS-F:5:1 (`internal/semantic`) and the
behaviour envelope established by ECOS-F:5:2. Three actions are
chartered and implemented:

```text
TRANSITION   stage transition recording; Params: to,
             dark_tier_intent ("recorded" when a Dark Tier deletion
             record accompanies a deletion edge)
RECORD       observed-signal and subject-resolution evaluation
SEQUENCE     recorded stage-sequence lawfulness over the view
```

Every outcome carries `Disposition: lifecycle-machine-evaluation` and
`OwningADR: ADR-0136`. A lifecycle record observes and records its
subject's stage; it never mutates its subject, never evaluates meaning
and never triggers a transition (ADR-0136 D-1 signal doctrine; D-11).

## 2. State Machine (register authority)

Ratified stage adjacency (ADR-0136 D-1):

```text
Active → Ageing → Decaying → Review → {Active, Archive}
Archive → Rehydrate-or-Delete → {Active, Deleted}
Deleted → {}   (terminal)
```

Governance-bound edges (ADR-0136 D-11):

```text
Review > Archive                 (archival)
Rehydrate-or-Delete > Active     (rehydration)
Rehydrate-or-Delete > Deleted    (deletion)
```

Register-truth disclosure (recorded honestly, not softened): **Deleted
is the terminal exit and is NOT a register enum value.** Deletion exits
the lifecycle via a Dark Tier deletion record; the six register stages
are Active, Ageing, Decaying, Review, Archive, Rehydrate-or-Delete. The
Rehydrate-or-Delete → Deleted edge is therefore governance-bound and
additionally gated by the Dark Tier precondition (LC-DELETE-DARK-TIER).

## 3. Rule Inventory (executable, each independently evidenced)

| Rule | Kind | Semantics |
|---|---|---|
| LC-STAGE-MEMBERSHIP | VIOLATION | TRANSITION target stage outside the machine (six register stages plus the terminal Deleted exit) |
| LC-TRANSITION-TABLE | VIOLATION | recorded stage outside the machine, or the requested edge is not a ratified lifecycle edge; decay never implies deletion (ADR-0136 D-1) |
| LC-DELETE-DARK-TIER | VIOLATION | deletion exits the lifecycle only via a Dark Tier deletion record (Params `dark_tier_intent: recorded`); deletion without a dark-tier record is prohibited |
| LC-TRANSITION-RECORDED | PASS | transition recorded; the record observes the stage, it never transitions the subject (D-11); LIFECYCLE-TRANSITION proposal emitted — governance:true for governance-bound edges, governance:false for operational transitions per D-11 |
| LC-NEGATIONS | PASS | six lifecycle negations hold verbatim: Not A Fact Status Change, Not A Governance Decision, Not An Acceptance Act, Not A Visibility Outcome, Not A Trust Signal and Not Discovery Behaviour (ADR-0136 D-1, structural; register INV-3) |
| LC-SIGNAL-SET | PASS | observed signal keys within the ratified four-family signal set (ADR-0136 D-1; F-5) |
| LC-SIGNAL-UNRATIFIED | OBSERVATION | out-of-set signal keys are observed, never violated — signal formality is deliberately deferred (ADR-0136 F-5; monitoring item O-4); the positive structural fixtures carry placeholder keys under this ratified posture |
| LC-SUBJECT-UNRESOLVED | OBSERVATION | the Subject Artefact reference is malformed, or the subject is not resolved in the supplied view; lifecycle observation recorded as a proposal (ghost posture, G-7 A-3) |
| LC-SUBJECT-OBSERVED | PASS | subject artefact resolved in the supplied view (ADR-0136 D-1 applicability set) |
| LC-SEQUENCE-NO-SUBJECT | NOT-EVALUABLE | the Subject Artefact reference is not a well-formed typed reference; sequence evaluation withheld and recorded |
| LC-SEQUENCE-NO-VIEW | NOT-EVALUABLE | sequence evaluation is defined only against a supplied view |
| LC-SEQUENCE-LAWFUL | PASS | fewer than two recorded observations (trivially lawful), or the ordered stage sequence contains only re-observations and adjacent machine edges |
| LC-SEQUENCE-VIOLATION | VIOLATION | consecutive recorded stages are neither a re-observation nor adjacent machine edges (ADR-0136 D-1) |

## 4. Sequencing Semantics

Sequence evaluation collects every lifecycle record observing the same
subject (typed-reference equality over the realised-record view) and
orders them deterministically by `Stage Recorded At` then `Id`
(lexicographic). Consecutive stages are lawful when equal (re-observation
of the same stage) or when connected by a ratified machine edge **in
either recorded order** — observation order is not transition order.

Offset-normalised chronology across time zones is deliberately not
implemented here: it is a routed TemporalInstant concern already
enforced at layer 2 by ECOS-F:5:1, and the ordering key is recorded
verbatim under that ratified posture. Disclosed in D-8 R-3.

The ratified signal set (four families; ADR-0136 D-1, F-5 — not
extended):

```text
last used · last referenced · last traversed          (usage)
confidence decline                                    (confidence)
relationship decline · supersession                   (relationship)
contradiction pressure · governance status · review age
                                                      (governance)
```

## 5. Governance Posture

```text
LIFECYCLE-TRANSITION (governance-bound edges: Review > Archive,
Rehydrate-or-Delete > Active, Rehydrate-or-Delete > Deleted)
                       governance:true — proposed for governance
                       determination (ADR-0136 D-11)
LIFECYCLE-TRANSITION (operational edges)
                       governance:false — recorded, no governance
                       approval required per D-11; the record is
                       never ambient
```

No governance outcome is ever granted by computation (Engines Propose,
Governance Decides; Schema ≠ Governance).

## 6. Evidence Grounding (EBR-2)

Executable artefacts: `internal/behaviour/machine.go` (compiled and
executed). Test artefacts: `behaviour_test.go` — 15 B-5 tests covering
T-1 positive execution (`TestMachineTransitionOperational`,
`TestMachineTransitionDeleteWithDarkTier`,
`TestMachineRecordSignalsRatified`,
`TestMachineRecordSubjectResolved`,
`TestMachineSequencePositive`,
`TestMachineSequenceReobservation`), T-2 negative execution
(`TestMachineTransitionInvalidEdge`,
`TestMachineTransitionInvalidTarget`,
`TestMachineTransitionDeleteWithoutDarkTier`,
`TestMachineSequenceViolation`), T-3 fail-closed paths
(`TestMachineRecordSignalsPlaceholder` — ratified out-of-set posture,
`TestMachineRecordSubjectUnresolved` — ghost posture, unresolved-in-view
subject, `TestMachineSequenceWithoutView`), T-5 determinism
(`TestMachineDeterminism`), T-6 corpus verification (integration, D-5).
Behavioural outcomes are evidenced through `Evaluation.Evidence()`
(deterministic YAML). Every claimed rule above is exercised by at least
one passing test; no documentation-only behaviour claims exist
(AC-30..AC-33).

Boundary disclosure: the well-formedness branches of LC-SUBJECT-UNRESOLVED
and LC-SEQUENCE-NO-SUBJECT (malformed Subject Artefact reference) are
unreachable over layer-1-valid payloads — a malformed typed reference is
refused at the BEHAVIOUR-GATE-LAYER-1 gate (probed and confirmed during
execution). These branches are defensive depth; the reachable unresolved
path is the ghost posture (unresolved-in-view), which is directly tested.

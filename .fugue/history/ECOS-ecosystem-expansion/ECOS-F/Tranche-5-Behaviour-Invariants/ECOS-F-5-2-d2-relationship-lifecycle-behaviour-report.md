# ECOS-F:5:2 — D-2 Relationship Lifecycle Behaviour Report

## Status

Submitted for Authority Disposition Review (Commission S-2; AC-2, AC-10,
AC-14..AC-20, AC-30..AC-32). Implementation deliverable. All claims are
grounded in executable code in the realised-model repository `lattice`
(`internal/behaviour/relationship.go`, 181 lines; uncommitted working
tree; no commit made) and in the verification battery recorded in D-5.

## 1. Implemented Surface

B-3 Relationship Lifecycle Behaviour over **FA-RELATIONSHIP** is
implemented as executable runtime code in
`lattice/internal/behaviour/relationship.go`, integrated with the
Layer-2 foundation delivered by ECOS-F:5:1 (`internal/semantic` corpus,
outcome taxonomy and realised-record view) and the behaviour envelope
established by ECOS-F:5:2. Five actions are chartered and implemented:

```text
CREATE            snapshot-as-creation admissibility
TRANSITION        lifecycle stage machine execution; Params: to
ACCEPTANCE-MOVE   acceptance ladder move; Params: to
CHALLENGE         challenge admissibility (never mutates state)
```

Every outcome carries `Disposition: relationship-evaluation` and
`OwningADR: ADR-0118`. Two distinct machines are evaluated and are never
conflated: the Lifecycle stage machine over the `Lifecycle` field and
the Relationship Acceptance State ladder over the
`Relationship Acceptance State` field.

## 2. The Two Machines (register authority)

Lifecycle stage adjacency (ADR-0118 D-8):

```text
Proposed  →  {Accepted}
Accepted  →  {Evolving, Retirement}
Evolving  →  {Decay, Retirement}
Decay     →  {Evolving, Retirement}
Retirement →  {}   (terminal — a state, never deletion)
```

Relationship Acceptance State ladder (register enum; six rungs):

```text
Proposed 0 < Supposed 1 < Accepted 2 < Evidenced 3 < Authorised 4 <
Incontrovertible 5
```

## 3. Rule Inventory (executable, each independently evidenced)

| Rule | Kind | Semantics |
|---|---|---|
| RL-CREATION-STAGE | VIOLATION | a relationship is created at the Proposed stage; any recorded stage other than Proposed violates snapshot-as-creation |
| RL-CREATION-ACCEPTANCE | VIOLATION | a relationship enters the model at acceptance state Proposed; any other recorded state violates snapshot-as-creation |
| RL-CREATION-LAWFUL | PASS | creation snapshot lawful: Lifecycle Proposed, Acceptance State Proposed |
| RL-STAGE-MEMBERSHIP | VIOLATION | TRANSITION target stage outside the closed lifecycle stage set |
| RL-TRANSITION-TABLE | VIOLATION | recorded stage outside the stage set, or the requested edge is not a ratified lifecycle edge |
| RL-TRANSITION-LAWFUL | PASS | the requested stage transition is a ratified lifecycle edge |
| RL-ACCEPTANCE-MEMBERSHIP | VIOLATION | ACCEPTANCE-MOVE target or recorded state outside the acceptance ladder |
| RL-ACCEPTANCE-STASIS | VIOLATION | an acceptance move to the recorded state is no move at all; governed evolution requires a state change |
| RL-ACCEPTANCE-LAWFUL | PASS | acceptance move proposed; the ladder is monotonic in intent and moves are governance acts |
| RL-ACCEPTANCE-ADJACENCY | NOT-EVALUABLE | no ratified rung-adjacency matrix exists for the acceptance ladder; rung-expectation discipline is deferred (CAND-0126) — recorded, never guessed |
| RL-CHALLENGE-ADMISSIBLE | PASS | challenge admissible; every relationship is open to review |
| RL-CHALLENGE-STATE | PASS | challenge never automatically changes relationship state; state changes pass through governed transitions only (ADR-0118 D-8) |

## 4. Governance Posture

Proposals are partitioned exactly as chartered:

```text
RELATIONSHIP-RETIREMENT    governance:true  (retirement is a state,
                           never deletion — governance determination)
RELATIONSHIP-TRANSITION    governance:true  (Proposed → Accepted — the
                           epistemic acceptance edge)
RELATIONSHIP-TRANSITION    governance:false (all other operational
                           stage edges — runtime transition proposals)
ACCEPTANCE-EVOLUTION       governance:true  (every acceptance move is an
                           epistemic governance act)
REVIEW-REQUIRED            governance:true  (challenge review outcome is
                           a governance determination)
```

No governance outcome is ever granted by computation (Engines Propose,
Governance Decides; Schema ≠ Governance).

## 5. Evidence Grounding (EBR-2)

Executable artefacts: `internal/behaviour/relationship.go` (compiled and
executed). Test artefacts: `behaviour_test.go` — 13 B-3 tests covering
T-1 positive execution (CREATE, TRANSITION, ACCEPTANCE-MOVE, CHALLENGE:
`TestRelationshipCreatePositive`, `TestRelationshipTransitionPositive`,
`TestRelationshipTransitionRetirement`, `TestRelationshipAcceptanceMove`,
`TestRelationshipChallenge`), T-2 negative execution (wrong creation
stage, wrong acceptance state, invalid edge, invalid target,
stasis move: `TestRelationshipCreateWrongStage`,
`TestRelationshipCreateWrongAcceptance`,
`TestRelationshipTransitionInvalidEdge`,
`TestRelationshipTransitionTerminal`,
`TestRelationshipTransitionInvalidTarget`,
`TestRelationshipAcceptanceStasis`,
`TestRelationshipAcceptanceInvalid`), T-5 determinism
(`TestRelationshipDeterminism`), T-6 corpus verification (integration,
D-5). Behavioural outcomes are evidenced through `Evaluation.Evidence()`
(deterministic YAML). Every claimed rule above is exercised by at least
one passing test; no documentation-only behaviour claims exist
(AC-30..AC-33).

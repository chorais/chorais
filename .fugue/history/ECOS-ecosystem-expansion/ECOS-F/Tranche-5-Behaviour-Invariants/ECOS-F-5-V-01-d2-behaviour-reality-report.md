# ECOS-F:5:V-01 D-2 — Behaviour Reality Report

Work unit ECOS-F:5:V-01. Deliverable D-2: adversarial challenge to the
assertion that B-1..B-7 and X-12 exist as executable runtime capability
(VV-2; AC-3). Status: Submitted for Authority Acceptance Determination
(no self-acceptance).

## 1. Challenged claim → executable reality

| Behaviour | Runtime artefact | Execution evidence |
|---|---|---|
| B-1 Layer-2 Invariant Engine | `internal/semantic/engine.go` (684 LOC) | engine tests PASS fresh; production CLI `cmd/semantic-matrix` executes the engine independently |
| B-2 Fact-Status Ladder | `internal/behaviour/ladder.go` | PROMOTE/DEMOTE/CHALLENGE/REVIEW-OUTCOME exercised (unit tests: 10/4/7/3 executions) |
| B-3 Relationship Lifecycle | `internal/behaviour/relationship.go` | CREATE/TRANSITION/ACCEPTANCE-MOVE/CHALLENGE exercised (3/12/4/7) |
| B-4 Collection Behaviour | `internal/behaviour/collection.go` | MEMBERSHIP/PARENT/SPLIT/MERGE/LIFECYCLE/LINEAGE-CONSISTENCY exercised (7/6/4/5/5/4) |
| B-5 Lifecycle State Machines | `internal/behaviour/machine.go` | TRANSITION/RECORD/SEQUENCE exercised (12/4/4) |
| B-6 Trust Evaluation | `internal/behaviour/trust.go` | ASSESS/INHERIT/BOUNDARY exercised (11/4/2) |
| B-7 Visibility Evaluation | `internal/behaviour/visibility.go` | ACCESS exercised (12 unit + 3 corpus) |
| X-12 Estate Consumption | `internal/behaviour/estate.go` | ESTATE-POLICY exercised (6 unit + 3 corpus) |

## 2. Adversarial dispatch-census (dead-behaviour challenge)

The behaviour runtime dispatches on `Action.Kind` through the `handlers`
table in `internal/behaviour/behaviour.go`: **23 action kinds across 6
chartered classes** (FA-ASSERTION 5, FA-RELATIONSHIP 4, FA-COLLECTION 7,
FC-LIFECYCLE-STATE-RECORDS 3, FB-TRUST-POSTURE-RECORD 3,
FE-HEALTH-RECORDS 1). Because handlers are reached by string dispatch,
name-level grep cannot prove reachability; the census therefore compared
the dispatch table against actual executions:

- corpus runtime-declared fixtures exercise 7 kinds (ACCESS ×3, ASSESS
  ×4, CHALLENGE ×8, ESTATE-POLICY ×3, INHERIT ×1, LINEAGE-CONSISTENCY
  ×1, RECORD ×2) through `TestBehaviourRuntimeFixtureGate`, which runs
  every declaration through the real `behaviour.Runtime`;
- unit tests directly exercise **all 23 dispatch kinds** via
  `Runtime.Evaluate` (kind census in D-5 §3), including the
  unsupported-action rejection probe (`TRANSMUTE` — an action absent
  from the dispatch table, correctly refused);
- **no dispatch-table handler is unreachable; no dead behaviour exists.**

## 3. Adversarial finding (recorded, not remediated)

**OBS-V01-A — production invocation surface.** A package-import census
shows the behaviour package's only non-own-package importer is
`internal/behaviourgen/runtime_gate_test.go` (a test). B-1 has a
production CLI (`cmd/semantic-matrix`); B-2..X-12 are currently executed
through unit tests and the corpus runtime gate, not through any
production binary — `cmd/lattice/main.go` remains the declared WP-03
placeholder. This is consistent with tranche scope (ECOS-F:5 implements
behaviours; production wiring of a consumer binary has never been in its
commission) and with the Executable-Behaviour Requirement as ratified
(code + tests + evidenced outcomes). It is recorded as a closure
observation with a successor-facing destination (see D-6), not a
defect against M-3 or CP-2.

## 4. Determination

B-1..B-7 and X-12 exist as executable runtime capability. The claim
**survives adversarial challenge**: repository truth (source + tests +
dispatch census) confirms every behaviour surface; one production-surface
observation is recorded without remediation.

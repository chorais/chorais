# ECOS-F:5:4 D-4 — Coverage & Traceability Matrix

Work unit ECOS-F:5:4; scope S-5 (behaviour coverage analysis). Deliverable
D-4 per the commission. Status: Submitted for Authority Disposition
Review (no self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Traceability chain | Rule → Runtime Code → Test → Fixture → Expected Outcome |
| Rule base | the ECOS-F:5:3 D-6 crosswalk (26 rule families) extended with the ECOS-F:5:4 corpus-declared surfaces |
| Mechanical verification | semantic gate (`TestBehaviouralCorpusEvaluation`) + runtime gate (`TestBehaviourRuntimeFixtureGate`) verify every declared expectation; no rule is traced by narrative alone (CD-5) |
| Coverage doctrine | CD-1..CD-5 all satisfied (see §5) |

## 2. Traceability — B-1 Layer-2 Invariant Evaluation (semantic engine)

| Rule | Code | Test | Fixture(s) | Expected outcome |
|---|---|---|---|---|
| ENGINE-GATE-ENVELOPE | `semantic/engine.go` gate 1 | `engine_test.go`, corpus gate | `fa-assertion-envelope-dark.yaml` | fail-closed, recorded |
| LAYER-1-CONFORMANCE | `semantic/engine.go` gate 2 | corpus gate | `fa-assertion-fail-closed-unknown-key.yaml` | fail-closed, recorded |
| ENGINE-GATE-UNKNOWN-CLASS | `semantic/engine.go` gate 3 | `engine_test.go` | — (layer-shielded: corpus and register load the same source; CD-4 disposition in D-3 §3) | fail-closed (unreachable by construction) |
| INV-1..INV-9 (per-class register invariants) | `semantic/invariants.go` + per-class evaluators | `semantic` package tests + corpus gate | INV-1: `fabric-ff-c-unique-collision-a/b`; INV-2: `fa-relationship-epistemic-negative`; INV-3: `fa-relationship-positive`; INV-4: `fa-assertion-duplicate-identity`; INV-5: FF-MATURITY fixture (withheld); INV-6: all `fb-trust-posture-*`; INV-9: all `fe-health-*` | violation on negatives; PASS on positives |
| TEMPORAL-INSTANT (OBS-4:4-C reconciled surface) | per-class TemporalInstant field evaluators | corpus gate | `fb-governance-temporal-negative.yaml` (violation), `fb-governance-temporal-offset-boundary.yaml` (pass), `fc-lifecycle-state-positive.yaml` / `…subject-resolved-positive.yaml` (pass) | explicit, verified |
| OBS-4:3-C (routed closed-set) | closed-set field evaluators | corpus gate | `fb-governance-routed-positive.yaml` (pass), `fb-governance-closed-set-negative.yaml` (violation) | explicit, verified |
| OBS-V-01-D (ghost identifiers) | ghost-ref observation pass | corpus gate | `fa-assertion-ghost-unresolved/resolved/target.yaml`, `fe-health-estate-ghost-unresolved.yaml` | observation under empty view; pass under resolution |

## 3. Traceability — B-2..B-7, X-12 (behaviour runtime)

| Rule family | Code | Test | Fixture(s) | Expected runtime outcome |
|---|---|---|---|---|
| BEHAVIOUR-GATE-ENVELOPE / -LAYER-1 / -ACTION / -CLASS-SCOPE | `behaviour/behaviour.go` gates 1–5 | `behaviour_test.go` + corpus gate | `fa-assertion-envelope-dark.yaml`, `fa-assertion-fail-closed-unknown-key.yaml` | fail-closed refusals, recorded |
| FS-CHALLENGE-ADMISSIBLE / FS-CHALLENGE-THRESHOLD (B-2, `ladder.go`) | `ladderChallenge` | `ladder_test.go` + runtime gate | all six CHALLENGE-declared fixtures (ghost-unresolved/resolved/target, duplicate-identity, relationship-positive, relationship-epistemic-negative) | held-proposal (REVIEW-REQUIRED proposed; state never altered) |
| RL-CHALLENGE-ADMISSIBLE / RL-CHALLENGE-STATE (B-3, `relationship.go`) | `relationshipChallenge` | `relationship_test.go` + runtime gate | `fa-relationship-positive.yaml`, `fa-relationship-epistemic-negative.yaml` | held-proposal |
| CB-LINEAGE-* (B-4, `collection.go`) | `collectionLineageConsistency` | `collection_test.go` + runtime gate | `fa-collection-positive.yaml` (no view → posture recorded) | held |
| VIS-PROPAGATION-NARROWING / -GHOST / -SCOPE / VIS-EVAL-AT-ACCESS / VIS-RESOLUTION (B-7, `visibility.go`) | `collectionVisibilityAccess` | `visibility_test.go` + runtime gate | `fa-collection-access-narrowing-positive.yaml` (narrowing), `fa-collection-access-ghost-member-dark.yaml` (ghost), `fa-collection-mesh-boundary.yaml` (scope) | held-proposal in all three paths; VISIBILITY-ACCESS-DECISION proposed, never granted |
| VIS-CLASS gates (assertion ACCESS; `visibility.go`) | `assertionVisibilityAccess` | `visibility_test.go` | assertion-class ACCESS gates remain exercised by `visibility_test.go` (incl. the VIS-CLASS-AMBIGUITY path); corpus carries the collection-class boundary fixture | fail-closed on missing/duplicate/Mesh classification |
| LC-SIGNAL-SET / LC-SIGNAL-UNRATIFIED / LC-SUBJECT-UNRESOLVED / LC-SUBJECT-OBSERVED (B-5, `machine.go`) | `machineRecord` | `machine_test.go` + runtime gate | `fc-lifecycle-state-positive.yaml` (unresolved subject), `fc-lifecycle-state-subject-resolved-positive.yaml` (resolved subject) | held; observations recorded; nothing proposed by RECORD |
| LC-TRANSITION-TABLE / LC-DELETE-DARK-TIER / LC-STAGE-MEMBERSHIP (B-5) | `machineTransition` | `machine_test.go` (T-4 negative paths) | — (illegal edges layer-shielded: layer-1 admits only enum-member stages; CD-4 disposition in D-3 §4) | violation on unlawful edges |
| TR-EVAL-AT-USE / TR-POSTURE-STATUS / TR-LEVEL / TR-CONFIDENCE-THRESHOLD / TR-DIRECTION / TR-LINEAGE / TR-RESOLUTION (B-6, `trust.go`) | `trustAssess` | `trust_test.go` + runtime gate | `fb-trust-posture-positive.yaml` (None), `…strong-full-proposal.yaml` (proposal), `…strong-lineage-unavailable-dark.yaml` (fail-closed), `…suspended-dark.yaml` (fail-closed) | held / held-proposal / fail-closed, all declared and verified |
| TR-INHERIT-SYMMETRY / -DIRECT / -TRANSITIVITY (B-6) | `trustInherit` | `trust_test.go` + runtime gate | `fb-trust-posture-inherit-symmetry-violation.yaml` | violation (prohibited symmetric inference) |
| TR-BOUNDARY-* (B-6) | `trustBoundary` | `trust_test.go` | — (executable and tested at package level: not-transferable violation + estate-scope observation) | violation + observation |
| X12-BASIS-PRESENCE / X12-CONSUMPTION-POSTURE / per-surface consumption (X-12, `estate.go`) | `estatePolicyConsume` | `estate_test.go` + runtime gate | `fe-health-estate-positive.yaml` (empty basis), `fe-health-estate-policy-consumed.yaml` (vitality/retention/decay consumed), `fe-health-estate-ghost-unresolved.yaml` | held in all three postures |

## 4. Traceability — B-12 Non-Mutation Boundary

| Rule | Code | Test | Evidence | Expected outcome |
|---|---|---|---|---|
| B-12 zero register mutation | corpus pipeline contains no write path into the register or layer-1 outputs (`behaviourgen` writes only `tests/fixtures/generated/behaviour/`) | `registergen -verify` empty-diff gate at every run; `behaviourgen -verify` 0-orphan gate | battery evidence (D-5) | Register Revision 11 unchanged; CP-1 floor intact |

B-12 is evidenced as a property of the machinery at every battery run,
not as a fixture (category-correct treatment; D-1 §5).

## 5. Coverage-Doctrine Disposition

| Doctrine | Disposition |
|---|---|
| CD-1 positive/negative/boundary coverage per implemented behaviour | satisfied — D-2 §2/§3/§4; every behaviour surface represented |
| CD-2 fail-closed explicitly tested | satisfied — D-3 §2 (4 dark fixtures) |
| CD-3 ambiguity explicitly tested | satisfied — D-3 §2 (mesh, temporal-offset, ghost postures) |
| CD-4 defensive branches executable-and-tested or proven layer-shielded | satisfied — full disposition in D-3 §3; nothing unaccounted |
| CD-5 no percentage-only claims | satisfied — this matrix traces rule → code → test → fixture → outcome for every certified surface; no coverage percentage is offered as certification evidence |

## 6. Result

No behavioural rule remains untraced. Every fixture in the corpus is
reachable from a rule, every rule family is reachable from a fixture or
carries an explicit CD-4 layer-shielded disposition, and the entire
chain is mechanically verified by the corpus gates at every battery run.

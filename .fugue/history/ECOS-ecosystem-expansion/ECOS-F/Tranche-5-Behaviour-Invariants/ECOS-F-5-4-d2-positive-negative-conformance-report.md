# ECOS-F:5:4 D-2 — Positive & Negative Conformance Report

Work unit ECOS-F:5:4; scope S-2 (positive conformance corpus) and S-3
(negative conformance corpus). Deliverable D-2 per the commission.
Status: Submitted for Authority Disposition Review (no self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Positive conformance | declared-headline fixtures whose semantic and runtime outcomes are held, violation-free, with expected outcomes observed |
| Negative conformance | declared-headline fixtures whose executions carry explicit, verified behavioural violations |
| Verification | `TestBehaviouralCorpusEvaluation` (semantic gate), `TestBehaviourRuntimeFixtureGate` (runtime gate) — both PASS over the full 29-fixture corpus |
| Discipline | expectations are fixture-declared and mechanically verified (RE-3 extended); no expectation is asserted by narrative |

## 2. Positive Conformance Corpus (S-2)

Positive-path fixtures demonstrating valid execution, expected outcomes
and valid evaluations. Every implemented capability carries at least one
positive fixture (AC-6):

| Capability | Positive fixture(s) | Verified positive outcome |
|---|---|---|
| B-1 invariant evaluation | all 29 fixtures under the semantic gate; per-class invariants INV-1..INV-9 evaluate PASS on positives | held, 0 violations, declared surface PASS |
| B-2 fact-status challenge | `fa-assertion-ghost-resolved/target/duplicate-identity`, `fa-relationship-positive` | FS-CHALLENGE-ADMISSIBLE PASS; REVIEW-REQUIRED proposal emitted |
| B-3 relationship lifecycle | `fa-relationship-positive.yaml` | INV-3 PASS; challenge proposes review without state change |
| B-4 collection | `fa-collection-positive.yaml`, `fa-collection-access-narrowing-positive.yaml` | LINEAGE-CONSISTENCY posture recorded; VIS-PROPAGATION-NARROWING PASS on resolved member |
| B-5 lifecycle | `fc-lifecycle-state-positive.yaml`, `fc-lifecycle-state-subject-resolved-positive.yaml` | TEMPORAL-INSTANT PASS; LC-SUBJECT-OBSERVED PASS on resolved subject |
| B-6 trust | `fb-trust-posture-positive.yaml` (None → no capability), `fb-trust-posture-strong-full-proposal.yaml` (Strong/Full → TRUST-USE-DECISION proposal) | TR-EVAL-AT-USE PASS; resolution recorded, never granted |
| B-7 visibility | `fa-collection-access-narrowing-positive.yaml` (resolved path), `fa-collection-mesh-boundary.yaml` (mesh-scoped access still evaluated) | VIS-EVAL-AT-ACCESS PASS; VISIBILITY-ACCESS-DECISION proposed |
| X-12 consumption | `fe-health-estate-positive.yaml` (empty basis lawful), `fe-health-estate-policy-consumed.yaml` (vitality/retention/decay consumed) | X12-BASIS-PRESENCE PASS; surfaces recorded as consumed inputs |

Positive controls deliberately include the "lawful absence" surfaces:
trust level None (no capability proposed), empty estate basis (no
policy, no obligation), no propagation path (scope observation only) —
absence of policy or posture is a completed evaluation, never an error.

## 3. Negative Conformance Corpus (S-3)

Negative-path fixtures demonstrating invalid inputs, invalid evaluations
and prohibited inferences; failures are explicit and verified (AC-7):

| Negative condition | Fixture | Verified negative outcome |
|---|---|---|
| Prohibited epistemic key (INV-2) | `fa-relationship-epistemic-negative.yaml` | semantic violation on the declared surface |
| Duplicate identity keys (INV-4) | `fa-assertion-duplicate-identity.yaml` | semantic violation (invisible to map decoding, detected at node level) |
| Composite-uniqueness collision (INV-1) | `fabric-ff-c-unique-collision-a/b.yaml` | both records receive the violation, order-independently |
| Non-member closed-set element (OBS-4:3-C) | `fb-governance-closed-set-negative.yaml` | semantic violation; layer-1 carriage unchanged |
| Ambiguously anchored time (TEMPORAL-INSTANT) | `fb-governance-temporal-negative.yaml` | semantic violation |
| Symmetric trust inference (ADR-0134 D-4) | `fb-trust-posture-inherit-symmetry-violation.yaml` | TR-INHERIT-SYMMETRY violation; evaluation held (prohibited inference, not refusal) |
| Layer-1 non-conformance feeding runtime | `fa-assertion-fail-closed-unknown-key.yaml` | runtime refuses evaluation (BEHAVIOUR-GATE-LAYER-1 fail-closed) |

Negative fixtures are held evaluations where the violation is the
expected behavioural outcome — the distinction between "the behaviour
detected a violation" and "the evaluation failed" is preserved by the
runtime-gate headline taxonomy (`violation` vs `fail-closed`).

## 4. Boundary Coverage (CD-1 third leg)

| Boundary condition | Fixture | Outcome |
|---|---|---|
| Maximum-offset instant (+14:00) | `fb-governance-temporal-offset-boundary.yaml` | TEMPORAL-INSTANT PASS — ambiguity, not distance, is the violation condition |
| Mesh-scoped collection access (ADR-0136 D-5 posture) | `fa-collection-mesh-boundary.yaml` | held-proposal — the mesh fail-closed gate is assertion-class discipline; collection access still evaluates and proposes |
| Unresolved propagation member (ghost) | `fa-collection-access-ghost-member-dark.yaml` | VIS-PROPAGATION-GHOST observation; never widens to rescue |
| Ghost typed reference (OBS-V-01-D) | `fa-assertion-ghost-unresolved.yaml`, `fe-health-estate-ghost-unresolved.yaml` | observations under empty view; proposals, never refusals, never corrections |

## 5. Result

Positive, negative and boundary conformance coverage exists for every
implemented behaviour surface; every declared headline in the corpus is
mechanically verified (semantic gate and runtime gate both PASS over all
29 fixtures). CD-1 (three-legged coverage) and CD-5 (no percentage
claims; traceability in D-4) satisfied.

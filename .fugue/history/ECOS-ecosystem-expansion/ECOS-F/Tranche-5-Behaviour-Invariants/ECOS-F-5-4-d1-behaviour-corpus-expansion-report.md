# ECOS-F:5:4 D-1 — Behaviour Corpus Expansion Report

Work unit ECOS-F:5:4 Behaviour Corpus Expansion & Conformance; scope S-1
(fixture expansion over B-1..B-7, B-12, X-12). Deliverable D-1 per the
commission. Status: Submitted for Authority Disposition Review (no
self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Corpus estate | `lattice/tests/fixtures/generated/behaviour/` (single index `index_gen.yaml`, IN-1) |
| Corpus size | 29 fixtures + 1 index (30 artefacts); was 12 fixtures at ECOS-F:5:1 close |
| Expansion | 17 new fixtures (S-2/S-3/S-4); 6 existing fixtures retrofitted with declared runtime surfaces |
| Runtime declarations | 22 of 29 fixtures carry `runtime_action` / `runtime_expected` (+ `runtime_params` where the action takes parameters) |
| Generator | `lattice/internal/behaviourgen/` — `generate.go` extended 483 → 725 lines; new `runtime_gate_test.go` (145 lines) |
| Discipline | GE-1..GE-4 preserved: mechanical, deterministic, add-only, no generator/store internals touched |

## 2. Corpus Expansion Mechanics (ECOS-F:5:0 D-5 strategy preserved)

The corpus remains declarative (`fixtureSpec` in `generate.go`): each
fixture is a mechanical, edit-driven mutation of its class's layer-1
positive fixture, rendered with provenance headers, verified by
empty-diff regeneration and 0-orphan bidirectional index agreement.
ECOS-F:5:4 extends the declaration schema, not the discipline:

- `fixtureSpec` gains `runtimeAction`, `runtimeParams`,
  `runtimeExpected` — the declared behaviour-runtime action exercised
  against the fixture, its deterministic parameters, and the declared
  runtime headline (`held`, `held-proposal`, `violation`, `fail-closed`).
- `indexEntry` gains the same fields (`runtime_action`,
  `runtime_params`, `runtime_expected`, all `omitempty`) so existing
  index entries render byte-identically and the corpus gate remains a
  pure function of declarations.
- The fixture provenance header carries
  `# runtime action: <KIND> · runtime expected: <headline>` when (and
  only when) a runtime surface is declared — no drift in headers of
  evaluation-only fixtures.
- `yaml.v3` map-key ordering keeps `runtime_params` deterministic.

Runtime expectations are fixture-declared, never executable assertions
(RE-3, extended to runtime surfaces): `TestBehaviourRuntimeFixtureGate`
mechanically verifies each declared headline against the executed
`Runtime.Evaluate` outcome.

## 3. Expanded Fixture Inventory (17 new)

| # | Fixture | Class | Semantic surface | Runtime action → headline | Path class |
|---|---|---|---|---|---|
| 1 | `fa-relationship-positive.yaml` | FA-RELATIONSHIP | INV-3 pass | CHALLENGE → held-proposal | S-2 positive control |
| 2 | `fb-trust-posture-positive.yaml` | FB-TRUST-POSTURE-RECORD | INV-6 pass | ASSESS → held | S-2 positive control |
| 3 | `fb-trust-posture-strong-full-proposal.yaml` | FB-TRUST-POSTURE-RECORD | INV-6 pass | ASSESS → held-proposal | S-2 proposal path |
| 4 | `fb-trust-posture-strong-lineage-unavailable-dark.yaml` | FB-TRUST-POSTURE-RECORD | INV-6 pass | ASSESS → fail-closed | S-4 dark path |
| 5 | `fb-trust-posture-suspended-dark.yaml` | FB-TRUST-POSTURE-RECORD | INV-6 pass | ASSESS → fail-closed | S-4 dark path |
| 6 | `fb-trust-posture-inherit-symmetry-violation.yaml` | FB-TRUST-POSTURE-RECORD | INV-6 pass | INHERIT → violation | S-3 negative |
| 7 | `fe-health-estate-positive.yaml` | FE-HEALTH-RECORDS | INV-9 pass | ESTATE-POLICY → held | S-2 positive control |
| 8 | `fe-health-estate-policy-consumed.yaml` | FE-HEALTH-RECORDS | INV-9 pass | ESTATE-POLICY → held | S-2 consumption |
| 9 | `fe-health-estate-ghost-unresolved.yaml` | FE-HEALTH-RECORDS | OBS-V-01-D observation | ESTATE-POLICY → held | S-4 ghost path |
| 10 | `fa-collection-positive.yaml` | FA-COLLECTION | none (no evaluated invariants) | LINEAGE-CONSISTENCY → held | S-2 positive control |
| 11 | `fa-collection-mesh-boundary.yaml` | FA-COLLECTION | none | ACCESS → held-proposal | S-4 boundary |
| 12 | `fa-collection-access-narrowing-positive.yaml` | FA-COLLECTION | none | ACCESS → held-proposal | S-2 propagation |
| 13 | `fa-collection-access-ghost-member-dark.yaml` | FA-COLLECTION | none | ACCESS → held-proposal | S-4 dark path |
| 14 | `fc-lifecycle-state-positive.yaml` | FC-LIFECYCLE-STATE-RECORDS | TEMPORAL-INSTANT pass | RECORD → held | S-2 positive control |
| 15 | `fc-lifecycle-state-subject-resolved-positive.yaml` | FC-LIFECYCLE-STATE-RECORDS | TEMPORAL-INSTANT pass | RECORD → held | S-2 resolution |
| 16 | `fb-governance-temporal-offset-boundary.yaml` | FB-GOVERNANCE-RECORDS | TEMPORAL-INSTANT pass | — (evaluation-only) | S-4 boundary |
| 17 | `fa-assertion-envelope-dark.yaml` | FA-ASSERTION | ENGINE-GATE-ENVELOPE fail-closed | CHALLENGE → fail-closed | S-4 dark path |

Six existing fixtures retrofitted with declared runtime surfaces:

| Fixture | Runtime action → headline | Rationale |
|---|---|---|
| `fa-assertion-duplicate-identity.yaml` | CHALLENGE → held-proposal | B-2 executes on a semantic-violation carrier |
| `fa-assertion-ghost-unresolved.yaml` | CHALLENGE → held-proposal | B-2 executes under the ghost posture |
| `fa-assertion-ghost-resolved.yaml` | CHALLENGE → held-proposal | B-2 executes under resolution |
| `fa-assertion-ghost-target.yaml` | CHALLENGE → held-proposal | the realised view target is itself challengeable |
| `fa-assertion-fail-closed-unknown-key.yaml` | CHALLENGE → fail-closed | runtime refuses layer-1-rejected records (BEHAVIOUR-GATE-LAYER-1) |
| `fa-relationship-epistemic-negative.yaml` | CHALLENGE → held-proposal | B-3 challenge is always admissible (ADR-0118 D-8) |

## 4. Behaviour-Surface Coverage Achieved (S-1 scope reconciliation)

| Commissioned behaviour | Corpus fixtures | Runtime action coverage |
|---|---|---|
| B-1 Layer-2 Invariant Evaluation | all 29 (semantic gate over every fixture) | engine gates exercised via `fa-assertion-fail-closed-unknown-key`, `fa-assertion-envelope-dark` |
| B-2 Fact-Status Ladder | 6 FA-ASSERTION fixtures | CHALLENGE (proposal, ghost and fail-closed postures) |
| B-3 Relationship Lifecycle | 2 FA-RELATIONSHIP fixtures | CHALLENGE positive + epistemic-negative carrier |
| B-4 Collection Behaviour | 4 FA-COLLECTION fixtures | LINEAGE-CONSISTENCY, ACCESS (scope, narrowing, ghost) |
| B-5 Lifecycle State Machines | 2 FC-LIFECYCLE-STATE-RECORDS fixtures | RECORD (unresolved and resolved subject postures) |
| B-6 Trust Behaviour | 5 FB-TRUST-POSTURE-RECORD fixtures | ASSESS (positive/proposal/two dark paths), INHERIT (symmetry violation) |
| B-7 Visibility Behaviour | 4 fixtures (3 collection ACCESS + assertion ACCESS gates) | ACCESS (mesh boundary, narrowing, ghost member) |
| B-12 Non-Mutation Boundary | evidence-based, not a fixture (see §5) | battery-gated |
| X-12 Consumption | 3 FE-HEALTH-RECORDS fixtures | ESTATE-POLICY (empty basis, consumed surfaces, ghost posture) |

Every behaviour-chartered class (FA-ASSERTION, FA-RELATIONSHIP,
FA-COLLECTION, FC-LIFECYCLE-STATE-RECORDS, FB-TRUST-POSTURE-RECORD,
FE-HEALTH-RECORDS) carries at least one runtime fixture; this is asserted
mechanically by `TestBehaviourRuntimeFixtureGate` (class-coverage
clause), not merely reported.

## 5. B-12 Treatment (non-mutation boundary)

B-12 (non-mutation) is evidenced through the zero-register-mutation
battery gates rather than a fixture: the corpus pipeline has no mutation
path into the register or layer-1 outputs; `registergen -verify` (empty
diff) and `behaviourgen -verify` (empty diff, 0 orphans) demonstrate that
this expansion mutated neither Register Revision 11 nor any layer-1
artefact. Declaring a "mutation fixture" would itself be a category
error — the boundary is a property of the machinery, and the machinery
proves it at every run.

## 6. Layer-1 and Layer-2 Boundary Posture

- Every new fixture is a mutation of a layer-1 positive fixture or the
  layer-1 positive itself; layer-1 posture of each fixture is declared
  (`l1_expected`) and mechanically verified
  (`TestLayer1PostureMatchesDeclaration`).
- No fixture asserts a governance outcome; runtime proposals are
  recorded as proposals (`held-proposal` headlines) and the
  `violation` headline is reserved for prohibited-inference detection
  (symmetric trust inheritance), never for governance refusal.
- Engine-gate refusals are exercised as recorded, never-silent
  fail-closed paths (S-4/CD-2), never as corrections.

## 7. Result

Corpus expansion complete: 29 fixtures, 22 runtime-declared, all six
behaviour-chartered classes exercised, 0 orphans, generation
deterministic, layer-1 byte-stability preserved (empty-diff gates PASS).
Ready for CP-2 execution (CP-2 C-3 evidence baseline established).

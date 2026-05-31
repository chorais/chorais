# ADR-0074: Runtime Loop v2

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b1.1-runtime-loop-v2-design.md | docs/design/diagrams/release-v1.0-path-b-b1.1-runtime-loop-v2.mmd | docs/audit/release-v1.0-path-b-sidas.md
Status: Proposed (Path B B1.1 Design)
Date: 2026-05-31

## Context

Path B is activated for runtime and compiler semantic evolution under the Path B Governance Charter and Path B Runtime Implementer Persona.

The current architecture defines lanes and contracts but does not yet define a formal Runtime Loop v2 semantic model with:

- deterministic phase transitions
- explicit persona enforcement entry points
- capability and provider routing semantics
- deterministic error propagation model
- replay and debug contract hooks
- initial distributed runtime semantic hooks

Without this ADR, future runtime tranches risk semantic drift across evaluator, runtime, routing, determinism, and replay surfaces.

## Decision

Adopt Runtime Loop v2 as the canonical runtime semantic model for Path B lane B1.

Runtime Loop v2 defines:

1. Deterministic phase-based execution state machine.
2. Mandatory persona enforcement gate prior to route planning and invocation.
3. Immutable capability and provider route-plan freeze per run.
4. Deterministic micro-batch execution and merge ordering.
5. Canonical structured error mapping and propagation envelope.
6. Determinism evidence emission (order vectors and digest chain).
7. Replay and debug envelopes sufficient for strict and validating replay.
8. Initial distributed hooks preserving semantic equivalence with local mode.

The normative specification is captured in the B1.1 tranche design document.

## Scope and Boundaries

In scope:

- runtime loop semantics
- persona enforcement semantics
- capability and provider routing semantics
- determinism enforcement semantics
- error propagation semantics
- replay and debug semantics
- distributed runtime hooks (initial semantic contract only)

Out of scope:

- implementation changes in chord or chorais runtime code for B1.1
- Path A surface modifications
- ecosystem integration expansion
- external network or cloud dependencies
- Path C integration surfaces

## Consequences

Positive:

- unified and auditable runtime semantics baseline for B1 and B2 dependency tranches
- explicit contract integration across scena, evaluator, runtime, provider, and capability boundaries
- stronger deterministic replayability and persona safety guarantees

Trade-offs:

- increased up-front rigor for route planning and replay metadata contracts
- additional SIDAS-B audit obligations and test matrix expansion

Risks:

- ambiguity in distributed hook semantics if not constrained by deterministic invariants
- future routing extensions may attempt non-deterministic heuristics

Mitigations:

- freeze invariants in B1.1 design and SIDAS-B expansion
- require ADR updates for any invariant relaxation
- enforce contract-gate tests before implementation tranches

## Alternatives Considered

1. Incremental runtime loop evolution without a formal v2 model.
- Rejected: high risk of semantic drift and weak contract traceability.

2. Implement runtime loop changes before design and audit expansion.
- Rejected: violates Path B governance requirement for design-first tranches.

3. Defer persona and determinism integration to later tranches.
- Rejected: persona safety and determinism are mandatory baseline constraints.

## Governance and Compliance Notes

- This ADR complies with the Path B Governance Charter scope and constraints.
- This ADR does not modify Path A locked surfaces.
- This ADR does not introduce ecosystem integrations or non-deterministic dependencies.
- Runtime Contract Suite surfaces remain binding and normative.

## Determinism Notes

Runtime Loop v2 determinism is defined by equivalence of:

- canonical input envelope
- canonical route plan
- deterministic policy version

resulting in equivalent:

- output envelope
- terminal state hash
- replay digest

Non-deterministic branching by wall-clock or unordered data iteration is forbidden at semantic level.

## SIDAS-B Integration Notes

SIDAS-B is expanded with B1.1 audit surfaces for:

- runtime loop v2
- persona enforcement v2
- routing v2
- determinism enforcement
- error propagation v2
- replay and debug v2

All future implementation tranches derived from this ADR must report against these expanded surfaces.

## Implementation Follow-on

B1.1 is design-only.

Implementation is deferred to subsequent Path B tranches (for example B1.2 and B1.3), which must preserve B1.1 invariants unless superseded by an approved ADR.

## B1.2 Implementation Notes

Status: Implemented for B1.2 Runtime Loop v2 (Implementation).

Implemented runtime modules:

- chorais/runtime/runtime_loop_v2.py
- chorais/runtime/persona_gate_v2.py
- chorais/runtime/routing_v2.py
- chorais/runtime/invocation_planner_v2.py
- chorais/runtime/invocation_executor_v2.py
- chorais/runtime/state_transition_v2.py
- chorais/runtime/sealing_v2.py
- chorais/runtime/distributed_hooks_v2.py

Implementation characteristics:

- deterministic run-id binding from canonicalized request plus determinism seed
- fail-closed persona validation and policy gating
- deterministic capability/provider routing with immutable route-plan signature
- deterministic dependency-based micro-batch planning
- stable invocation merge ordering
- deterministic state transition digest chain
- canonical result/replay/debug envelopes
- initial deterministic distributed hooks (partition, lease, commit, reconcile, replay collector)

Verification:

- B1.2 coverage added in tests/unit/test_runtime_loop_v2_b12.py
- tests cover semantic pathing, determinism equivalence, persona enforcement failures, routing failures, error propagation, replay/debug envelope completeness, and distributed hook determinism

Boundary compliance:

- no Path A lock surface modifications
- no scena/IR/evaluator/provider/capability module modifications
- no ecosystem integrations or network-bound dependencies

## B1.2.1 Fix-Forward Notes

Status: Implemented for B1.2.1 Runtime Loop v2 fix-forward micro-tranche.

Fix-forward scope delivered:

- replay-mode behavioral enforcement for STRICT_REPLAY and VALIDATING_REPLAY
- strict evaluator-runtime intake contract validation
- explicit degraded-route semantics with deterministic selection constraints
- error metadata completeness across all runtime loop v2 error families

Details:

- replay enforcement compares route-plan digest, transition digest chain, execution order vector, output digest, and final state hash against replay reference under STRICT_REPLAY
- validating replay compares semantic digest surfaces while allowing non-semantic debug variance
- intake validation enforces required contract fields and emits canonical deterministic intake error codes
- routing emits deterministic PRIMARY_ROUTE/DEGRADED_ROUTE outcomes and fails closed with NO_ROUTE semantics when no compliant route exists
- all runtime loop v2 errors include origin_phase, transition_id, route_id, and determinism_profile_id metadata keys

Verification additions:

- strict replay equivalence tests
- validating replay digest mismatch tests
- replay persona re-enforcement tests
- missing/malformed intake contract tests
- degraded route deterministic selection and policy rejection tests
- error metadata completeness and stability tests

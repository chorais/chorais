# B1.1 Runtime Loop v2 (Design)

Category: Tranches
Related: docs/governance/path-b-governance-charter.md | docs/personas/release-v1.0-path-b-runtime-implementer.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/diagrams/release-v1.0-path-b-b1.1-runtime-loop-v2.mmd | docs/adr/0074-runtime-loop-v2.md

Status: Design Complete (Prompt A style)
Lane: B1 - Runtime Semantics and Execution Engine
Date: 2026-05-31
Scope: runtime loop semantics, persona enforcement semantics, capability and provider invocation semantics, determinism, error propagation, replay and debug semantics, distributed runtime hooks

## 1. B1.1 Runtime Loop v2 Design Specification

### 1.1 Purpose

Runtime Loop v2 defines the canonical execution cycle from evaluator output to runtime completion.
The design enforces deterministic ordering, persona safety, capability and provider safety, contract compliance, and replayability.

### 1.2 Inputs and Outputs

Inputs:
- EffectiveIR execution unit with canonical metadata
- Runtime invocation context
- Persona context (active persona id, persona policy version)
- Capability registry snapshot reference
- Provider registry snapshot reference
- Determinism seed and ordering profile id

Outputs:
- Runtime result envelope with deterministic payload ordering
- Deterministic execution trace envelope
- Replay envelope (input hash, transition sequence, output hash)
- Structured error envelope on failure

### 1.3 Runtime Loop v2 Phases

1. Intake and canonicalization
- validate evaluator to runtime contract envelope
- normalize metadata keys and ordering
- bind deterministic run id

2. Persona enforcement gate
- verify persona exists and is active
- evaluate persona policy for requested action set
- fail closed on missing or invalid persona metadata

3. Routing resolution
- resolve capability route from capability contract
- resolve provider route from provider contract
- freeze route plan for run scope

4. Invocation planning
- create deterministic invocation queue
- assign stable sequence indexes
- attach routing and persona attestation metadata

5. Invocation execution
- execute queue according to ordering policy
- collect normalized outputs and usage metadata
- prohibit unordered merge semantics

6. Transition and accumulation
- apply deterministic state transition function
- update replay trace with transition records
- preserve metadata stability guarantees

7. Completion and sealing
- emit canonical result envelope
- emit replay and debug envelopes
- emit deterministic terminal state hash

### 1.4 State Machine

States:
- PREPARED
- PERSONA_GATED
- ROUTED
- PLANNED
- EXECUTING
- ACCUMULATING
- SEALED
- FAILED

Allowed transitions:
- PREPARED -> PERSONA_GATED
- PERSONA_GATED -> ROUTED
- ROUTED -> PLANNED
- PLANNED -> EXECUTING
- EXECUTING -> ACCUMULATING
- ACCUMULATING -> SEALED
- Any state -> FAILED

Forbidden transitions:
- backward transitions (for example EXECUTING -> ROUTED)
- SEALED -> any state
- FAILED -> non-replay continuation state

### 1.5 Initial Concurrency Model

- Runtime Loop v2 uses deterministic micro-batching with explicit barriers.
- Concurrency is allowed only within a batch with no causal dependencies.
- Batch membership is computed deterministically from EffectiveIR dependency graph and stable lexical tie-break rules.
- Batch completion order is deterministic by batch id.
- Within-batch result merge uses stable route-key then sequence-index ordering.

### 1.6 Initial Distributed Runtime Hooks

- Partition hook: deterministic partition key derivation from run id plus persona id plus route signature.
- Lease hook: deterministic worker lease metadata surface, no wall-clock driven arbitration in semantic contract.
- Commit hook: deterministic commit envelope with partition id, sequence watermark, and state hash.
- Reconcile hook: deterministic conflict resolution by canonical sequence and route signature, never by non-deterministic arrival time.

## 2. B1.1 Runtime Loop v2 Semantic Rules

R1. Runtime intake must reject envelopes missing mandatory contract metadata.

R2. Persona gate executes before route resolution and before any provider or capability invocation.

R3. Route resolution is side-effect free and produces an immutable route plan for the run.

R4. Invocation queue ordering must be deterministic and reproducible across repeated runs with equivalent inputs.

R5. Provider invocation may execute only through capability-authorized routes.

R6. Runtime state transitions are pure over prior state plus normalized invocation outputs plus deterministic context.

R7. Error surfaces must be structured and mapped to deterministic propagation classes.

R8. Replay and debug data must be sufficient to reconstruct phase, transition, and route decisions.

R9. Distributed hooks must preserve single-run semantic equivalence between local and distributed execution modes.

R10. Runtime Loop v2 must not introduce Path A surface mutation, ecosystem integration, or network-bound dependencies.

## 3. B1.1 Runtime Loop v2 Invariants

### 3.1 Ordering Invariants

- I-ORD-1: identical inputs produce identical phase order.
- I-ORD-2: invocation queues are stable under canonical tie-break rules.
- I-ORD-3: batch merge order is stable by route-key and sequence-index.

### 3.2 Determinism Invariants

- I-DET-1: deterministic run hash is a pure function of canonical input and normalized route plan.
- I-DET-2: output envelope ordering is deterministic and schema-stable.
- I-DET-3: replay reconstruction yields equivalent state hash.

### 3.3 Persona Enforcement Invariants

- I-PER-1: no invocation starts before persona gate pass.
- I-PER-2: persona denial always terminates run with persona enforcement error class.
- I-PER-3: persona metadata is immutable for run scope.

### 3.4 Capability and Provider Routing Invariants

- I-ROUTE-1: every provider route references an allowed capability route.
- I-ROUTE-2: unresolved routes fail closed.
- I-ROUTE-3: route plan is immutable once execution begins.

### 3.5 Error Propagation Invariants

- I-ERR-1: each failure maps to exactly one canonical error code family.
- I-ERR-2: propagation path includes origin phase and transition id.
- I-ERR-3: fail-stop errors prohibit partial seal outputs.

### 3.6 Replay and Debug Invariants

- I-REP-1: replay envelope captures all semantic decisions.
- I-REP-2: debug trace redaction never changes semantic replay result.
- I-REP-3: replay mode does not bypass persona or routing checks.

### 3.7 Distributed Runtime Invariants

- I-DIST-1: distributed execution preserves semantic equivalence with local mode.
- I-DIST-2: partition commit order is deterministic by canonical watermark ordering.
- I-DIST-3: reconciliation is deterministic and idempotent.

## 4. Contract Integration Section

Runtime Loop v2 integrates and enforces the Runtime Contract Suite interfaces as normative constraints.

### 4.1 Scena to Evaluator Contract

- Runtime assumes evaluator has validated scena-origin metadata completeness and semantic validity.
- Runtime rejects evaluator envelopes that omit required scena lineage metadata fields required by replay.

### 4.2 Evaluator to Runtime Contract

- Required fields: execution intent, persona context, determinism profile, route candidates, invocation budget, replay mode.
- Runtime canonicalizes this envelope before state PREPARED transition.

### 4.3 Runtime to Provider Contract

- Runtime emits provider invocation envelopes with canonical capability attestation and deterministic sequence metadata.
- Provider responses are normalized before transition accumulation.

### 4.4 Runtime to Capability Contract

- Capability resolution occurs before provider binding.
- Capability policy compliance is recorded as attestation metadata in each invocation record.

### 4.5 Persona Enforcement Contract

- Persona contract is evaluated at phase gate and at route-plan finalization.
- Any conflict between capability route and persona policy is denial, not downgrade.

### 4.6 Determinism Contract

- Determinism contract defines canonical ordering profile, metadata canonicalization profile, and replay hash profile.
- Runtime emits determinism evidence fields in final envelopes.

### 4.7 Error Handling Contract

- Runtime maps internal failures to canonical error classes.
- Contract requires deterministic propagation metadata (origin phase, transition id, route id).

### 4.8 Replay and Debug Contract

- Runtime produces replay envelope and debug trace envelope with explicit schema version.
- Replay contract requires sufficient event granularity to reproduce route and transition decisions.

## 5. Determinism Model

### 5.1 Determinism Inputs

- canonicalized EffectiveIR unit
- canonicalized evaluator-runtime envelope
- canonical route plan
- deterministic policy version id

### 5.2 Determinism Function

Deterministic behavior is defined as:

same(normalized_input, policy_version, route_plan) -> same(output_envelope, state_hash, replay_hash)

### 5.3 Determinism Controls

- stable lexical sorting for unordered maps
- deterministic tie-breakers for equal priority routes
- fixed schema version identifiers in replay and debug envelopes
- prohibition of clock-derived semantic branching

### 5.4 Determinism Evidence

- execution order vector
- state transition digest chain
- final state hash
- replay hash

## 6. Persona Enforcement Model

### 6.1 Enforcement Layers

Layer A: Intake persona validation
- persona id presence, status, contract version

Layer B: Route authorization
- capability eligibility and provider eligibility per persona policy

Layer C: Invocation guard
- deny invocation if attestation invalid or policy expired

### 6.2 Enforcement Outcomes

- ALLOW: execution proceeds
- DENY_HARD: run enters FAILED with persona enforcement error
- DENY_RECOVERABLE: optional policy-configured fallback route if explicitly allowed by contract

### 6.3 Safety Guarantees

- fail closed on unknown persona
- fail closed on missing persona metadata
- no implicit privilege escalation via fallback routing

## 7. Capability and Provider Routing Model

### 7.1 Routing Pipeline

1. capability candidate set derivation
2. persona and policy filtering
3. provider candidate binding per capability
4. deterministic ranking
5. immutable route-plan freeze

### 7.2 Ranking Inputs

- capability contract priority
- provider contract priority
- deterministic tie-break key

### 7.3 Routing Outcomes

- PRIMARY_ROUTE
- DEGRADED_ROUTE (only when contract-authorized)
- NO_ROUTE (hard failure)

### 7.4 Routing Safety

- provider route must be capability compatible
- no direct provider invocation bypassing capability contract
- fallback routes must preserve persona policy constraints

## 8. Error Propagation Model

### 8.1 Error Classes

- E-PERSONA-* : persona enforcement failures
- E-ROUTE-* : capability/provider routing failures
- E-PROVIDER-* : provider invocation failures
- E-DETERMINISM-* : determinism or canonicalization violations
- E-RUNTIME-* : state transition/runtime loop failures
- E-REPLAY-* : replay envelope and reconstruction failures

### 8.2 Propagation Rules

- each error carries origin phase, transition id, route id, determinism profile id
- errors propagate through canonical envelope only
- fatal classes fail-stop and prevent seal
- recoverable classes may trigger deterministic fallback where contract permits

### 8.3 Surface Guarantees

- no unstructured exceptions in runtime semantic boundary
- no error-class aliasing across contract families
- stable error codes across equivalent runs

## 9. Replay and Debug Model

### 9.1 Replay Envelope

Minimum fields:
- schema version
- run id
- persona attestation digest
- route-plan digest
- transition digest chain
- final state hash
- output digest

### 9.2 Debug Trace Envelope

Minimum fields:
- phase timeline
- route decisions
- invocation outcomes
- error propagation events
- distributed hook events (if enabled)

### 9.3 Replay Modes

- STRICT_REPLAY: enforce exact route and transition sequence
- VALIDATING_REPLAY: recompute and compare digests with tolerance only for non-semantic diagnostics fields

### 9.4 Replay Safety

- replay execution re-applies persona and routing enforcement checks
- replay cannot elevate privileges
- replay results must emit equivalence verdict against original determinism evidence

## 10. Distributed Runtime Hooks

### 10.1 Hook Set (Initial)

- Hook D1: partition assignment
- Hook D2: lease claim and renewal metadata
- Hook D3: deterministic checkpoint commit
- Hook D4: deterministic reconciliation
- Hook D5: distributed replay collector

### 10.2 Hook Contracts

- hooks are semantic extension points, not alternative semantic engines
- each hook emits deterministic metadata envelopes
- hooks cannot bypass persona, routing, or determinism contracts

### 10.3 Failure Semantics

- distributed hook failure maps to canonical runtime error classes
- reconciliation failures are replayable and audit visible

## 11. Diagrams (Mermaid)

See: docs/design/diagrams/release-v1.0-path-b-b1.1-runtime-loop-v2.mmd

Required diagrams included:
- runtime loop v2 flow diagram
- persona enforcement diagram
- routing diagram
- error propagation diagram
- replay and debug diagram

## 12. ADR

See full ADR text in docs/adr/0074-runtime-loop-v2.md

## 13. SIDAS-B Audit Expansion

SIDAS-B is expanded with B1.1-specific audit surfaces in docs/audit/release-v1.0-path-b-sidas.md.

Added areas:
- runtime loop v2 checks
- persona enforcement v2 checks
- routing v2 checks
- determinism enforcement checks
- error propagation v2 checks
- replay and debug v2 checks

## 14. Test Plan

### 14.1 Semantic Tests

- phase transition legality tests
- contract envelope completeness tests
- state machine terminal-state consistency tests

### 14.2 Determinism Tests

- repeated-run equivalence tests
- route tie-break determinism tests
- canonical metadata ordering tests
- replay digest stability tests

### 14.3 Persona Enforcement Tests

- missing persona metadata fail-closed tests
- persona denial propagation tests
- persona-policy route filtering tests

### 14.4 Routing Tests

- capability to provider route compatibility tests
- immutable route-plan tests
- deterministic degraded-route selection tests
- no-route hard-failure tests

### 14.5 Error Propagation Tests

- canonical error class mapping tests
- origin-phase tagging tests
- fail-stop seal-block tests
- deterministic fallback path tests

### 14.6 Replay and Debug Tests

- strict replay equivalence tests
- validating replay digest comparison tests
- debug trace completeness tests
- replay persona re-enforcement tests

### 14.7 Distributed Runtime Tests (Initial)

- partition assignment determinism tests
- checkpoint ordering determinism tests
- reconciliation idempotency tests
- distributed replay collector consistency tests

### 14.8 SIDAS-B Gate Alignment

All B1.1 test suites must map to SIDAS-B verdict categories and emit deterministic machine-readable reports.

## 15. Final Summary

B1.1 defines Runtime Loop v2 as a deterministic, persona-safe, capability-safe runtime execution model with explicit contract integration, formal invariants, replay and debug guarantees, and initial distributed hooks.

This tranche is design-only and introduces no implementation code changes.

## 16. B1.2 Implementation Notes

The following implementation modules were added under runtime scope to realize B1.1 semantics:

- chorais/runtime/runtime_loop_v2.py
- chorais/runtime/persona_gate_v2.py
- chorais/runtime/routing_v2.py
- chorais/runtime/invocation_planner_v2.py
- chorais/runtime/invocation_executor_v2.py
- chorais/runtime/state_transition_v2.py
- chorais/runtime/sealing_v2.py
- chorais/runtime/distributed_hooks_v2.py

Implementation alignment notes:

- state machine implemented as PREPARED -> PERSONA_GATED -> ROUTED -> PLANNED -> EXECUTING -> ACCUMULATING -> SEALED with fail-stop FAILED terminal path.
- deterministic run-id binding uses canonical request normalization plus determinism seed hashing.
- persona enforcement is fail-closed and blocks execution prior to routing.
- routing enforces capability-first/provider-second deterministic resolution and immutable route-plan freeze.
- invocation planning computes deterministic micro-batches from explicit dependency edges.
- invocation execution preserves stable merge ordering by route-key then sequence-index.
- transition engine is pure deterministic over prior state and normalized invocation outputs and emits transition digest chain.
- sealing emits canonical result/replay/debug envelopes and final state hash.
- distributed runtime hooks are implemented as deterministic semantic hooks only (partition, lease, commit, reconcile, replay collector).

Test coverage for B1.2 is captured in tests/unit/test_runtime_loop_v2_b12.py and maps directly to semantic, determinism, persona, routing, error propagation, replay/debug, and distributed hook surfaces.

## 17. B1.2.1 Fix-Forward Notes

This micro-tranche applies targeted corrections without adding new semantics.

Implemented corrections:

- Replay-mode semantics:
	- STRICT_REPLAY now enforces exact route-plan, transition digest chain, execution order vector, output digest, and final state hash equivalence against replay references.
	- VALIDATING_REPLAY now recomputes semantic digest surfaces and compares against replay references while allowing non-semantic debug-field differences.

- Intake contract strictness:
	- evaluator-runtime intake now validates required fields explicitly: execution_intent, persona_context, determinism_profile, route_candidates, invocation_budget, replay_mode.
	- failures emit deterministic canonical intake error classes.

- Degraded-route semantics:
	- explicit routing outcomes now include PRIMARY_ROUTE and DEGRADED_ROUTE, with NO_ROUTE represented by deterministic fail-closed routing error.
	- degraded routes require invocation-level allow_degraded_route and persona policy allow_degraded_routes.

- Error metadata completeness:
	- runtime loop v2 error metadata now always includes origin_phase, transition_id, route_id, and determinism_profile_id.

Additional B1.2.1 tests were added in tests/unit/test_runtime_loop_v2_b12.py for strict replay equivalence, validating replay digest mismatch, replay persona re-enforcement, intake strictness failures, degraded route behavior, and error metadata completeness/stability.

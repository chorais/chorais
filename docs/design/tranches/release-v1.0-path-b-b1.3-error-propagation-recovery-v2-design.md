# B1.3 Error Propagation and Recovery Semantics v2 (Design)

Category: Tranches
Related: docs/governance/path-b-governance-charter.md | docs/personas/release-v1.0-path-b-runtime-implementer.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/diagrams/release-v1.0-path-b-b1.3-error-propagation-recovery-v2.mmd | docs/adr/0075-error-propagation-and-recovery-v2.md

Status: Design Complete (Prompt A style)
Lane: B1 - Runtime Semantics and Execution Engine
Date: 2026-05-31
Scope: canonical runtime error classes, deterministic propagation, deterministic recovery, compensating actions, persona-safe and capability-safe handling, distributed and replay-safe error semantics

## 1. B1.3 Error Propagation and Recovery v2 Design Specification

### 1.1 Purpose

B1.3 defines the complete v2 error propagation and recovery semantics for Path B runtime execution.
The model ensures deterministic, contract-aligned, persona-safe, capability-safe, provider-safe, distributed-safe, and replay-safe error behavior.

### 1.2 Error Class Model v2

Canonical error families:

- E-PERSONA-* : persona validation, policy gate, and persona attestation failures
- E-ROUTE-* : capability/provider route resolution and route contract failures
- E-PROVIDER-* : provider invocation, schema, and envelope failures
- E-DETERMINISM-* : canonicalization, ordering, digest, and profile violations
- E-RUNTIME-* : runtime state machine, planning, transition, and sealing failures
- E-RECOVERY-* : deterministic fallback and compensating action failures
- E-REPLAY-* : replay equivalence, replay validation, and replay guard failures
- E-DIST-* : distributed partition, lease, commit, reconcile, and distributed replay failures

Error code requirements:

- codes are deterministic and stable across equivalent failures
- codes are family-prefixed and machine-parseable
- no aliasing across families for equivalent failure types

Schema-stable error envelope (minimum fields):

- code
- message
- origin_phase
- transition_id
- route_id
- determinism_profile_id
- severity
- recoverability_class
- metadata (deterministically ordered)

Recoverability classes:

- FAIL_STOP: must terminate current run
- RETRYABLE_DETERMINISTIC: may retry with deterministic schedule and same semantic inputs
- RECOVERABLE_FALLBACK: may execute deterministic fallback route when contract-authorized
- COMPENSATING_ACTION_REQUIRED: must execute deterministic compensating action chain before terminal verdict

### 1.3 Error Propagation Semantics

Deterministic propagation path:

1. detect error in origin phase
2. classify into canonical family and recoverability class
3. attach required deterministic tags
4. append to propagation chain in deterministic order
5. evaluate fail-stop vs recovery gate
6. emit terminal or recovered envelope

Tagging requirements:

- origin_phase tagging mandatory
- transition_id tagging mandatory (empty string allowed only when transition scope does not exist)
- route_id tagging mandatory (empty string allowed only when route scope does not exist)
- determinism_profile_id tagging mandatory

Propagation ordering invariants:

- errors are ordered by logical event order and deterministic tie-break key
- propagation chain order is stable for equivalent runs
- no out-of-band mutation of previously emitted error envelopes

### 1.4 Recovery Semantics

Recovery controls:

- deterministic fallback routing (contract-authorized only)
- deterministic retry schedule (if class is RETRYABLE_DETERMINISTIC)
- compensating action chain (for COMPENSATING_ACTION_REQUIRED)

Safety constraints:

- persona-safe recovery: no fallback or compensation may exceed persona policy
- capability-safe recovery: fallback route must remain capability-compatible
- provider-safe recovery: fallback provider must remain policy-allowed and contract-compatible
- distributed-safe recovery: partition and reconciliation recovery must preserve deterministic ordering
- replay-safe recovery: recovered run must reproduce equivalent semantic outcome under replay mode

Compensating action semantics:

- actions are deterministic and explicitly ordered
- actions are side-effect constrained and contract-declared
- compensation failure escalates to FAIL_STOP with E-RECOVERY-* class

## 2. Semantic Rules

R1. Every runtime error must map to one canonical family and one recoverability class.

R2. Every propagated error envelope must include origin_phase, transition_id, route_id, and determinism_profile_id.

R3. Fail-stop classes must terminate sealing and produce deterministic terminal error envelopes.

R4. Recoverable classes may execute recovery only when persona, capability, provider, and determinism contracts all permit.

R5. Deterministic fallback must not change persona policy scope or capability compatibility requirements.

R6. Retry logic must use deterministic schedules and must not branch on wall-clock semantics.

R7. Compensating actions must execute in deterministic order and emit deterministic compensation traces.

R8. Distributed errors must reconcile deterministically by canonical ordering and deterministic conflict rules.

R9. STRICT_REPLAY must enforce strict error equivalence for canonical error chain and deterministic tags.

R10. VALIDATING_REPLAY may tolerate non-semantic debug differences but must enforce semantic error equivalence.

R11. Replay mode must re-enforce persona and routing constraints before validating error equivalence.

R12. B1.3 must not introduce Path A mutations, external integrations, or nondeterministic dependencies.

## 3. Invariants

### 3.1 Propagation Invariants

- I-EP-1: equivalent failures yield equivalent canonical error codes.
- I-EP-2: propagation chain order is deterministic.
- I-EP-3: required tags are always present in propagated envelopes.

### 3.2 Recovery Invariants

- I-ER-1: recovery path selection is deterministic for equivalent inputs.
- I-ER-2: fallback routes are chosen only from contract-authorized deterministic sets.
- I-ER-3: compensation chain order is deterministic and immutable during execution.

### 3.3 Determinism Invariants

- I-DET-ERR-1: error metadata canonical ordering is stable.
- I-DET-ERR-2: deterministic profile id is preserved end-to-end in error propagation.
- I-DET-ERR-3: replay error equivalence verdict is deterministic for equivalent traces.

### 3.4 Persona Enforcement Invariants

- I-PER-ERR-1: recovery never bypasses persona gate decisions.
- I-PER-ERR-2: persona denial remains fail-stop unless explicit contract-authorized deterministic downgrade exists.
- I-PER-ERR-3: replay rechecks persona policy before equivalence verdict.

### 3.5 Routing Invariants

- I-ROUTE-ERR-1: route_id tagging is stable and deterministic.
- I-ROUTE-ERR-2: degraded recovery route must satisfy persona and capability constraints.
- I-ROUTE-ERR-3: unresolved recovery routes fail closed with E-ROUTE-* or E-RECOVERY-*.

### 3.6 Replay and Debug Invariants

- I-REP-ERR-1: STRICT_REPLAY enforces strict semantic error equivalence.
- I-REP-ERR-2: VALIDATING_REPLAY enforces semantic equivalence and tolerates only non-semantic debug variance.
- I-REP-ERR-3: replay error envelopes remain schema-stable and deterministic.

### 3.7 Distributed Runtime Invariants

- I-DIST-ERR-1: distributed error reconciliation is deterministic and idempotent.
- I-DIST-ERR-2: partition-safe propagation preserves canonical ordering.
- I-DIST-ERR-3: distributed replay error verdicts match local semantic verdicts for equivalent runs.

## 4. Contract Integration Section

### 4.1 Persona Enforcement Contract

- persona errors are canonicalized to E-PERSONA-* and remain fail-closed by default.
- recovery may not elevate persona privileges.

### 4.2 Routing Contract

- route failures are canonicalized to E-ROUTE-*.
- degraded recovery routes are permitted only under contract-authorized constraints.

### 4.3 Provider Contract

- provider failures are canonicalized to E-PROVIDER-*.
- provider fallback and retry remain deterministic and policy-constrained.

### 4.4 Determinism Contract

- deterministic profile ids and deterministic ordering must persist across error detection, propagation, recovery, and replay.

### 4.5 Error Handling Contract

- canonical envelope schema and required tags are mandatory.
- fail-stop vs recoverable behavior is contract-classified and deterministic.

### 4.6 Replay and Debug Contract

- replay enforces error equivalence according to mode.
- debug payloads cannot alter semantic equivalence outcomes.

## 5. Recovery Model

Recovery decision algorithm:

1. classify error family and recoverability class
2. verify persona, capability, provider, and routing contracts
3. if FAIL_STOP: terminate with canonical terminal envelope
4. if RECOVERABLE_FALLBACK: select deterministic fallback route and continue
5. if RETRYABLE_DETERMINISTIC: apply deterministic retry schedule
6. if COMPENSATING_ACTION_REQUIRED: execute deterministic compensation chain
7. emit recovery trace and terminal/recovered envelope

Recovery outputs:

- recovered success envelope
- recovered continuation envelope
- terminal error envelope
- compensation report envelope

## 6. Distributed Error Model

Distributed failure envelope fields:

- partition_id
- lease_id
- commit_id
- distributed_error_code
- canonical_error_envelope
- reconcile_priority
- reconcile_digest

Deterministic reconciliation:

- reconcile by canonical ordering key: sequence watermark, state hash, commit id
- tie-break deterministically by lexical commit id
- never reconcile by arrival time

Partition-safe propagation:

- errors are first canonicalized per partition
- cross-partition propagation uses deterministic merge ordering
- merged distributed error chain remains replayable and idempotent

Distributed replay semantics:

- distributed replay re-evaluates error equivalence by semantic chain, not transport timing
- distributed replay verdict must align with local equivalence for equivalent semantics

## 7. Replay Error Model

### 7.1 STRICT_REPLAY Error Equivalence

- canonical error code sequence must match exactly
- required deterministic tags must match exactly
- transition and route references must match exactly
- deterministic profile id must match exactly

### 7.2 VALIDATING_REPLAY Error Equivalence

- canonical error code sequence and required deterministic tags must match
- non-semantic debug fields may differ
- equivalence verdict must explicitly classify tolerated vs non-tolerated differences

### 7.3 Replay Persona and Routing Enforcement

- replay re-applies persona enforcement and routing constraints before equivalence checks
- replay cannot bypass denied persona/routing states

## 8. Diagrams (Mermaid)

See: docs/design/diagrams/release-v1.0-path-b-b1.3-error-propagation-recovery-v2.mmd

Included diagrams:

- error propagation flow
- recovery flow
- distributed error flow
- replay error flow

## 9. ADR (full text)

See: docs/adr/0075-error-propagation-and-recovery-v2.md

## 10. SIDAS-B Audit Expansion

SIDAS-B is expanded for B1.3 with dedicated surfaces for:

- error propagation
- recovery semantics
- distributed error semantics
- replay error semantics

## 11. Test Plan

### 11.1 Semantic Tests

- canonical error family classification tests
- propagation chain ordering tests
- recoverability class transition tests

### 11.2 Determinism Tests

- deterministic error code stability tests
- deterministic tag stability tests
- deterministic recovery path selection tests

### 11.3 Persona Enforcement Tests

- persona-denied recovery fail-closed tests
- replay persona re-enforcement tests
- persona-safe compensation tests

### 11.4 Routing Tests

- route-id tagging correctness tests
- deterministic fallback route selection tests
- unresolved fallback fail-closed tests

### 11.5 Recovery Tests

- retryable deterministic schedule tests
- compensating action ordering tests
- compensation failure escalation tests

### 11.6 Error Propagation Tests

- required tag completeness tests
- fail-stop propagation tests
- recoverable propagation tests

### 11.7 Replay and Debug Error Tests

- strict replay error equivalence tests
- validating replay semantic equivalence tests
- debug variance tolerance classification tests

### 11.8 Distributed Error Tests

- distributed envelope schema tests
- deterministic reconcile ordering tests
- partition-safe merge tests
- distributed replay equivalence tests

## 12. Final Summary

B1.3 defines the complete v2 error propagation and recovery semantic model for Runtime Loop v2, including canonical error classes, deterministic propagation and recovery behavior, compensating action semantics, distributed and replay-safe error handling, contract integration, invariants, audit surfaces, and a full test plan.

## 13. B1.3.1 Implementation Notes (Prompt B)

Implementation tranche: B1.3.1 Error Propagation and Recovery v2

Runtime module changes:

- added canonical error envelope helpers in `chorais/runtime/errors_v2.py`
- added deterministic recovery helpers in `chorais/runtime/recovery_v2.py`
- integrated canonical error propagation, deterministic recovery surfaces, compensating action tagging, distributed failure envelopes, and replay error equivalence checks in `chorais/runtime/runtime_loop_v2.py`
- integrated deterministic fallback execution semantics in `chorais/runtime/invocation_executor_v2.py`
- integrated distributed error reconcile/equivalence helpers in `chorais/runtime/distributed_hooks_v2.py`
- integrated deterministic failure sealing in `chorais/runtime/sealing_v2.py`
- enriched degraded/no-route recovery metadata in `chorais/runtime/routing_v2.py`

Validation status:

- `pytest tests/unit/test_runtime_loop_v2_b12.py -q` -> 18 passed
- `pytest tests/unit/test_runtime_errors_v2_b13.py -q` -> 10 passed

B1.3 remains the canonical design contract; B1.3.1 is the implementation tranche that realizes this design in Runtime Loop v2.

### 13.1 B1.3.1 Fix-Forward Notes (Micro-tranche)

Scope: targeted corrections only; no semantic expansion.

Applied corrections:

- moved determinism profile id validation into the intake contract gate (`_validate_intake_contract`) so validation is always reachable before phase progression
- removed unreachable validation branch from `_apply_persona_recovery_policy`
- normalized distributed error family prefix to canonical design prefix `E-DIST-*`

Fix-forward regression tests added:

- `test_intake_missing_determinism_profile_id_returns_deterministic_error`
- `test_distributed_error_family_prefix_is_canonical_e_dist`
- targeted fix-forward validation: `pytest tests/unit/test_runtime_loop_v2_b12.py tests/unit/test_runtime_errors_v2_b13.py -q` -> 30 passed

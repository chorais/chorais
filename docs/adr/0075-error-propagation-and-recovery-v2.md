# ADR-0075: Error Propagation and Recovery Semantics v2

Category: ADRs
Related: docs/design/tranches/release-v1.0-path-b-b1.3-error-propagation-recovery-v2-design.md | docs/design/diagrams/release-v1.0-path-b-b1.3-error-propagation-recovery-v2.mmd | docs/audit/release-v1.0-path-b-sidas.md
Status: Accepted (Path B B1.3 design implemented by B1.3.1)
Date: 2026-05-31

## Context

Runtime Loop v2 and B1.2/B1.2.1 introduced deterministic execution, routing, replay semantics, and fix-forward corrections.
However, complete and formally bounded error propagation and recovery semantics need a dedicated v2 design layer to prevent semantic drift in:

- canonical error class usage
- deterministic propagation and tagging
- deterministic recovery and compensation
- distributed error handling and reconciliation
- replay-safe error equivalence rules

Without this ADR, error handling behavior can diverge across runtime phases and distributed/replay contexts.

## Decision

Adopt Error Propagation and Recovery Semantics v2 as the canonical B1.3 semantic contract for Path B lane B1.

The model defines:

1. Canonical error class families with deterministic code stability.
2. Schema-stable error envelopes with required deterministic tags.
3. Deterministic propagation ordering and fail-stop/recoverable classification.
4. Deterministic recovery semantics (fallback, retry, compensating actions).
5. Persona-safe, capability-safe, and provider-safe recovery constraints.
6. Deterministic distributed error envelopes and reconciliation semantics.
7. Replay-safe error equivalence semantics for STRICT_REPLAY and VALIDATING_REPLAY.

## Scope and Boundaries

In scope:

- runtime error family model
- propagation tagging and ordering semantics
- recovery and compensating action semantics
- distributed runtime error semantics
- replay-safe error semantics
- SIDAS-B expansion and test-plan specification

Out of scope:

- implementation code changes for B1.3
- modifications outside runtime error semantics
- Path A locked surface changes
- ecosystem integrations and network-bound dependencies

## Consequences

Positive:

- stable and auditable error semantics across runtime, distributed, and replay modes
- reduced ambiguity for follow-on implementation tranches
- stronger determinism and contract compliance under failure conditions

Trade-offs:

- stricter envelope and tag requirements increase enforcement surface area
- larger audit/test matrix for recovery and replay error semantics

## Alternatives Considered

1. Continue with incremental error behavior changes without formal v2 model.
- Rejected: high drift risk and weak audit traceability.

2. Fold error semantics into runtime loop ADR only.
- Rejected: insufficient precision for recovery/distributed/replay failure semantics.

3. Delay full error semantics until distributed implementation tranche.
- Rejected: deterministic error handling is a prerequisite for distributed correctness.

## Governance and Compliance Notes

- This ADR remains fully within Path B runtime semantic authority.
- No Path A surfaces are modified.
- No ecosystem integrations are introduced.
- Runtime Contract Suite remains normative.

## Determinism Notes

Error determinism requires:

- stable canonical error code mapping
- stable required tag population
- stable propagation ordering
- stable recovery path selection
- stable replay error equivalence verdicts

## SIDAS-B Integration Notes

B1.3 expands SIDAS-B with audit surfaces for:

- error propagation semantics
- recovery semantics
- distributed error semantics
- replay error semantics

All B1.3-derived implementation tranches must report against these surfaces.

## Implementation Follow-on

B1.3 is design-only.

Implementation is deferred to a follow-on B1 error-handling implementation tranche, which must preserve B1.3 invariants unless superseded by approved ADR.

## Implementation Record (B1.3.1)

Status update: Accepted and Implemented for Path B Runtime Loop v2 via B1.3.1.

Implementation scope:

- canonical error envelope + classification helpers (`chorais/runtime/errors_v2.py`)
- deterministic recovery decision + fallback helpers (`chorais/runtime/recovery_v2.py`)
- runtime loop error propagation/recovery/distributed/replay integration (`chorais/runtime/runtime_loop_v2.py`)
- executor-level deterministic fallback application (`chorais/runtime/invocation_executor_v2.py`)
- deterministic failure sealing (`chorais/runtime/sealing_v2.py`)
- distributed error propagation/reconcile/equivalence helpers (`chorais/runtime/distributed_hooks_v2.py`)
- degraded/no-route recovery metadata stabilization (`chorais/runtime/routing_v2.py`)

Verification evidence:

- `pytest tests/unit/test_runtime_loop_v2_b12.py -q` -> 18 passed
- `pytest tests/unit/test_runtime_errors_v2_b13.py -q` -> 10 passed

Governance notes:

- Path A lock preserved
- no external integrations introduced
- deterministic and replay-safe error semantics enforced through canonical envelopes, deterministic digests, and replay equivalence checks

## Fix-Forward Record (B1.3.1)

Tranche type: micro-tranche targeted corrections (no new semantics).

Corrections applied:

- intake validation reachability:
	- moved `determinism_profile.profile_id` required validation into `_validate_intake_contract()` in `chorais/runtime/runtime_loop_v2.py`
	- removed unreachable post-return validation branch
	- preserved canonical deterministic intake error class `E-RUNTIME-INTAKE-MISSING-DETERMINISM-PROFILE`
- distributed family normalization:
	- normalized distributed error family prefix from `E-DISTRIBUTED-*` to canonical `E-DIST-*`
	- updated `chorais/runtime/errors_v2.py` and `chorais/runtime/distributed_hooks_v2.py`

Fix-forward regression coverage:

- `tests/unit/test_runtime_loop_v2_b12.py::test_intake_missing_determinism_profile_id_returns_deterministic_error`
- `tests/unit/test_runtime_errors_v2_b13.py::test_distributed_error_family_prefix_is_canonical_e_dist`

Fix-forward validation evidence:

- `pytest tests/unit/test_runtime_loop_v2_b12.py tests/unit/test_runtime_errors_v2_b13.py -q` -> 30 passed

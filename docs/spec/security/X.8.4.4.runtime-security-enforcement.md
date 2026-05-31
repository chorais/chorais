# X.8.4.4 Runtime Security Enforcement

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [Runtime Overview](../../runtime/overview.md)

## Scope

X.8.4.4 defines authoritative runtime enforcement of the security posture during:

- scena execution gating,
- evaluator invocation,
- envelope construction and sealing,
- replay validation.

This ticket does not redefine trust classification (X.8.4.1/X.8.4.2) or posture construction (X.8.4.3). It enforces those outputs at runtime.

## Enforcement Model

Canonical function:

- `enforce_security_posture(subject, metadata, context, posture)`

Implemented in:

- `chorais/execution/runtime_security_enforcement.py`

Inputs:

- `subject`: required providers/personas/pipes and routing intent.
- `metadata`: runtime metadata payload (bindings/federation/execution).
- `context`: runtime context payload.
- `posture`: runtime posture payload (security + trust domains).

Output:

- `RuntimeSecurityEnforcementResult(allowed, blocked, security_level, diagnostics)`

## Runtime Gating

The runtime blocks execution when enforcement reports `blocked=True`.

Integration points:

- `chorais/scena/execution_envelope.py`
  - Pre-evaluator enforcement during envelope construction.
  - Replay-time enforcement during `validate_replay_envelope(...)`.
- `chorais/execution/runtime_replay.py`
  - Metadata phase enforcement divergence (`security_posture_enforcement`).

## Evaluator Integration

Runtime evaluator metadata already carries posture and authoritative security posture model.

- `runtime_metadata.posture.security`
- `runtime_context.security_posture_hash`
- `metadata_extensions.authoritative_security_posture`

X.8.4.4 enforcement does not replace evaluator policy logic. It provides a deterministic runtime gate that evaluators cannot bypass.

## Scena and Binding Enforcement

Validated at runtime:

- allowed provider/persona/pipe lists,
- trust monotonicity (`loader >= provider >= persona >= pipe`),
- scena trust requirements against component/binding trust,
- federated trust and allowed node checks,
- non-empty canonical security provenance.

Violation result:

- BLOCK decision and deterministic diagnostics.

## Envelope and Sealing Enforcement

Security posture is integrated into envelope determinism via:

- `runtime_context.security_posture_hash`,
- sealing metadata field `security_posture_hash`,
- replay consistency checks in `validate_replay_envelope(...)`.

On mismatch or enforcement failure:

- envelope validation fails with BLOCK semantics.

## Replay Enforcement

Replay validates runtime security posture in two layers:

1. Envelope replay validation (`validate_replay_envelope`) enforces posture constraints.
2. Runtime replay metadata phase (`runtime_replay._phase_metadata`) records divergence if posture enforcement fails.

Replay divergence is authoritative and blocking.

## Determinism Guarantees

X.8.4.4 enforcement is deterministic by design:

- canonical trust normalization and scale mapping,
- deterministic required/allowed asset set handling,
- deterministic diagnostics sorting by `(code, severity, message)`,
- deterministic replay divergence payload construction.

## Diagnostics

The enforcement model emits deterministic diagnostics in `X844x` domain across:

- posture level violations,
- allowed asset violations,
- trust boundary mismatches,
- federated routing/trust violations,
- provenance completeness/canonicalization issues.

Severity model:

- `block` for forbidden runtime actions,
- `error` for invalid canonicalization,
- `warn` for guest posture,
- `info` for trusted acceptance.

## Non-Weakening Statement

X.8.4.4 adds runtime security gating and does not weaken:

- governance evaluator posture,
- precedence evaluator ordering constraints,
- federation boundary controls,
- compatibility contracts,
- replay sealing and deterministic envelope semantics.

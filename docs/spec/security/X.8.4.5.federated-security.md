# X.8.4.5 Federated Security Enforcement

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [Runtime Overview](../../runtime/overview.md)

## Scope

X.8.4.5 defines authoritative, deterministic federated security enforcement for:

- federated trust classification,
- federated provenance validation,
- federated routing policy enforcement,
- federated posture integration into runtime metadata/context,
- federated replay validation.

This ticket extends runtime security enforcement and replay validation surfaces without changing evaluator ordering or non-federated execution semantics.

## Federated Trust Model

Federated node trust is classified deterministically as one of:

- trusted
- guest
- untrusted
- unknown

Classification inputs:

- node identity (`federated_node` / `federated_context.node_id`),
- signature validity (`signature_valid` / `signature_verified`),
- trust authority (`trust_authority` / `signature_authority`),
- known/trusted authority sets,
- federated trust scale,
- federated provenance presence.

Classification behavior:

- trusted: valid signature, identity/provenance present, trusted authority or high trust scale.
- guest: valid signature, identity/provenance present, known non-trusted authority or guest trust scale.
- untrusted: invalid signature, disallowed authority/trust, or explicit trust failure.
- unknown: missing signature, missing identity, or missing provenance.

Authoritative enforcement mode:

- trusted -> ACCEPT (info)
- guest -> WARN
- untrusted -> BLOCK
- unknown -> FAIL_CLOSED (block)

## Federated Provenance Model

Federated provenance is validated before execution and replay acceptance.

Required properties:

- chain integrity (non-empty deterministic sequence),
- chain completeness for federated execution,
- canonical ordering/uniqueness,
- immutable replay reconstruction.

Violations:

- missing provenance -> BLOCK
- non-canonical provenance -> ERROR (with blocking semantics if combined with trust/routing failures)
- replay provenance divergence -> BLOCK

## Federated Routing Enforcement

Allowed routing policies:

- `local`
- `remote`
- `hybrid`

Routing rules:

1. If `federated=False`, `remote` or `hybrid` is blocked.
2. If `federated=True`, routing must be one of allowed policies.
3. Remote/hybrid routing requires allowed node membership.
4. Federated routing metadata/context mismatches are blocked.
5. Remote federated routing requires node identity.

Routing mismatch or invalid policy is authoritative BLOCK.

## Federated Posture Integration

Federated posture and security inputs are integrated into:

- runtime metadata (`runtime_metadata.federation`),
- runtime context (`runtime_context.federated_context`),
- runtime security posture enforcement decisions,
- envelope sealing consistency checks,
- replay metadata-phase consistency validation.

Determinism properties:

- same federated metadata/context -> same classification and diagnostics,
- same envelope inputs -> same sealing/replay outcome,
- no cache path bypasses federated validation.

## Runtime and Replay Integration Points

Runtime enforcement:

- `chorais/execution/runtime_security_enforcement.py`
  - canonical federated trust/routing/provenance enforcement in `enforce_security_posture(...)`

Replay enforcement:

- `chorais/execution/runtime_replay.py`
  - metadata-phase federated consistency checks
  - routing policy and context-match validation
  - federated provenance required for federated replay

Envelope replay validation:

- `chorais/scena/execution_envelope.py`
  - security enforcement is re-run during replay envelope validation

## Diagnostic Surface

Federated diagnostics are emitted deterministically in X845x domain for:

- trust classification outcomes,
- routing policy violations,
- metadata/context node/routing mismatches,
- provenance missing/canonicalization violations.

Severity model:

- BLOCK: untrusted/unknown trust, invalid routing, provenance missing, node mismatch.
- ERROR: invalid canonical metadata shape (forensic signal).
- WARN: guest trust classification.
- INFO: trusted trust classification.

## Non-Weakening Statement

X.8.4.5 adds federated hardening and does not weaken:

- governance posture,
- security posture,
- precedence ordering constraints,
- compatibility enforcement,
- replay sealing and deterministic envelope guarantees.

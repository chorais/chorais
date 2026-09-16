# Sutarti Security Boundary Audit

Date: 2026-06-02
Tranche: sutarti.security.boundary.audit
Scope: Sutarti <-> Chorais authority boundary, projection, envelopes, routing, provenance, identity, transport, and cross-instance leakage surfaces.

## Audit Method

- Full read-only sweep of Sutarti runtime, registry, projection, communication, distributed-service, cluster, telemetry, and substrate surfaces.
- Read-only sweep of Chorais local authority surfaces for identity, security, compatibility, provenance, and runtime registry authority.
- Adversarial review for bypasses, fallback leaks, metadata injection, and strict-mode suppression paths.
- Targeted remediation patches applied where boundary violations were confirmed.
- Targeted regression slice executed after remediation.

## Findings

### Critical

1. OPEN: Signatures are deterministic hashes without cryptographic key material (forgeable)
- Impact: Any actor can recompute claim_hash/signature for modified payloads; this weakens authenticity guarantees for distributed envelopes and projection claims.
- Evidence:
  - [sutarti/engine/communication/signer.py](sutarti/engine/communication/signer.py#L10)
  - [sutarti/engine/communication/signer.py](sutarti/engine/communication/signer.py#L17)
- Boundary risk: identity/sealing integrity, envelope integrity, wire-tapping/tamper resistance.
- Remediation plan:
  - Replace hash-as-signature with keyed signing (HMAC) or asymmetric signatures.
  - Introduce signer identity trust roots and key rotation policy.
  - Bind signer identity verification to trust store, not static signer_id strings.

### High

2. FIXED: Remote projection accepted unsigned/unsanitized claim metadata injection
- Impact: Untrusted remote claims could inject forged metadata and bypass projection integrity controls.
- Fix evidence:
  - [sutarti/engine/registry/registry_projection.py](sutarti/engine/registry/registry_projection.py#L70)
  - [sutarti/engine/registry/registry_projection.py](sutarti/engine/registry/registry_projection.py#L284)
  - [sutarti/engine/registry/registry_projection.py](sutarti/engine/registry/registry_projection.py#L302)
- Tests:
  - [tests/runtime_failure/test_sutarti_registry_projection_dark.py](tests/runtime_failure/test_sutarti_registry_projection_dark.py#L44)
  - [tests/runtime_failure/test_sutarti_registry_projection_dark.py](tests/runtime_failure/test_sutarti_registry_projection_dark.py#L66)

3. FIXED: Projection emitted Chorais-local contract payloads into distributed metadata
- Impact: Governance/security/identity/provenance payload leakage into distributed projection.
- Fix evidence:
  - [sutarti/engine/registry/registry_projection.py](sutarti/engine/registry/registry_projection.py#L270)
  - [sutarti/engine/registry/registry_projection.py](sutarti/engine/registry/registry_projection.py#L271)
- Test evidence:
  - [tests/unit/test_sutarti_registry_projection.py](tests/unit/test_sutarti_registry_projection.py#L73)

4. FIXED: Envelope adaptation recomputed and overwrote delegated Chorais hash/signature
- Impact: Delegated local identity/sealing authority could be overwritten in post-processing paths.
- Fix evidence:
  - [sutarti/engine/runtime/engine.py](sutarti/engine/runtime/engine.py#L1422)
  - [sutarti/scena/execution_adapter.py](sutarti/scena/execution_adapter.py#L545)

5. FIXED: Missing local authority family coverage for ingress/governor provider lanes
- Impact: delegation gaps for required provider family surfaces.
- Fix evidence:
  - [sutarti/engine/runtime/engine.py](sutarti/engine/runtime/engine.py#L975)
  - [sutarti/engine/runtime/engine.py](sutarti/engine/runtime/engine.py#L986)

6. OPEN (PARTIAL): Encryption enforcement currently uses metadata policy marker, not cryptographic transport security
- Impact: Metadata cannot disable policy marker, but true TLS/mTLS is not enforced by runtime transport implementation.
- Evidence:
  - [sutarti/engine/communication/transport.py](sutarti/engine/communication/transport.py#L45)
  - [sutarti/engine/distributed_service/service.py](sutarti/engine/distributed_service/service.py#L335)
- Remediation plan:
  - Add transport adapter contract requiring TLS/mTLS session state.
  - Bind envelope verification to authenticated transport channel identifiers.
  - Reject transport adapters that cannot prove channel encryption.

### Medium

7. FIXED: Replay freshness token reuse was not enforced on distributed ingress path
- Impact: replayed signed envelopes could be accepted repeatedly.
- Fix evidence:
  - [sutarti/engine/distributed_service/service.py](sutarti/engine/distributed_service/service.py#L37)
  - [sutarti/engine/distributed_service/service.py](sutarti/engine/distributed_service/service.py#L254)
- Test:
  - [tests/unit/test_sutarti_distributed_service_dark.py](tests/unit/test_sutarti_distributed_service_dark.py#L159)

8. FIXED: Delegation failure telemetry emitted raw error strings into public metadata
- Impact: potential leakage of sensitive internals in error channels.
- Fix evidence:
  - [sutarti/engine/telemetry/runtime.py](sutarti/engine/telemetry/runtime.py#L431)

9. OPEN: Correlation identifiers remain derivable/forgeable and are not cryptographic attestations
- Impact: spoofed correlation chains are possible across trust boundaries.
- Evidence:
  - [sutarti/engine/telemetry/correlation.py](sutarti/engine/telemetry/correlation.py#L71)
- Remediation plan:
  - Attach signed correlation attestations to envelopes.
  - Include nonce/session-bound entropy from authenticated transport context.

## Boundary Compliance Summary

- Chorais local authority delegation:
  - Improved and widened by including ingress/governor registry surfaces and preserving delegated identity hash precedence.
- Sutarti distributed boundary:
  - Hardened with signed projection claims, metadata-domain restrictions, and projection redaction.
- Strict/permissive behavior:
  - Strict fail-closed paths preserved.
  - Permissive paths still warn and proceed by design, with reduced leakage surfaces.

## Tests Added/Updated

- Projection enforcement and metadata leakage:
  - [tests/unit/test_sutarti_registry_projection.py](tests/unit/test_sutarti_registry_projection.py)
  - [tests/runtime_failure/test_sutarti_registry_projection_dark.py](tests/runtime_failure/test_sutarti_registry_projection_dark.py)
  - [tests/fastlane/test_sutarti_distributed_fastlane.py](tests/fastlane/test_sutarti_distributed_fastlane.py)
  - [tests/fastlane/test_sutarti_registry_projection_fastlane.py](tests/fastlane/test_sutarti_registry_projection_fastlane.py)
- Strict delegation regression alignment:
  - [tests/unit/test_sutarti_delegation_strict.py](tests/unit/test_sutarti_delegation_strict.py)
- Envelope integrity and encryption enforcement:
  - [tests/unit/test_sutarti_security_boundary_audit.py](tests/unit/test_sutarti_security_boundary_audit.py)
  - [tests/unit/test_sutarti_distributed_service_dark.py](tests/unit/test_sutarti_distributed_service_dark.py)
  - [tests/fastlane/test_sutarti_distributed_service_fastlane.py](tests/fastlane/test_sutarti_distributed_service_fastlane.py)
  - [tests/golden/test_sutarti_distributed_service_golden.py](tests/golden/test_sutarti_distributed_service_golden.py)
  - [tests/unit/test_sutarti_integration_dark.py](tests/unit/test_sutarti_integration_dark.py)
  - [tests/golden/test_sutarti_integration_golden.py](tests/golden/test_sutarti_integration_golden.py)

## Validation

Command:
- pytest -q tests/unit/test_sutarti_registry_projection.py tests/runtime_failure/test_sutarti_registry_projection_dark.py tests/fastlane/test_sutarti_distributed_fastlane.py tests/fastlane/test_sutarti_registry_projection_fastlane.py tests/unit/test_sutarti_delegation_strict.py tests/fastlane/test_sutarti_distributed_service_fastlane.py tests/unit/test_sutarti_distributed_service_dark.py tests/golden/test_sutarti_distributed_service_golden.py tests/unit/test_sutarti_integration_dark.py tests/golden/test_sutarti_integration_golden.py

Result:
- 42 passed, 6 warnings, 0 failed

Warnings were expected permissive-mode delegation warnings in fallback paths.

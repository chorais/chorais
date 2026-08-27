# Sutarti Security Boundary

## Boundary Contract

Local authority remains in Chorais for:

- governance
- security
- identity
- replay sealing
- compatibility
- provenance
- hashing and signature truth for delegated identity
- local execution authority

Distributed authority remains in Sutarti for:

- routing orchestration
- privacy/export projection enforcement
- distributed projection and redaction
- distributed envelope orchestration
- failover and retry orchestration
- cross-instance transport policy

## Enforced Invariants

1. Delegation semantics
- Strict mode fails closed on delegation failures.
- Permissive mode emits diagnostics and warnings and cannot project private/non-export entries.

2. Projection safety
- Cross-instance projection accepts only public + exported claims.
- Remote projection claims must include deterministic claim_hash, keyed signature, and signer_id.
- Remote projection claims are rejected if metadata contains Chorais-local domains.
- Distributed projection output redacts raw Chorais governance/security/identity/provenance payloads.

3. Envelope integrity
- chorais_identity and chorais_identity_hash must match when present.
- Envelope adaptation preserves Chorais hash precedence.
- Replay freshness tokens are enforced on distributed ingress.
- Correlation signatures are required for signature-required envelopes and are verified as part of envelope validation.

4. Transport safety
- Remote transport requires TLS/mTLS metadata plus cryptographic transport attestation.
- Distributed service rejects remote envelopes missing TLS/mTLS attestation or missing correlation signature.

5. Registry family coverage
- Delegated local authority includes execution, provider, and infrastructure families, including ingress and governor provider surfaces.

## Evidence Surfaces

Primary enforcement locations:

- sutarti/engine/registry/registry_projection.py
- sutarti/engine/runtime/engine.py
- sutarti/scena/execution_adapter.py
- sutarti/engine/communication/signer.py
- sutarti/engine/communication/transport.py
- sutarti/engine/distributed_service/service.py
- sutarti/engine/telemetry/runtime.py

## Security Notes

- Distributed metadata is intentionally limited to distributed projection and integrity markers.
- Raw Chorais contracts are not emitted by projection surfaces.
- Replay token reuse is rejected at distributed ingress verification.

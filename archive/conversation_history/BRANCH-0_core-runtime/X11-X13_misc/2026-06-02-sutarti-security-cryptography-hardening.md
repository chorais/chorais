# Sutarti Security Cryptography Hardening Session Log

## Intake
- Ticket: `sutarti.security.cryptography.hardening`
- Objective: replace hash-as-signature and marker-only transport checks with cryptographic primitives while preserving strict Chorais delegation boundaries.
- Scope implemented in this session: communication signer/verifier crypto signing path, transport attestation enforcement, distributed-service remote policy updates, registry projection claim signature verification, and affected test updates.

## Status
- State: Completed (targeted tranche patch wave).
- Result: keyed signatures and verification are active for communication envelopes and registry projection claims; remote transport now requires cryptographic attestation and TLS/mTLS metadata.

## Progress
- Added `CommunicationKeyManager` for keyed HMAC signatures with deterministic canonical payload signing and encoded detached signatures.
- Replaced envelope `signature = claim_hash` behavior with detached keyed signatures bound to:
  - canonical claim hash,
  - signer identity,
  - cryptographic freshness tokens,
  - correlation payloads (when present).
- Added cryptographic replay protection token generation/verification and replay set enforcement.
- Added and enforced remote transport attestation with signed channel/TLS/mTLS/peer identity binding.
- Updated distributed service remote policy to require transport TLS/mTLS attestation metadata.
- Updated registry projection integrity verification to require `signer_id` and keyed claim signature validation.
- Updated impacted tests to use `sign_claim(...)` and to validate attestation tamper fail-closed behavior.

## Test Delta
- Validation command:
  - `PYTHONPATH=. pytest -q tests/unit/test_sutarti_communication_dark.py tests/fastlane/test_sutarti_communication_fastlane.py tests/golden/test_sutarti_communication_golden.py tests/unit/test_sutarti_distributed_service_dark.py tests/fastlane/test_sutarti_distributed_service_fastlane.py tests/golden/test_sutarti_distributed_service_golden.py tests/unit/test_sutarti_registry_projection.py tests/fastlane/test_sutarti_registry_projection_fastlane.py tests/runtime_failure/test_sutarti_registry_projection_dark.py tests/unit/test_sutarti_delegation_strict.py tests/fastlane/test_sutarti_distributed_fastlane.py tests/unit/test_sutarti_security_boundary_audit.py`
- Result:
  - `47 passed, 2 warnings, 0 failed`
  - Warnings are expected permissive governance-delegation fallbacks in fastlane registry projection tests.

## Wave 2 Update
- Scope: broader cryptographic propagation into sync/registry message integrity contracts beyond projection claims.

### Implemented
- `SyncMessage` now emits and verifies cryptographic detached signatures with signer identity binding:
  - Added `signer_id` field.
  - Replaced `signature = claim_hash` with keyed signature over a deterministic signature payload.
  - `verify_integrity()` now requires valid encoded signature + signer_id and fail-closes on decode/verification mismatch.
- Registry sync payload integrity now uses cryptographic verification in `RegistrySyncAdapter`:
  - Requires `claim_hash`, `signature`, and `signer_id`.
  - Verifies canonical hash and detached signature over `registry_sync` scoped payload.
- Registry entry contract `validate_hash_and_signature()` now supports cryptographic signature verification for signature-required contexts with signer identity binding.
- `RegistryHubRuntime.sync()` now routes canonical sync messages through `RegistrySyncAdapter` (preserving projection sync for projection-style payloads).

### Tests Added/Updated
- Added sync dark-path assertion for missing signer identity:
  - `tests/unit/test_sutarti_sync_dark.py::test_dark_missing_signer_id_rejected_with_deterministic_envelope`

### Validation
- Command:
  - `PYTHONPATH=. pytest -q tests/unit/test_sutarti_sync_dark.py tests/fastlane/test_sutarti_sync_fastlane.py tests/golden/test_sutarti_sync_golden.py`
- Result:
  - `16 passed, 0 failed`

- Command:
  - `PYTHONPATH=. pytest -q tests/unit/test_sutarti_registry_projection.py tests/fastlane/test_sutarti_registry_projection_fastlane.py tests/runtime_failure/test_sutarti_registry_projection_dark.py tests/unit/test_sutarti_delegation_strict.py tests/fastlane/test_sutarti_distributed_fastlane.py tests/unit/test_sutarti_security_boundary_audit.py`
- Result:
  - `16 passed, 2 warnings, 0 failed`
  - Warnings are expected permissive governance-delegation fallbacks.

## Boundary Re-Audit (Release Candidate)
- Tranche: `sutarti.security.boundary.reaudit`
- Goal: lightweight post-cryptography security boundary verification for regressions/bypass/leakage.

### Re-Audit Findings
- Regressions found: 3
- Regressions fixed: 3
- Remaining low-risk item: 1 (substrate-local legacy signature equality path; out-of-scope for this boundary tranche).

### Remediations Applied
- Enforced correlation signature generation and verification for all required-signature envelopes (`sutarti/engine/communication/signer.py`).
- Enforced correlation-signature presence at distributed remote ingress and removed legacy `encrypted` marker from distributed response metadata (`sutarti/engine/distributed_service/service.py`).
- Removed residual non-keyed signature fallback branch in registry contracts and required signer-bound keyed signature verification for provided signatures (`sutarti/engine/registry/contracts.py`).
- Updated boundary docs to reflect enforced TLS/mTLS attestation and keyed signature + signer_id semantics (`docs/design/sutarti/security-boundary.md`, `docs/design/sutarti/registry-projection.md`).

### Re-Audit Validation
- Command:
  - `PYTHONPATH=. pytest -q tests/unit/test_sutarti_sync_dark.py tests/fastlane/test_sutarti_sync_fastlane.py tests/golden/test_sutarti_sync_golden.py tests/unit/test_sutarti_registry_projection.py tests/fastlane/test_sutarti_registry_projection_fastlane.py tests/runtime_failure/test_sutarti_registry_projection_dark.py tests/unit/test_sutarti_communication_dark.py tests/unit/test_sutarti_distributed_service_dark.py tests/fastlane/test_sutarti_distributed_service_fastlane.py tests/golden/test_sutarti_distributed_service_golden.py tests/unit/test_sutarti_security_boundary_audit.py`
- Result:
  - `49 passed, 1 warning, 0 failed`
  - Warning is expected permissive governance-delegation fallback warning in fastlane projection test.

### Report
- `chorais/audit_reports/2026-06-02-sutarti-security-boundary-reaudit.md`

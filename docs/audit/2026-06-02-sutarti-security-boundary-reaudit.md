# Sutarti Security Boundary Re-Audit (Post-Cryptography)

Date: 2026-06-02
Tranche: sutarti.security.boundary.reaudit
Scope: Lightweight release-candidate re-audit of Sutarti <-> Chorais security boundary after cryptography hardening.

## Outcome
- Result: PASS with targeted remediations applied.
- Regressions found: 3
- Regressions fixed: 3
- Remaining low-risk items: 1 (documented below)

## Regressions Found and Fixed

1. Correlation signature enforcement gap
- Finding: `correlation_signature` was verified only when correlation metadata was non-empty; required-signature envelopes could carry empty/forged correlation signature state without strict enforcement.
- Risk: Potential downgrade/bypass of correlation-integrity requirement at remote ingress.
- Fix:
  - `sutarti/engine/communication/signer.py`
  - `correlation_signature` is now generated for all `require_signature=True` envelopes.
  - Verification now requires and validates `correlation_signature` for required-signature envelopes, including empty-correlation canonical case.

2. Distributed service legacy transport marker still emitted
- Finding: Distributed response metadata still emitted legacy `encrypted` marker.
- Risk: Legacy marker path drift and boundary-doc mismatch with TLS/mTLS attestation model.
- Fix:
  - `sutarti/engine/distributed_service/service.py`
  - Removed `encrypted` marker emission from distributed response transport metadata.
  - Added explicit remote-policy enforcement for non-empty `correlation_signature` at ingress.

3. Registry contract accepted non-keyed signature fallback path
- Finding: Registry contract path allowed non-keyed signature fallback branch when `signer_id` was absent in some cases.
- Risk: Residual hash-as-signature compatibility path.
- Fix:
  - `sutarti/engine/registry/contracts.py`
  - Any provided signature now requires `signer_id` and cryptographic detached-signature verification; fallback removed.

## Boundary Verification Summary

### 1) Cryptographic Regression
- Envelope signatures: keyed detached signatures enforced.
- Claim signatures: keyed signatures + `signer_id` required and verified in projection and sync paths.
- Hash-as-signature: removed from audited boundary paths.
- Correlation signature: required + validated for required-signature envelopes.
- Freshness/replay: freshness token validation + replay reuse rejection verified.

### 2) Transport Security Regression
- Remote transport requires TLS/mTLS metadata + cryptographic attestation.
- Plaintext/unenforced remote transport rejected.
- Attestation forgery/downgrade rejected by signature/attestation verification.
- Legacy encrypted-marker enforcement path removed from boundary behavior emission.

### 3) Projection Boundary Regression
- Public/export-only projection enforcement verified.
- Private/non-exported claims rejected in distributed projection.
- Remote claim signature + signer identity verification enforced.
- Loader/sync/distributed ingress paths remain fail-closed on invalid signature/integrity.

### 4) Delegation Boundary Regression
- Strict-mode remains fail-closed.
- Permissive-mode emits warnings/diagnostics and does not project private/non-export entries.
- No new local-governance bypass architecture introduced.

### 5) Envelope Integrity Regression
- Tamper after signing rejected.
- Signature mismatch/missing signature rejected.
- Tampered metadata rejected via hash/signature mismatch.
- Stale/replayed freshness token rejected.
- Invalid/missing correlation signature rejected.

### 6) Distributed Service Regression
- Remote ingress requires signature + freshness + TLS/mTLS attestation + correlation signature.
- Replayed and forged envelopes rejected.
- Routing manipulation is covered by canonical envelope hash/signature verification.

### 7) Telemetry and Error Surface
- Delegation failure telemetry remains redacted (`error` redacted + digest only).
- Safety policy redacts sensitive metadata fields (`signature`, `claim_hash`, tokens/secrets/passwords, raw transport internals).
- No new sensitive leakage introduced by remediation patches.

### 8) Documentation Consistency
- Updated to match implemented behavior:
  - `docs/design/sutarti/security-boundary.md`
  - `docs/design/sutarti/registry-projection.md`
- `cryptography.md`: not present in current docs tree; no inconsistency file to update.

## Targeted Validation
Command:
- `PYTHONPATH=. pytest -q tests/unit/test_sutarti_sync_dark.py tests/fastlane/test_sutarti_sync_fastlane.py tests/golden/test_sutarti_sync_golden.py tests/unit/test_sutarti_registry_projection.py tests/fastlane/test_sutarti_registry_projection_fastlane.py tests/runtime_failure/test_sutarti_registry_projection_dark.py tests/unit/test_sutarti_communication_dark.py tests/unit/test_sutarti_distributed_service_dark.py tests/fastlane/test_sutarti_distributed_service_fastlane.py tests/golden/test_sutarti_distributed_service_golden.py tests/unit/test_sutarti_security_boundary_audit.py`

Result:
- 49 passed, 1 warning, 0 failed
- Warning: expected permissive governance delegation fallback warning in projection fastlane test.

## Remaining Low-Risk Item
- `sutarti/engine/substrate/contracts.py` still contains legacy hash-equality signature validation for substrate envelopes. This is outside the audited Sutarti<->Chorais boundary scope in this tranche, but should be aligned in a follow-up substrate cryptography cleanup tranche for full stack consistency.

# 2026-06-02 Sutarti Engine Delegation Strict Enforcement

## Intake
- Lane: sutarti
- Tranche: sutarti.engine.delegation.strict-enforcement
- Theme: implementation
- Objective: enforce strict, auditable Chorais-first delegation with strict/permissive modes, structured errors, telemetry, parity tests, and docs.

## Status
- Complete

## Progress
- Added delegation mode config (`strict` or `permissive`) to engine configuration.
- Added structured `DelegationError` runtime failure envelope for strict fail-closed delegation paths.
- Removed silent delegation fallback in runtime engine delegation helper.
- Implemented delegation telemetry events: attempt/success/failure plus governance/identity/replay failure variants with correlation IDs.
- Enforced Chorais-first governance lookup behavior in registry hub with strict fail-closed and permissive warning fallback.
- Added strict delegation checks in communication and execution envelope builders for Chorais identity/replay metadata.
- Aligned communication signer hash/signature precedence with `chorais_identity_hash` when present.
- Added strict/permissive delegation guards in persona and scena execution adapters.
- Added strict IR delegation placeholder behavior in IR mapper: strict fails closed, permissive warns + fallback diagnostic.
- Updated architecture docs and added strict-mode design doc.
- Added delegation strict tests (unit/golden/fastlane) and validated non-regression on existing governance-elevation delegation tests.

## Test Delta
- Command:
  - `pytest -q tests/unit/test_sutarti_delegation_strict.py tests/golden/test_sutarti_delegation_strict_golden.py tests/fastlane/test_sutarti_delegation_strict_fastlane.py tests/unit/test_sutarti_execution_delegation.py tests/unit/test_sutarti_registry_projection.py tests/unit/test_sutarti_identity_elevation.py tests/golden/test_sutarti_governance_elevation_golden.py tests/fastlane/test_sutarti_distributed_fastlane.py`
- Result:
  - 15 passed, 1 warning, 0 failed

# X.8.4.1 — Loader Discovery Security Gate

Specification Version: 1.0  
Date: April 18, 2026  
Ticket: X.8.4.1  
Status: Implementation Complete

## Objective
Provide authoritative loader-discovery security enforcement so registry-discovered assets are trust-classified and fail-closed where metadata, provenance, or signature integrity is insufficient.

## Implementation Surfaces
- `chorais/discovery_security_gate.py`
  - `run_loader_discovery_security_gate_authoritative`
  - authoritative trust classification and enforcement action mapping
- `chorais/execution/registry_security_gate_contract.py`
  - canonical gate contract and deterministic payload normalization
- `chorais/execution/registry_entry_boundary_adapter.py`
  - boundary integration path to gate discovered entries before runtime use
- `chorais/registry_entry_boundary_adapter.py`
  - top-level adapter path using authoritative gate at boundary resolution

## Enforcement Model
- Trust classes: trusted, guest, untrusted, unknown
- Authoritative actions: ACCEPT, WARN, BLOCK, FAIL_CLOSED
- Minimum mandatory inputs:
  - source classification
  - provenance chain
  - signature status and authority metadata
- Missing/invalid security evidence is fail-closed.

## Validation Rules
- Loader trust classification is deterministic for identical payload and provenance input.
- Provenance chain presence and structure are required.
- Signature states are enforced (verified/invalid/missing/expired/revoked semantics).
- Source metadata must be consistent with boundary context.
- Any untrusted or structurally invalid surface produces BLOCK or FAIL_CLOSED action.

## Test Evidence
- `tests/unit/test_loader_discovery_security_gate_authoritative_x841.py`
  - trusted acceptance path
  - guest warning path
  - untrusted blocking path
  - missing-signature fail-closed path
  - missing metadata/provenance fail-closed path
  - determinism check for identical inputs
  - boundary adapter integration

## Governance and Non-Weakening Notes
- The gate is authoritative, not advisory.
- Failure mode is fail-closed when trust evidence is incomplete.
- No bypass path is introduced for unsigned or structurally invalid discovery payloads.

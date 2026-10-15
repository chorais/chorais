# X.5.5.C.29 Session Log: Metadata Override Governance

Date: 2026-04-09
Ticket: X.5.5.C.29
Status: Complete

## Scope

Implemented deterministic governance for metadata overrides across these surfaces:
- retry_policy
- replay_policy
- safety_posture
- provider_metadata
- memory_context
- trace_metadata
- persona_cluster_defaults

Integrated with:
- C.24 principal resolution
- C.23 capability/authority checks
- C.25 security-class binding satisfaction
- C.26 provider governance
- C.27 registry loader governance
- C.28 memory/context/trace governance
- C.21/C.22 termination and error propagation semantics

No grammar or IR changes.

## Implementation

Added C.29 canonical models and engines:
- MetadataOverrideRequestCanonical
- MetadataOverrideDecisionCanonical
- MetadataOverrideGovernanceValidationResult
- MetadataOverrideGovernanceSemantics
- validate_metadata_override_governance_semantics
- build_metadata_override_governance_semantics

Added deterministic behavior for:
- override request normalization and collection
- layer precedence modeling (persona -> cluster -> chorus -> registry -> annotation)
- capability and security-class requirement checks per override surface
- floor and ceiling validation for override payloads
- replay override safety and deterministic redaction checks
- effective override projection and traceable precedence records

## Governance Catalog Updates

Termination reasons (governance_violation) include:
- metadata_override_denied
- replay_override_denied

Error classification catalog (governance_violation) includes:
- metadata_override_denied
- replay_override_denied

## Runtime/Replay/Trace Enforcement

C.29 semantics enforce:
- pre-execution override validation before scena compilation
- runtime override capability/security checks
- safety/provider/memory/context/trace override constraints
- direct escalation on governance violations (bypass retries and transitions)

Replay integration enforces:
- full override re-evaluation for replay principal
- no inheritance of original override permissions
- replay denial on unsafe or non-deterministic override application

Trace requirements include recording:
- override applications
- precedence decisions
- override capability/security checks
- override failures
- replay override decisions

## Tests

New file:
- tests/unit/test_metadata_override_governance_x55c29.py

Coverage includes:
- canonical request/decision determinism
- capability/security requirement enforcement
- floors vs ceilings enforcement
- replay override denial conditions
- runtime/replay semantics in built bundle
- C.29 integration with C.26/C.27/C.28 validation dependencies

Validation run:
- pytest -q tests/unit/test_metadata_override_governance_x55c29.py tests/unit/test_memory_context_trace_governance_integration_x55c28.py tests/unit/test_provider_access_control_and_registry_enforcement_x55c26.py tests/unit/test_registry_loader_governance_and_plugin_security_semantics_x55c27.py
- Result: 50 passed

## Files Changed

- chorais/runtime/orchestration_legacy_surface.py
- chorais/runtime/__init__.py
- tests/unit/test_metadata_override_governance_x55c29.py

## Acceptance Mapping

- override capability/security checks: complete
- floors and ceilings enforcement: complete
- provider/memory/context/trace override restrictions: complete
- deterministic override evaluation: complete
- pre-execution override validation: complete
- runtime override governance: complete
- replay override re-evaluation/denial invariants: complete
- trace recording requirements: complete
- regression coverage for required categories: complete

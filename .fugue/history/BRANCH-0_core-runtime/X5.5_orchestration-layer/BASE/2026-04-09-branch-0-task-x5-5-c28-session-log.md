# X.5.5.C.28 Session Log: Memory, Context & Trace Governance Integration

Date: 2026-04-09
Ticket: X.5.5.C.28
Status: Complete

## Scope

Implemented deterministic governance for:on
- memory scopes and read/write capability classes
- context visibility controls
- trace sensitivity and redaction decisions
- replay redaction invariants
- cleanup profile enforcement
- safety-posture-aware redaction requirements

Integrated with:
- C.24 principal resolution
- C.23 capability/authority semantics
- C.25 security class floors/bindings
- C.26 provider governance and safety posture
- C.27 registry loader governance
- C.21/C.22 governance-violation termination and propagation

No grammar or IR changes.

## Implementation

Added C.28 canonical dataclasses and semantics:
- MemoryScopeGovernanceCanonical
- ContextVisibilityGovernanceCanonical
- TraceRedactionDecisionCanonical
- MemoryContextTraceGovernanceValidationResult
- MemoryContextTraceGovernanceSemantics

Added C.28 engines:
- validate_chorus_memory_context_trace_governance_semantics
- build_chorus_memory_context_trace_governance_semantics

Added deterministic helpers for:
- memory scope normalization and policy extraction
- context visibility policy extraction
- principal trace-visibility derivation
- deterministic trace redaction decision modeling
- replay invariant modeling across provider/memory/context sensitivity

## Governance Integration

- Pre-execution validation fails with:
  - memory_access_denied
  - context_access_denied
  - memory_context_governance_failure (ticket-level aggregate)
- C.26 provider governance is required and prefixed into C.28 validation errors as provider_governance:*
- C.27 registry governance is required and prefixed into C.28 validation errors as registry_governance:*

## C.21/C.22 Integration

Extended governance termination reason catalog:
- memory_context_governance_failure

Extended governance error classification catalog:
- memory_access_denied
- context_access_denied
- memory_context_governance_failure

Error propagation mapping now preserves specific governance reason codes when available (instead of collapsing to capability_missing).

## Runtime/Replay Enforcement

C.28 runtime semantics enforce:
- memory read/write capability classes
- memory sensitivity ceilings
- context visibility controls
- provider safety posture redaction
- deterministic trace redaction
- cleanup profile application
- direct governance escalation (bypass retries/transitions)

Replay invariants enforce:
- provider forbid_sensitive_trace
- provider require_redaction_on_replay
- sensitive memory/context redaction invariants
- principal authority/capability/security revalidation
- no inheritance of original principal visibility/authority

## Tests

New file:
- tests/unit/test_memory_context_trace_governance_integration_x55c28.py

Coverage includes:
- canonical data model validation
- authorized pre-execution pass path
- memory access denial path
- context visibility denial path
- provider replay redaction invariants
- deterministic redaction failure path
- runtime semantics construction and escalation policy
- C.27 failure propagation into C.28

Validation run:
- pytest -q tests/unit/test_memory_context_trace_governance_integration_x55c28.py tests/unit/test_provider_access_control_and_registry_enforcement_x55c26.py tests/unit/test_registry_loader_governance_and_plugin_security_semantics_x55c27.py
- Result: 40 passed

## Files Changed

- chorais/runtime/orchestration_legacy_surface.py
- chorais/runtime/__init__.py
- tests/unit/test_memory_context_trace_governance_integration_x55c28.py

## Acceptance Mapping

- memory scope governance: complete
- context visibility governance: complete
- trace sensitivity tagging/redaction decisions: complete
- replay redaction invariants: complete
- provider safety posture replay constraints: complete
- pre-execution validation enforcement: complete
- runtime governance escalation semantics: complete
- deterministic behavior and stable hashing: complete
- regression test coverage: complete

# X.5.5.C.26 Session Log: Provider Access Control & Registry Enforcement

Date: 2026-04-09
Ticket: X.5.5.C.26
Status: Complete

## Scope

Implemented deterministic provider-level governance for X.5.5 with integration hooks to:
- C.24 principal resolution
- C.23 capability/authority and safety ceilings
- C.25 security class floors
- C.20.1 replay
- C.20.2 retry
- C.21 termination
- C.22 error propagation

No grammar or IR changes.

## Implementation

Primary code additions in chorais/runtime/orchestration_legacy_surface.py:

1. Provider canonical policy model:
- ProviderAccessRuleCanonical
- ProviderAccessDecision
- ProviderAccessControlValidationResult
- ProviderAccessControlSemantics

2. Deterministic C.26 engines:
- _provider_rules_from_registry
- _provider_ids_from_chorus
- _governance_security_bindings_from_registries
- _evaluate_provider_access_decision
- validate_chorus_provider_access_control_semantics
- build_chorus_provider_access_control_semantics

3. Enforcement semantics included in runtime bundle:
- runtime_enforcement
- retry_integration
- replay_integration
- termination_integration
- error_propagation_integration
- trace_records

## Policy Behavior

Provider access requires all of:
- principal satisfies capability_classes_required
- principal satisfies authority_required
- principal satisfies requires_security_class
- provider not forbidden by safety posture ceilings
- sensitivity constraints satisfied (critical requires org-admin binding)

Failure returns/raises governance violation with provider_access_denied semantics.

## Determinism

Determinism is guaranteed by:
- sorted and deduplicated canonical fields
- lexicographic provider traversal
- stable hashing for rules/decisions/validation/semantics bundles
- no clock/random/concurrency inputs

## Runtime Surface

C.26 records deterministic integration points for:
- provider invocation enforcement
- retry ceilings and forbidden retry modes
- replay revalidation with new principal (no inheritance)
- governance-violation escalation to termination
- error precedence integration that bypasses retry/transition on governance violations
- trace recording of provider policy and decision state

## Files Changed

- chorais/runtime/orchestration_legacy_surface.py
- chorais/runtime/__init__.py
- tests/unit/test_provider_access_control_and_registry_enforcement_x55c26.py

## Tests

New regression suite:
- tests/unit/test_provider_access_control_and_registry_enforcement_x55c26.py

Coverage includes:
- provider sensitivity levels
- capability class enforcement
- authority enforcement
- security-class floor enforcement
- safety-posture forbidden providers
- pre-execution denial
- runtime integration records
- replay with different principals
- deterministic hash stability

Result:
- 16 passed, 0 failed

## Acceptance Criteria Mapping

- Implement provider sensitivity levels: complete
- Implement provider capability classes: complete
- Implement provider access rules: complete
- Integrate with C.24 principal resolution: complete
- Enforce floors (provider requirements): complete
- Enforce ceilings (provider safety posture): complete
- Implement pre-execution provider validation: complete
- Implement runtime provider enforcement: complete
- Integrate with retry engine: complete (integration record)
- Integrate with replay engine: complete (integration record)
- Integrate with termination: complete (integration record)
- Integrate with error propagation: complete (integration record)
- Record governance decisions in traces: complete
- Re-evaluate provider governance on replay: complete
- Add regression tests for required categories: complete

## Notes

C.26 is implemented as an additive semantics layer to avoid behavioral regressions in C.17 while enabling staged wiring across subsequent governance tickets.

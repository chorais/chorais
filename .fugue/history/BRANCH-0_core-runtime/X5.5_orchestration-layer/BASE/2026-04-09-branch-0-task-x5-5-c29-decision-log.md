# X.5.5.C.29 Decision Log

Date: 2026-04-09
Ticket: X.5.5.C.29
Status: Final

## Decisions

1. Implement C.29 as a first-class deterministic governance surface.
Reason: metadata overrides are high-impact and must be evaluated with explicit capability/security/floor/ceiling controls.

2. Model overrides as canonical request and decision entities.
Implemented:
- MetadataOverrideRequestCanonical
- MetadataOverrideDecisionCanonical

3. Encode override-surface capability requirements directly.
Implemented mapping:
- retry_policy -> override_retry_policy
- replay_policy -> override_replay_policy
- safety_posture -> override_safety_posture
- provider_metadata -> override_provider_metadata
- memory_context -> override_memory_context
- trace_metadata -> override_trace_metadata
- persona_cluster_defaults -> override_persona_cluster_defaults

4. Enforce security-class requirements for elevated override surfaces.
Implemented:
- safety_posture -> security_class:orchestration.admin
- provider_metadata (sensitive/critical) -> security_class:orchestration.sensitive-provider
- memory_context -> security_class:orchestration.memory-admin
- trace_metadata -> security_class:orchestration.trace-admin

5. Add deterministic floor/ceiling checks for override payloads.
Implemented checks for:
- forbidden override surfaces from governance defaults
- safety-floor weakening attempts
- provider safety posture override restrictions
- memory/context and trace floor-lowering attempts
- registry-originated weakening constraints

6. Add replay override denial path as first-class governance reason.
Implemented:
- replay_override_denied for non-deterministic or unsafe replay override payloads.

7. Integrate C.29 validation with C.26/C.27/C.28.
Implemented:
- provider_governance:* dependency from C.26
- registry_governance:* dependency from C.27
- memory_context_governance:* dependency from C.28

8. Extend C.21/C.22 catalogs with C.29 reasons.
Implemented:
- metadata_override_denied
- replay_override_denied

9. Keep precedence and replay behavior deterministic.
Implemented stable ordering by layer rank + surface + target/request IDs, and stable hashing for all C.29 canonical records.

## Validation Results

- C.29 targeted test suite passing.
- C.26/C.27/C.28 suites remain passing with C.29 integrated.
- Combined targeted run: 50 passed.

## Follow-up

- Optional: add dedicated C.21 termination regression asserting governance_violation/metadata_override_denied and governance_violation/replay_override_denied state/reason acceptance.

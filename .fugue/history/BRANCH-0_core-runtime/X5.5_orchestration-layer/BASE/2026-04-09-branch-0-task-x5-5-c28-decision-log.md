# X.5.5.C.28 Decision Log

Date: 2026-04-09
Ticket: X.5.5.C.28
Status: Final

## Decisions

1. Implement C.28 as a first-class deterministic governance surface.
Reason: memory/context/trace behavior must be validated and enforced with the same canonical rigor as C.23-C.27.

2. Model memory scope policy explicitly.
Implemented: MemoryScopeGovernanceCanonical with required read/write capability class, sensitivity level, cleanup profile, and optional security class floor.

3. Model context visibility policy explicitly.
Implemented: ContextVisibilityGovernanceCanonical with visibility level plus capability/security-class requirements.

4. Model trace redaction as deterministic canonical decisions.
Implemented: TraceRedactionDecisionCanonical with stable hash and deterministic redaction rationale.

5. Treat replay redaction invariants as hard requirements.
Implemented:
- provider forbid_sensitive_trace and require_redaction_on_replay enforcement
- sensitive memory/context replay redaction enforcement
- deterministic redaction support requirement

6. Aggregate invalid pre-exec state under a first-class governance reason.
Implemented: memory_context_governance_failure appended for invalid C.28 validation outcomes.

7. Integrate C.28 with C.26 and C.27 validation paths.
Implemented:
- provider governance dependency (provider_governance:*)
- registry governance dependency (registry_governance:*)

8. Extend termination/error catalogs for C.28 governance reasons.
Implemented:
- C.21 governance termination reasons include memory_context_governance_failure
- C.22 governance error-class catalog includes memory_access_denied, context_access_denied, memory_context_governance_failure

9. Preserve specific governance termination reasons in propagation.
Implemented: governance escalation now keeps a known governance reason code when available instead of defaulting to capability_missing.

10. Keep C.28 runtime enforcement aligned with existing governance precedence.
Implemented: C.28 violations bypass retries/transitions and escalate directly to governance_violation termination semantics.

## Validation

- C.28 unit suite passing.
- C.26 + C.27 regression suites still passing with C.28 integrated.
- Combined targeted run result: 40 passed.

## Follow-up

- Optional: add dedicated C.21 test assertions for memory_context_governance_failure state/reason mapping coverage in termination-focused tests.

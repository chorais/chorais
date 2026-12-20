# WS-7 W7-M2: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Disposition: GREEN, ACCEPTED WITH RECORDED PRESERVATION QUALIFICATIONS. CONTINUE TO W7-M3 SUBJECT TO SEPARATE COMMISSION.

The completed WS7-M2-IMPLEMENTATION-REPORT-01.md supports W7-M2 acceptance. The canonical error taxonomy, severity conversion, dual error representation, X5 identity preservation and MCP raw-code attribution have met their commissioned acceptance requirements.

## 1. W7-M2 Acceptance

Acceptance population	Result
W7-M2-IMP01..IMP16	16/16 PASS
W7-M2-AC01..AC24	24/24 PASS
W7-M2-F01..F36	36/36 PASS
Mandatory negative paths	14/14 evidenced
Executable M2 suite	41 passed
GOV1-01..10	PASS
Unexplained drift	Zero

The Authority accepts the implemented 269-entry taxonomy, including 179 identified runtime.* codes, seven canonical classification families and the accepted diagnostic alias mappings.

No new canonical runtime error code was introduced.

W7-M2: ACCEPTED AS GREEN.

## 2. R-1: AC08 Severity Behaviour

Determination: RATIFIED WITH COMPATIBILITY QUALIFICATION.

The Authority accepts the commissioned change:

Unsupported severity now fails explicitly rather than silently defaulting to error.

This is consistent with AD-2 and AC08.

Legacy test disposition

The existing:

test_unknown_defaults_to_error

remains historical evidence of the pre-M2 behaviour.

The Authority accepts its targeted deselection during M2 legacy-compatibility testing.

However, the test must not remain an unadjudicated failure in the final W7-M7 suite.

Required successor action

Before final regression, Zed SHALL:

Preserve the original test's historical expectation in the milestone record.
Update or supersede the active acceptance test under an explicitly attributed compatibility correction.
Assert the new fail-explicit contract.
Demonstrate that supported severities remain compatible.
Preserve the original failure evidence.

No general weakening of validation tests is authorised.

## 3. R-2: XM8 Membership Candidates

Determination: ACCEPT AS CANDIDATES; DEFER MEMBERSHIP EXECUTION.

The Authority recognises three newly load-bearing taxonomy surfaces.

Candidate	Current disposition
chorais/runtime/error_registry.py	APPROVED FOR DEDICATED MEMBERSHIP ASSESSMENT
chorais/runtime/mcp/errors.py	APPROVED FOR DEDICATED MEMBERSHIP ASSESSMENT
chorais/runtime/mcp/unified_error_mapping.py	APPROVED FOR DEDICATED MEMBERSHIP ASSESSMENT

All three are outside the current XM8 manifest.

Authority conditions
Each candidate requires individual digest verification.
Each requires a load-bearing and frozen-contract assessment.
No immediate membership addition is authorised.
The final membership population remains Authority-reserved.
Any future admission SHALL be included in the consolidated preservation proposal.

XM8 remains at 405 members.

## 4. R-3: Origin Absence Marker

Determination: RATIFIED.

The Authority accepts the additive:

ws7_origin_present

marker used during dual CanonicalError conversion.

Binding semantics
false indicates that origin information is unavailable.
An absent origin SHALL NOT be fabricated.
Legacy records without the marker retain their accepted interpretation.
The marker SHALL NOT change canonical error identity.
The marker SHALL NOT change severity or governance eligibility.
Replay and serialisation SHALL preserve the distinction.

This is accepted as a bounded compatibility field, not general permission to expand error schemas.

## 5. R-4: Error Registry Retention

Determination: RETAIN.

The Authority confirms that:

chorais/runtime/error_registry.py

remains part of the accepted WS-7 taxonomy architecture.

Its existing recoverability metadata remains non-executable.

Continuing restrictions
No competing execution-time error authority.
No automatic retry eligibility from metadata.
No recovery-policy activation.
No Registry deletion.
No silent error-code migration.

Final retirement or consolidation may be considered only through a separate Authority act.

## 6. Accepted Taxonomy Contract

The Authority accepts:

Canonical execution identity

runtime.* remains authoritative.

Severity
V5 info, warning, error, critical.
V4 info, warning, error, fatal.
Explicit critical ↔ fatal mapping.
Unsupported values fail explicitly.

Error conversion

Runtime and Scena CanonicalError representations remain distinct, with explicit conversion.

X5

All eight identified X5 codes retain original identity.

MCP

Raw diagnostic identities remain attributable without changing existing trace-hash semantics.

Governance

Refusals remain governed, non-retryable and handler-ineligible under their accepted classifications.

Replay

Historical error identity and accepted EMR behaviour remain preserved.

## 7. Preservation and Regression

The Authority accepts the interim drift accounting.

Starting XM8

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

Current attributed drift
Six existing W7-M1 member discrepancies.
Four new W7-M2 member discrepancies.
Three modified W7-M2 non-member surfaces.

The ten XM8 lockdown subfailures remain recorded failures.

The two M7-pinned M1 surfaces remain unreconciled until final preservation.

The pre-existing DS18 stale-manifest assertion remains separately attributed.

Regression disposition

The Authority accepts the targeted regression evidence with the known qualifications.

No complete unit-suite rerun is required solely because M2 completes.

The next mandatory full suite remains W7-M7, unless parser regeneration is separately authorised.

## 8. W7-M3 Progression

The Authority directs CONTINUE TO W7-M3, subject to a separate implementation commission.

The next milestone is:

W7-M3: Error Propagation and Termination Evidence

Its implementation commission SHALL establish:

Canonical error-origin preservation.
Causal propagation chains.
Explicit handled/unhandled classification.
Governance refusal precedence.
Error-to-transition attribution.
Termination-kind and reason evidence.
Digest-protected error/termination records.
Replay compatibility.
Existing retry-behaviour preservation.
Legacy execution compatibility.

Critical restriction

W7-M3 SHALL NOT implement general retry, recovery or restart.

The existing INV-1/3/5/6 retry violations remain recorded dependencies requiring separate Authority.

## 9. W7-M3 Acceptance Preparation

The W7-M3 commission SHALL include executable tests for:

Area	Required evidence
Origin	Provider/tool/stage error identity preserved
Causality	Original error traceable through propagation
Classification	Handled versus unhandled explicit
Governance	Refusal cannot enter an unauthorised handler
Termination	Termination kind and reason attributable
Integrity	Same-record idempotency, conflict and tamper rejection
Replay	Recorded error/termination reconstructed without provider calls
Compatibility	WS6-D, WS5 and EMR unchanged
Retry	No new retry behaviour
Preservation	XM8/M7 drift fully attributed

The commission SHALL specify exact certified surfaces, acceptance gates, negative fixtures and rollback conditions.

## 10. Continuing Milestone Restrictions

The following remain binding:

RQ-5 assessment before W7-M6.
Pause #6 provider-path authority before affected W7-M5 implementation.
AD-5 compatibility proof before W7-M4 graph-routing changes.
AD-7 dormant-branch removal only under W7-M4 authority.
Routing ambiguity rule finalisation at W7-M4.
Retry INV-1/3/5/6 remediation under separate Authority.
XM8 membership and re-freeze under separate preservation authority.
All thirteen standing pauses.
FCQR statuses unchanged.
WS-LE unified, post-WS-7 and unopened.
No remote push.

## 11. Final Authority Determinations

D-1: W7-M2 is ACCEPTED AS GREEN.

D-2: W7-M2-IMP01..IMP16 and AC01..AC24 are accepted.

D-3: W7-M2-F01..F36 and negative-path evidence are accepted.

D-4: R-1 severity fail-explicit behaviour is RATIFIED.

D-5: R-2 three XM8 candidates are accepted for later membership assessment.

D-6: R-3 ws7_origin_present is RATIFIED.

D-7: R-4 Error Registry retention is CONFIRMED.

D-8: Existing XM8 and M7 drift remains attributed and unresolved.

D-9: W7-M3 progression is APPROVED SUBJECT TO SEPARATE IMPLEMENTATION COMMISSION.

D-10: No recovery, retry expansion, re-freeze or remote push is authorised.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT W7-M2; RATIFY R-1..R-4; DIRECT CONTROLLED W7-M3 PROGRESSION

W7-M2: ACCEPTED
W7-M3: NEXT MILESTONE, COMMISSION REQUIRED
Canonical taxonomy: ACCEPTED
XM8: 405 MEMBERS, LOCKED
Regression: TARGETED
Remote push: NOT AUTHORISED

End of W7-M2 Authority Checkpoint.

Recommended next step

Issue:

AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01

The M3 commission should make digest-protected error and termination evidence its principal deliverable, while preserving the accepted taxonomy, governance refusal precedence and existing retry behaviour.

That gives W7-M4 a trustworthy error-evidence foundation before any ON_ERROR routing reconciliation begins.

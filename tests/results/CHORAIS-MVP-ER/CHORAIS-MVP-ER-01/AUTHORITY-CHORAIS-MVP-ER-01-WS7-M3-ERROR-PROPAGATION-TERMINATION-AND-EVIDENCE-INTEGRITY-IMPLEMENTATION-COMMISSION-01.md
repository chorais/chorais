# AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01

Canonical Error Propagation, Causal Provenance, Termination Evidence, Governance Integrity and Recorded Replay

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Milestone: W7-M3, Error Propagation and Termination
Classification: Bounded behavioural implementation commission and mandatory acceptance specification
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## Governing instruments

AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS7-M2-CANONICAL-ERROR-TAXONOMY-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01
WS-7 W7-M1 and W7-M2 Authority Checkpoint Dispositions.
Applicable XM8, M7, FCQR, standing-pause, governance and replay instruments.

## Authoritative implementation evidence

WS7-PRE-IMPLEMENTATION-EVIDENCE-REPORT-01.md
WS7-M1-IMPLEMENTATION-REPORT-01.md
WS7-M2-IMPLEMENTATION-REPORT-01.md

The accepted predecessor implementation establishes governance-evidence journalling and the canonical taxonomy. W7-M3 SHALL build on those contracts without altering their accepted semantics.

## 1. Purpose

The Authority commissions W7-M3 to implement canonical error propagation and termination evidence.

W7-M3 SHALL deliver:

Preservation of originating error identity.
Explicit causal propagation chains.
Handled and unhandled error classification.
Governance refusal precedence.
Error-to-transition attribution.
Termination-kind and reason evidence.
Digest-protected ErrorTerminationRecord.
Deterministic journal identity.
Record integrity and tamper rejection.
Recorded error and termination reconstruction.
Existing retry-behaviour preservation.
Legacy execution and replay compatibility.
WS-LE error-propagation prerequisites.

W7-M3 SHALL NOT implement general retry, recovery, checkpointing, restart or new error-routing selection.

## 2. Binding Architectural Principles

### 2.1 Preserve error identity

An error may pass through several execution layers.

Its canonical representation may change, but the originating identity SHALL remain attributable.

Required dimensions
Original error code.
Current canonical error code.
Originating subsystem.
Originating execution scope.
Severity.
Causal reference.
Governance classification.
Handling disposition.
Termination disposition.
Evidence reference.

No originating error may silently become an unrelated generic error.

### 2.2 Evidence is not execution authority

Recording an error SHALL NOT:

Retry the failed operation.
Invoke an error handler.
Change a transition.
Change governance admission.
Convert refusal into recovery eligibility.
Extend execution ceilings.
Alter provider/tool dispatch.

### 2.3 Preserve existing execution behaviour

The existing stage, Scena and runtime-loop contracts remain authoritative.

W7-M3 SHALL add evidence to accepted execution boundaries rather than introduce an independent error-propagation engine.

## 3. Error Propagation Contract

### 3.1 Required propagation chain

The design SHALL preserve the applicable path:

Originating failure → subsystem classification → canonical error → stage disposition → Scena/execution termination → journalled evidence.

Each transformation SHALL retain its source reference.

Logical propagation fields
Field	Requirement
original_error_code	Earliest evidenced diagnostic identity
canonical_error_code	Authoritative runtime classification
origin_subsystem	Actual originating component
origin_execution_scope	Provider, tool, member, stage, Scena or execution
causal_chain_reference	Link to preceding evidence
severity	Accepted V5 classification
handling_disposition	Handled, unhandled, refused or unavailable
termination_kind	Existing authoritative termination category
termination_reason	Existing termination reason
governance_disposition	Admission/refusal evidence
transition_reference	Existing selected transition, where applicable

These are logical requirements, not permission to replace frozen public schemas.

## 4. Error Classification and Handling

W7-M3 SHALL distinguish:

Handled error

An error processed through an already authorised handler.

Unhandled error

An error for which no authorised handler or transition applies.

Governance refusal

A policy decision preventing or terminating an operation.

Integrity failure

A record, identity or evidence-validation failure.

Valid non-convergence

A completed collective execution without a reached decision.

Valid non-convergence SHALL NOT be classified as an execution error merely because no decision was reached.

Mandatory restrictions
Governance refusal cannot become handler-eligible through conversion.
Critical governance errors retain their terminality.
A handled error does not automatically mean successful execution.
A recorded transition is not permission to select a different transition.
Missing classification evidence must be explicit.

## 5. Error-to-Transition Attribution

W7-M3 SHALL preserve the existing transition-routing behaviour.

Required evidence

Where a transition is selected:

Original error identity.
Canonical error identity.
Source stage.
Selected transition identity.
Destination stage.
Existing selection reason.
Governance disposition.
Termination or continuation result.

No routing change

The current stage-level DefaultTransitionRouter and graph-level ErrorRouter remain separate.

W7-M3 SHALL NOT:

Introduce authored-order precedence.
Change first-match selection.
Implement graph-to-stage lowering.
Remove dormant on_error branches.
Introduce a new handler.
Change wildcard/fan-out semantics.

Those remain W7-M4 obligations.

## 6. Digest-Protected ErrorTerminationRecord

### 6.1 Required record

The Authority adopts the D0/PIE proposed ErrorTerminationRecord as the principal W7-M3 evidence contract.

Conceptual representation

{
  "schema_version": "ws7-error-termination:1.0",
  "execution_id": "execution-example",
  "stage_id": "stage-example",
  "invocation_index": 1,
  "event_kind": "error_raised",
  "canonical_error_code": "runtime.execution.invocation_failed",
  "origin_subsystem": "provider",
  "causal_chain_reference": "error-origin:example",
  "governance_disposition": "admitted",
  "transition_selection": null,
  "termination_kind": "terminate_error",
  "integrity_digest": "<sha256>"
}

This is an illustrative schema. Exact field names SHALL be reconciled against the existing accepted journal contract.

Mandatory properties
Versioned schema.
Stable execution identity.
Stage and invocation attribution.
Canonical error identity.
Originating error evidence.
Causal-chain reference.
Governance disposition.
Existing transition-selection evidence.
Existing termination classification.
Canonical-JSON SHA-256 integrity.

No new error code or termination kind is authorised merely by this representation.

## 7. Journal Identity and Integrity

The record SHALL reuse the accepted EMR journal conventions.

Required behaviour
Same identity and same digest: idempotent.
Same identity and different digest: explicit conflict.
Missing required identity: explicit failure.
Cross-execution lookup: rejected.
Tampered record: integrity failure.
Record reads: isolated copies.
Historical records: immutable.

Identity dimensions

The implementation SHALL determine the minimum stable tuple using:

execution_id
stage_id
invocation_index
event_kind
event_sequence

The event sequence SHALL distinguish multiple errors within one invocation.

No process-global random identity or mutable counter is authorised.

Existing journal compatibility

The new record SHALL occupy a separate journal namespace.

Existing:

Accepted outputs.
Collective results.
Collective outcomes.
Governance evidence.

SHALL retain their existing identity and digest contracts.

## 8. Replay Acceptance

W7-M3 SHALL establish recorded reconstruction of error and termination evidence.

Required replay behaviour
Retrieve the accepted record.
Verify its schema version.
Verify its digest.
Verify execution identity.
Reconstruct the canonical error.
Reconstruct the originating diagnostic identity.
Reconstruct handling and termination evidence.
Preserve governance disposition.
Preserve recorded transition attribution.
Reject missing, tampered or conflicting evidence.

Zero-call requirement

Recorded reconstruction SHALL make:

Zero provider calls.
Zero tool calls.
Zero Registry/CSP rediscovery calls.

Scope distinction

The M3 requirement is journal-backed reconstruction and compatibility.

Full replay-harness consumption of the new record class SHALL be evaluated against the certified-surface schedule.

Where replay_harness.py modification is required, that integration SHALL remain reserved for W7-M6 unless separately authorised.

A journal lookup SHALL NOT be misrepresented as completed replay-harness integration.

## 9. Certified-Surface Authority

### 9.1 Primary M3 surfaces

The following are the candidate M3 implementation surfaces from the accepted PIE schedule.

Surface	Permitted modification
chorais/runtime/stage_executor.py	Additive error-origin and propagation evidence
chorais/runtime/tool_invoker.py	Preserve tool-origin causal evidence
chorais/runtime/provider_adapter.py	Preserve provider-conversion failure evidence
chorais/runtime/transition_router.py	Evidence attribution only; no selection changes
chorais/runtime/state_transition.py	Existing transition-state evidence compatibility
chorais/runtime/errors.py	Typed error-origin carriage
chorais/execution/provider/retry_fallback_runtime.py	Read-only compatibility assessment and evidence-only additions, without retry changes

Journal requirement

chorais/runtime/accepted_output_journal.py is necessary for the proposed ErrorTerminationRecord.

However, it is not part of the M3 primary schedule.

The Authority therefore grants a narrow, conditional extension for additive error/termination record support in this file only.

Conditions:

Existing journal namespaces remain unchanged.
Existing identity tuples remain unchanged.
Existing digest algorithms remain unchanged.
No replay-harness modification.
No behavioural error-handling change.
Every modification is separately attributed in the XM8 ledger.

Restricted surfaces

No modification is authorised to:

replay_harness.py
replay_contract.py
runtime_loop.py
Provider transports.
transition_router.py selection logic.
error_router.py
Chord grammar/parser.
Registry stewardship APIs.
Recovery infrastructure.

Any necessary change outside the authorised schedule triggers a stop-and-return.

## 10. Pre-Implementation Checklist

W7-M3-IMP01..IMP16
Gate	Required evidence
IMP01	W7-M2 acceptance recorded
IMP02	Current HEAD and working tree attributed
IMP03	XM8 baseline verified
IMP04	Existing M1/M2 drift reconciled
IMP05	Eight M7 pin surfaces verified
IMP06	Exact M3 certified-surface digests verified
IMP07	Existing error-propagation behaviour baselined
IMP08	Existing termination kinds inventoried
IMP09	Governance refusal precedence verified
IMP10	Existing routing selection baselined
IMP11	ErrorTerminationRecord identity specified
IMP12	Journal integrity compatibility specified
IMP13	Replay reconstruction boundary specified
IMP14	Retry invariants baselined
IMP15	Targeted regression baseline recorded
IMP16	No excluded surface requires modification

W7-M3-IMP01..IMP16 SHALL PASS before behavioural edits.

## 11. Mandatory Acceptance Gates

W7-M3-AC01..AC24
Gate	Required result
AC01	Original error identity preserved
AC02	Canonical runtime error identity preserved
AC03	Origin subsystem attributable
AC04	Causal chain reconstructable
AC05	Severity preserved
AC06	Handled/unhandled classification correct
AC07	Governance refusal remains terminal where required
AC08	Valid non-convergence remains non-error
AC09	Existing transition selection unchanged
AC10	Error-to-transition evidence attributable
AC11	Termination kind preserved
AC12	Termination reason preserved
AC13	ErrorTerminationRecord versioned
AC14	Journal identity deterministic
AC15	Same-record idempotency
AC16	Conflicting record rejected
AC17	Tampered record rejected
AC18	Cross-execution isolation preserved
AC19	Journal-backed reconstruction works
AC20	Reconstruction makes zero provider/tool calls
AC21	Reconstruction makes zero Registry/CSP calls
AC22	Existing retry behaviour unchanged
AC23	Legacy WS-1..WS-6 and W7-M1/M2 compatibility
AC24	Targeted regression and XM8 drift attribution pass

W7-M3-AC01..AC24 require 24/24 PASS.

## 12. Executable Acceptance Fixtures

W7-M3-F01..F36

A. Origin and propagation
Fixture	Scenario	Expected result
F01	Provider timeout propagated to stage	Original identity preserved
F02	Tool invocation failure propagated	Tool origin preserved
F03	Binding failure propagated	Binding identity preserved
F04	Schema validation failure	Original validation code preserved
F05	Nested error wrapping	Causal chain retained
F06	Unknown originating error	Explicit unknown classification

B. Handling and governance
Fixture	Scenario	Expected result
F07	Existing authorised handler processes error	Handled evidence
F08	No matching handler	Unhandled evidence
F09	Governance refusal	No handler bypass
F10	Governance-fatal severity	Terminal classification
F11	Valid DEADLOCK	Not an execution error
F12	Valid MODEL_CONFLICT	Not an execution error

C. Transition and termination
Fixture	Scenario	Expected result
F13	Existing stage error transition	Selected identity preserved
F14	Unhandled stage error	Existing termination kind
F15	Tool-stage error	Existing termination reason
F16	Provider error	Existing propagation and termination
F17	Governance refusal before dispatch	Zero provider calls
F18	Existing routing order	Byte-compatible selection

D. Journal integrity
Fixture	Scenario	Expected result
F19	Valid ErrorTerminationRecord	Versioned and digest-valid
F20	Duplicate identical record	Idempotent
F21	Same identity, changed payload	JournalConflictError
F22	Tampered payload	Integrity failure
F23	Missing required identity	Explicit validation failure
F24	Cross-execution lookup	Isolation failure
F25	Multiple errors in one invocation	Distinct event identities
F26	Record read mutation attempt	Journal remains unchanged

E. Reconstruction and replay
Fixture	Scenario	Expected result
F27	Recorded error reconstruction	Same canonical/original codes
F28	Recorded termination reconstruction	Same kind and reason
F29	Recorded governance refusal reconstruction	Same refusal evidence
F30	Recorded transition reconstruction	Same selected transition
F31	Reconstruction with provider spy	Zero calls
F32	Reconstruction with Registry spy	Zero rediscovery
F33	Missing recorded evidence	Explicit failure
F34	Conflicting recorded evidence	Explicit failure

F. Compatibility
Fixture	Scenario	Expected result
F35	Existing retry surfaces	No changed attempt count or backoff
F36	Legacy WS6-D/W7-M1/M2 integration	No functional regression

All 36 fixtures SHALL contain executable assertions.

Evidence classification

Each fixture SHALL identify whether it exercises:

Canonical authored execution.
Runtime integration.
Journal integration.
Component contract.
Recorded reconstruction.
Static compatibility.

A component-only test SHALL NOT substitute for a required canonical execution fixture.

## 13. Mandatory Negative-Path Matrix

W7-M3-NEG01..NEG16
Gate	Required negative path
NEG01	Missing original error identity
NEG02	Unsupported canonical error code
NEG03	Invalid severity
NEG04	Missing causal reference
NEG05	Governance refusal offered to handler
NEG06	Governance-fatal downgrade attempt
NEG07	Invalid transition reference
NEG08	Missing termination reason
NEG09	Invalid record schema version
NEG10	Duplicate conflicting record
NEG11	Tampered digest
NEG12	Cross-execution record reuse
NEG13	Missing journal record
NEG14	Provider-call attempt during reconstruction
NEG15	Registry rediscovery attempt during reconstruction
NEG16	Retry attempt-count change

Every negative path SHALL have an explicit expected failure or rejection classification.

No fixture may pass merely because an exception occurred without verifying its type and reason.

## 14. Retry and Recovery Boundary

The accepted W7-PIE report identified four retry mechanisms and unresolved INV-1, INV-3, INV-5 and INV-6 violations.

W7-M3 SHALL:

Preserve existing attempt counts.
Preserve existing retry triggers.
Preserve existing backoff calculations.
Preserve the fact that computed backoff is not slept.
Preserve current termination behaviour.
Record retry-related error evidence where authorised.
Identify governance-blind retry cases without modifying them.

Prohibited
New retry loops.
New retry ceilings.
New backoff sleeps.
New retry eligibility.
Recovery checkpointing.
Durable restart.
Mesh rebinding.

Remediation of the existing retry violations remains separately Authority-gated.

## 15. Regression Policy

W7-M3 is a normal behavioural milestone.

Mandatory targeted populations
W7-M3 error propagation.
W7-M2 canonical taxonomy.
W7-M1 governance evidence.
Existing runtime typed errors.
Stage execution.
Tool invocation.
Provider error classification.
Governance admission/refusal.
Transition routing compatibility.
EMR journal/replay.
WS-3 binding.
WS5-A/B/C compatibility.
WS6-C/D collective execution.
Trace governance.
XM8 lockdown and M7 pins.

Full suite

Do not run the complete unit suite solely because M3 completes.

The next mandatory full suite remains W7-M7, unless an authorised parser-regeneration cycle occurs.

Preservation

The existing M1/M2 drift remains recorded.

New M3 drift SHALL be attributed separately.

No XM8 re-freeze or M7 re-pin is authorised.

## 16. Risk and Rollback Checklist

W7-M3-R01..R12
Risk	Required control
R01	Origin identity loss: causal-chain tests
R02	Governance bypass: refusal fixtures
R03	Handler eligibility drift: classification tests
R04	Transition selection drift: byte-identity tests
R05	Termination-kind drift: compatibility tests
R06	Journal collision: identity tests
R07	Tamper acceptance: digest tests
R08	Replay side effects: zero-call spies
R09	Retry behaviour drift: attempt-count tests
R10	XM8 drift: interim ledger
R11	M7 pin drift: attribution without premature re-pin
R12	Scope expansion into recovery: immediate stop

Rollback

If remediation cannot remain within authorised M3 scope:

Stop.
Preserve failure evidence.
Preserve the changed-surface diff.
Restore only authorised M3 changes to the verified M2 baseline.
Preserve additive governance records.
Recompute protected digests.
Run M2 and legacy execution regression.
Return for Authority.

No destructive reset or historical rewrite is authorised.

## 17. Required Deliverables

W7-M3-D01: Opening and Certified-Surface Compliance.

W7-M3-D02: Error Propagation Contract.

W7-M3-D03: Origin and Causal Chain Evidence.

W7-M3-D04: Handled/Unhandled and Governance Classification.

W7-M3-D05: Transition and Termination Attribution.

W7-M3-D06: ErrorTerminationRecord Implementation.

W7-M3-D07: Journal Identity and Integrity.

W7-M3-D08: Recorded Reconstruction and Replay Compatibility.

W7-M3-D09: W7-M3-AC01..AC24 Matrix.

W7-M3-D10: W7-M3-F01..F36 Fixture Evidence.

W7-M3-D11: W7-M3-NEG01..NEG16 Evidence.

W7-M3-D12: Retry and Recovery Boundary Verification.

W7-M3-D13: Legacy Compatibility.

W7-M3-D14: Targeted Regression and XM8 Drift.

W7-M3-D15: Risk, Rollback and Residual Qualifications.

W7-M3-D16: Final Milestone Recommendation.

## 18. Milestone-End Authority Checkpoint

At M3 completion, Zed SHALL:

Complete W7-M3-IMP01..IMP16.
Complete W7-M3-AC01..AC24.
Execute W7-M3-F01..F36.
Execute W7-M3-NEG01..NEG16.
Produce W7-M3-D01..D16.
Run tight blast-radius regression.
Reconcile XM8/M7 drift.
Preserve existing retry and routing behaviour.
Record the milestone additively.
Return GREEN / AMBER / RED.
Request CONTINUE / HOLD / RETURN / STOP.
STOP before W7-M4.

No silent progression is authorised.

## 19. Stop Conditions

Zed SHALL stop if:

A canonical error identity must change incompatibly.
Governance refusal becomes handler-eligible.
Retry behaviour changes.
Transition selection changes.
A second error-routing engine becomes necessary.
A frozen journal identity contract must change.
An excluded certified surface requires modification.
Historical replay requires provider or Registry calls.
Valid non-convergence becomes an execution error.
An unexplained XM8 discrepancy appears.
A standing pause prohibits implementation.
Historical evidence would require rewriting.

Return the smallest corrective Authority decision input.

## 20. Recording Direction

Zed SHALL:

Record this commission verbatim.
Verify the starting baseline.
Complete the M3 implementation.
Execute mandatory acceptance tests.
Run targeted regression.
Maintain the interim drift ledger.
Produce W7-M3-D01..D16.
Append the milestone to the session log.
Update Working State additively.
Preserve all thirteen standing pauses.
Preserve FCQR statuses.
Make no remote push.
STOP before M4.

No new .fugue/work/ population or historical rewriting is authorised.

## 21. Final Authority Determinations

D-1: W7-M3 error propagation and termination-evidence implementation is AUTHORISED.

D-2: ErrorTerminationRecord is the principal M3 evidence deliverable.

D-3: Canonical and originating error identities SHALL remain attributable.

D-4: Governance refusal precedence SHALL remain unchanged.

D-5: Existing transition selection and retry behaviour SHALL remain unchanged.

D-6: Digest-protected journal evidence and recorded reconstruction are mandatory.

D-7: W7-M3-IMP01..IMP16, AC01..AC24, F01..F36 and NEG01..NEG16 are mandatory.

D-8: Tight blast-radius regression applies.

D-9: XM8 re-freeze remains separately authorised.

D-10: W7-M4 commencement requires separate Authority approval.

D-11: All thirteen standing pauses remain binding.

D-12: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE W7-M3 CANONICAL ERROR PROPAGATION, TERMINATION EVIDENCE AND JOURNAL INTEGRITY IMPLEMENTATION

W7-M3: AUTHORISED
W7-M4: NOT RELEASED
ErrorTerminationRecord: MANDATORY
Governance: UNCHANGED
Retry/recovery: NO NEW BEHAVIOUR
Regression: TARGETED, TIGHT BLAST RADIUS
XM8: 405 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

End of Authority Commission.

AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01

## Drafting rationale

The commission makes ErrorTerminationRecord the central W7-M3 deliverable while preserving the accepted error taxonomy and execution semantics.

The 36 fixtures and 16 negative paths establish that originating errors remain attributable, governance refusal cannot be bypassed, termination evidence is integrity-protected, and recorded reconstruction does not initiate new execution.

This gives W7-M4 a trustworthy error-evidence foundation before modifying ON_ERROR routing precedence or reconciling the stage and graph routing architectures.

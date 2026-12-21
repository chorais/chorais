INSTRUMENT 1
AUTHORITY-CHORAIS-MVP-ER-01-WS7-M6-EVIDENCE-INTEGRITY-AND-REPLAY-IMPLEMENTATION-COMMISSION-01
Canonical Error and Termination Replay, Governance Evidence, Journal Integrity, RQ-5 Compatibility and W7-M7 Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Milestone: W7-M6
Classification: Bounded behavioural implementation and mandatory acceptance commission
Execution model: FM-M7 Fugue-Fast
Production-conformance methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01
W7-M4 Authority Acceptance and AD-5 Architectural Determinations.
W7-M5 Provider/Model and Source Provenance Commission.
MVP-R1 and MVP-R2 Authority Checkpoints.
AUTHORITY-CHORAIS-MVP-ER-01-WS7-PRE-M6-FULL-UNIT-REGRESSION-AND-BASELINE-RECONCILIATION-ADDENDUM-01
Pre-W7-M6 Regression Authority Checkpoint Acceptance.
Applicable XM8, M7, FCQR, standing-pause and EMR contracts.
Accepted predecessor evidence

WS7-PRE-M6-FULL-UNIT-REGRESSION-AND-BASELINE-RECONCILIATION-REPORT-01.md

The accepted regression evidence establishes four attributed failures, including the x7t fixture-contract conflict, and confirms that the W7-M6 entry baseline is reconciled.

1. Purpose

The Authority commissions W7-M6 to complete the accepted WS-7 evidence-integrity and replay architecture.

W7-M6 SHALL deliver:

Actual replay-harness consumption of ErrorTerminationRecord.
Preservation of originating and canonical error identities.
Deterministic reconstruction of handling and termination evidence.
Governance-evidence replay integration.
Transition-selection evidence reconstruction.
Journal identity and digest verification.
Missing, conflicting and tampered-record rejection.
Historical/current governance separation.
Zero-provider-call and zero-Registry-rediscovery replay.
Legacy EMR compatibility.
RQ-5 collective-result replay compatibility determination.
Final W7-M7 evidence and preservation readiness.

W7-M6 SHALL NOT implement recovery, restart, new retry behaviour or routing convergence.

2. Six Outstanding Checkpoint Questions

The Authority resolves the six pre-M6 questions as follows.

CQ-1: R-29 Implementation and Closure

Determination: IMPLEMENTATION EVIDENCE ACCEPTED; CONCERN CLOSURE RESERVED.

W7-M5 demonstrated actual selected-model attribution at the persona execution seam, including journalling and replay.

W7-M6 SHALL preserve that evidence.

It SHALL NOT automatically close R-29.

The original FCQR closure requirement must be evaluated separately against the completed evidence.

Acceptance requirement

Recorded replay must reproduce model-attribution evidence without substituting a newly resolved model identity.

CQ-2: Model-Level Authorisation

Determination: SEPARATE GOVERNANCE OBLIGATION.

The accepted W7-M5 implementation enforces provider-level admission but does not establish a general model-level admission gate.

W7-M6 SHALL:

Preserve the existing admission behaviour.
Preserve actual model identity evidence.
Record model-authorisation limitations.
Avoid representing attribution as authorisation.

No new model-level admission policy is authorised.

Any proposed model-level gate requires separate governance design and implementation authority.

CQ-3: RC-WS5A-TOOL-BINDING-01

Determination: RETAIN AS A SEPARATE PRODUCTION-CONFORMANCE GAP.

The plain-CLI provider-default binding issue remains outside W7-M6.

Zed SHALL preserve:

The frozen grammar boundary.
Explicit : tool stage anchoring.
Composite-stage fail-closed behaviour.
The existing successful plugin-based production pathway.

The responsible successor SHALL determine whether a compatible authored form exists before proposing grammar expansion.

No grammar or parser modification is authorised by W7-M6.

CQ-4: Tool-Stage Journal and Replay

Determination: COMPATIBILITY ASSESSMENT REQUIRED; GENERAL TOOL-REPLAY IMPLEMENTATION NOT AUTOMATICALLY AUTHORISED.

The existing limitations are:

Tool-stage accepted-output journalling is absent.
Tool-stage provider evidence is absent from the CLI envelope's provider-resolution hash.
Full multi-tool and mixed provider/tool replay integrity remains unproven.

W7-M6 SHALL assess whether its authorised replay architecture can accommodate these records without changing accepted tool-execution semantics.

Required result

Return one of:

COMPATIBLE WITH EXISTING CONTRACT
COMPATIBLE WITH ADDITIVE EXTENSION
SEPARATE EMR COMMISSION REQUIRED
ARCHITECTURAL ADJUDICATION REQUIRED

No new tool-stage execution or journalling behaviour is authorised solely by this assessment.

CQ-5: x7t Stage-Identity Failure

Determination: FIXTURE-SIDE CORRECTION APPROVED UNDER INSTRUMENT 2.

The existing error-termination non-fabrication guard remains authoritative.

The fixture SHALL supply the already established canonical stage identity.

The production-side inconsistency between positional stage_id and request.stage_id SHALL be recorded as an evidence-carriage qualification.

Any production correction requires a separate certified-surface grant.

CQ-6: FM-M9 Tranche Production Conformance

Determination: PRODUCTION GAPS REQUIRE EXPLICIT SUCCESSOR DISPOSITIONS.

FM-M9 is adopted and operational.

W7-M6 SHALL preserve the distinction between:

Production-conformant functionality.
Internal-only functionality.
Authorised downstream dependencies.
Test-only functionality.
Production gaps.
Contract conflicts.

The Authority MAY accept a qualified downstream dependency where the responsible successor and acceptance obligation are explicit.

W7-M6 completion does not itself establish tranche completion.

3. Principal Replay Contract
3.1 ErrorTerminationRecord

The accepted schema remains:

ws7-error-termination:1.0

W7-M6 SHALL consume this record through the actual accepted replay-harness entry point.

Mandatory sequence
Execute an authorised error or termination scenario.
Journal the accepted record.
Preserve its identity and integrity digest.
Establish a recorded-replay context.
Invoke the replay harness.
Locate the exact recorded event.
Verify schema version.
Verify execution and stage identity.
Verify canonical and original error identity.
Verify causal-chain references.
Reconstruct handling and termination evidence.
Preserve governance and transition evidence.
Publish the reconstructed result.
Assert zero provider/tool calls.
Assert zero Registry/CSP rediscovery.
Compare recorded and replayed evidence.

Journal lookup alone SHALL NOT satisfy replay-harness acceptance.

4. Governance Replay Contract

Historical governance and current replay admission remain distinct.

Required behaviour
Historical admission is preserved.
Historical refusal is preserved.
Current governance is revalidated.
Current refusal prevents reuse.
No historical decision is rewritten.
No provider fallback occurs.
No new Registry discovery occurs.
Evidence integrity is verified before acceptance.

The W7-M1 GovernanceEvidenceRecord contract SHALL remain compatible.

5. Error and Termination Integrity

W7-M6 SHALL preserve:

Canonical runtime error code.
Original diagnostic code.
Origin subsystem.
Severity.
Execution identity.
Stage identity.
Invocation identity.
Causal reference.
Governance disposition.
Transition identity.
Termination kind.
Termination reason.
Journal identity.
Integrity digest.
Mandatory absence rule

Unavailable evidence SHALL be classified explicitly.

No stage, invocation, error-origin or policy identity may be fabricated to satisfy replay validation.

6. RQ-5 Compatibility Assessment

The Authority requires a bounded compatibility determination before any legacy collective-result replay disposition.

Required investigation

Zed SHALL identify:

Existing CollectiveResultRecord consumers.
Accepted WS6-C replay promises.
Historical collective-result records.
Existing collective-outcome replay coverage.
Differences in record identity.
Differences in typed result semantics.
Differences in governance evidence.
Differences in provenance.
Whether existing replay consumers require the legacy pathway.
Whether retirement would invalidate accepted contracts.
Required verdict
RETAIN AND IMPLEMENT
RETAIN AS LEGACY CONTRACT
RETIRE SUBJECT TO SEPARATE AUTHORITY
INSUFFICIENT EVIDENCE

No legacy replay capability is retired by W7-M6.

7. Certified-Surface Authority

The following are candidate W7-M6 implementation surfaces.

Surface	Permitted purpose
chorais/runtime/replay_harness.py	Error/termination replay consumption
chorais/runtime/replay_contract.py	Additive replay contract integration
chorais/runtime/accepted_output_journal.py	Existing record retrieval and integrity compatibility
chorais/runtime/trace_governance.py	Governance evidence correlation
chorais/runtime/institutional_provenance.py	Existing provenance compatibility
chorais/runtime/stage_executor.py	Assessment only unless a specific additive integration is proven necessary
Pre-edit requirements

For every proposed edit, Zed SHALL verify:

Exact current path.
Complete SHA-256.
XM8 membership.
M7 pin status.
Frozen-contract status.
Minimum required change.
Existing evidence contract.
Regression requirements.
Authority basis.
Restricted surfaces

No modification is authorised to:

Provider transports.
Registry stewardship APIs.
Chord grammar/parser.
Tool execution machinery.
Retry engines.
Recovery infrastructure.
Stage or graph routing selection.
CCE engine.
Unrelated EMR records.

The listed candidate surfaces are not blanket modification permission.

If an additional protected surface is required, Zed SHALL stop and return the minimum certified-surface request.

8. Pre-Implementation Checklist
W7-M6-IMP01..IMP16
Gate	Required evidence
IMP01	W7-M5 and MVP-R2 acceptance recorded
IMP02	Pre-M6 regression acceptance recorded
IMP03	Current HEAD and working tree attributed
IMP04	XM8 baseline independently verified
IMP05	Sixteen attributed XM8 discrepancies reconciled
IMP06	M7 and DS18 preservation failures attributed
IMP07	x7t fixture disposition recorded
IMP08	Existing ErrorTerminationRecord contract verified
IMP09	Replay-harness entry point identified
IMP10	Governance replay boundary specified
IMP11	Journal identity and integrity specified
IMP12	Causal-chain reconstruction specified
IMP13	RQ-5 compatibility assessment prepared
IMP14	Exact certified-surface digests verified
IMP15	Targeted regression baseline recorded
IMP16	No excluded implementation required

16/16 PASS before behavioural edits.

9. W7-M6 Acceptance Gates
W7-M6-AC01..AC24
Gate	Mandatory acceptance
AC01	ErrorTerminationRecord consumed by actual replay harness
AC02	Record schema version verified
AC03	Canonical error identity preserved
AC04	Original diagnostic identity preserved
AC05	Origin subsystem preserved
AC06	Causal chain reconstructed
AC07	Severity preserved
AC08	Handling disposition preserved
AC09	Termination kind and reason preserved
AC10	Transition-selection evidence preserved
AC11	Historical governance evidence preserved
AC12	Current governance revalidation enforced
AC13	Journal digest verified
AC14	Same-record idempotency preserved
AC15	Conflicting record rejected
AC16	Tampered record rejected
AC17	Missing record rejected
AC18	Cross-execution identity mismatch rejected
AC19	Zero provider/tool calls
AC20	Zero Registry/CSP rediscovery
AC21	Legacy EMR and collective-outcome replay compatible
AC22	RQ-5 compatibility assessment complete
AC23	Targeted regression and governance compatibility pass
AC24	XM8/M7 drift fully attributed

W7-M6-AC01..AC24 require 24/24 PASS.

10. Executable Replay Fixtures
W7-M6-F01..F32
Fixture	Scenario	Expected result
F01	Recorded provider error	Same canonical identity
F02	Recorded tool error	Same original diagnostic identity
F03	Recorded stage error	Correct stage attribution
F04	Nested causal chain	Exact causal references
F05	Handled error	Handling evidence preserved
F06	Unhandled error	Unhandled disposition preserved
F07	Governance refusal	Historical refusal preserved
F08	Current replay refusal	Reuse blocked
F09	Stage transition selected	Same transition identity
F10	Unmatched error	Same termination
F11	Critical governance error	Terminal classification preserved
F12	Valid collective deadlock	Not converted into execution error
F13	Versioned ErrorTerminationRecord	Valid schema
F14	Same record replayed twice	Idempotent
F15	Same identity, changed payload	Conflict
F16	Tampered payload	Integrity failure
F17	Missing record	Explicit failure
F18	Cross-execution record	Isolation failure
F19	Missing stage identity	Fail-closed
F20	Missing causal reference	Accepted absence semantics
F21	Provider spy	Zero calls
F22	Tool spy	Zero calls
F23	Registry spy	Zero rediscovery
F24	CSP spy	Zero reselection
F25	Recorded transition evidence	Same selection reason
F26	M4 priority evidence	Same effective priority
F27	M5 model attribution	Preserved without new resolution
F28	M1 governance evidence	Historical/current separation
F29	Legacy accepted-output replay	Compatible
F30	WS6-D collective-outcome replay	Compatible
F31	RQ-5 collective-result compatibility	Explicit assessment result
F32	Production CLI recorded replay	No regression

All 32 fixtures SHALL contain executable assertions.

F31 may establish a documented legacy compatibility limitation, but SHALL NOT falsely claim an unimplemented replay pathway is executable.

11. Negative-Path Acceptance
W7-M6-NEG01..NEG12
Gate	Required rejection
NEG01	Unsupported record version
NEG02	Tampered digest
NEG03	Conflicting record identity
NEG04	Missing record
NEG05	Cross-execution mismatch
NEG06	Missing mandatory stage identity
NEG07	Invalid canonical error identity
NEG08	Invalid termination classification
NEG09	Governance refusal bypass attempt
NEG10	Provider reinvocation attempt
NEG11	Registry rediscovery attempt
NEG12	Historical evidence substitution

Each negative path SHALL assert a specific typed failure.

12. Regression Policy

W7-M6 is a normal behavioural milestone.

Mandatory targeted populations
W7-M1 governance evidence.
W7-M2 taxonomy.
W7-M3 error termination.
W7-M4 routing evidence.
W7-M5 model attribution.
MVP-R1 CLI replay.
MVP-R2 production conformance.
WS-3 binding.
WS5-A/B/C.
WS6-C/D.
EMR journal and replay.
Governance and refusal.
XM8 lockdown and M7 pins.
Full suite

The accepted pre-M6 full-unit baseline is:

11,575 passed / 4 attributed failures / 12 skipped / 373 subtests.

The next mandatory full suite remains W7-M7.

No additional full-unit run is required solely because W7-M6 completes, unless an authorised parser-regeneration cycle or material compatibility correction requires it.

13. W7-M6 Risk and Rollback
W7-M6-R01..R12
Risk	Required control
R01	Journal lookup mistaken for harness replay
R02	Historical governance overwritten
R03	Error identity lost
R04	Causal chain fabricated
R05	Termination semantics changed
R06	Provider reinvocation
R07	Registry rediscovery
R08	Legacy replay incompatibility
R09	RQ-5 retirement without authority
R10	XM8 drift
R11	M7 pin mismatch
R12	Recovery/retry scope expansion
Rollback

If implementation cannot remain within authorised scope:

Stop.
Preserve failure evidence.
Preserve the changed-surface diff.
Restore only authorised M6 changes to the verified pre-M6 baseline.
Preserve additive governance records.
Recompute protected digests.
Run M5 and legacy replay regression.
Return for Authority.

No destructive reset or historical rewrite is authorised.

14. W7-M6 Deliverables

M6-D01: Opening and Certified-Surface Compliance.
M6-D02: ErrorTerminationRecord Replay Contract.
M6-D03: Replay-Harness Integration.
M6-D04: Governance Replay Separation.
M6-D05: Error and Causal Reconstruction.
M6-D06: Transition and Termination Evidence.
M6-D07: Journal Identity and Integrity.
M6-D08: RQ-5 Compatibility Assessment.
M6-D09: W7-M6-AC01..AC24 Matrix.
M6-D10: W7-M6-F01..F32 Fixture Evidence.
M6-D11: W7-M6-NEG01..NEG12 Evidence.
M6-D12: Legacy Compatibility.
M6-D13: Targeted Regression and XM8 Drift.
M6-D14: Residual Qualifications and W7-M7 Dependencies.
M6-D15: Final Milestone Recommendation.

15. Milestone-End Checkpoint

Zed SHALL:

Complete IMP01..IMP16.
Complete AC01..AC24.
Execute F01..F32.
Execute NEG01..NEG12.
Complete RQ-5 assessment.
Run targeted regression.
Reconcile XM8/M7 drift.
Produce M6-D01..D15.
Record the milestone additively.
Return GREEN / AMBER / RED.
Request CONTINUE / HOLD / RETURN / STOP.
STOP before W7-M7.

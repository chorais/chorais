# AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01

Recorded verbatim in programme history upon issue per instrument §19 (Authority instruments: `.fugue/history/CHORAIS-MVP-ER/programme-history/`). Recorded by the Executor (Zed) on 2026-12-15; text below is the Authority instrument as delivered, unmodified.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01
Authority Commission and Disposition
WS5-B Parallel Persona Participation, Level-S Dependency Realisation and Participant-Scope Reconsideration

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Implementation phase: WS5-B
Classification: Workstream opening, dependency review and bounded implementation commission
Status: DRAFT FOR AUTHORITY ISSUE

Predecessor: WS5-A, Accepted and Closed with Carried Concerns
Realisation baseline: R4 RUNTIME-REALISED
Successor: WS-6, not opened

1. Purpose

The Authority commissions WS5-B to establish that Chord-authored personas can participate in the accepted WS-4 parallel execution and coordination model.

WS5-B SHALL:

Consume the accepted WS5-A persona-execution contract.
Resolve the WS-5 dependency-review obligation associated with R-17.
Reconsider C-7b's expected-participant-set concern.
Implement bounded Level-S parallel persona participation.
Preserve participant identity and authored persona attribution.
Preserve existing join strategies.
Support governed participant-result consumption.
Preserve failure, refusal, cancellation and timeout semantics.
Demonstrate actual canonical Chord execution.
Return acceptance and residual-concern evidence.

WS5-B SHALL NOT implement cluster cognition or consensus.

2. Formal Opening

The Authority establishes:

WS5-B: OPEN FOR DEPENDENCY REVIEW AND IMPLEMENTATION PLANNING UPON ISSUE.

The existing tranche remains:

CHORAIS-MVP-ER-01

No new programme or tranche is created.

Implementation boundary

Behavioural implementation SHALL commence only after WS5-B0 passes and any required certified-surface determinations have been issued.

The Authority does not grant blanket permission to modify parallel execution machinery.

3. Mandatory Entry Gate: WS5-B0

Before behavioural implementation, Zed SHALL complete the following checklist.

ID	Entry requirement
B0-01	Verify CHORAIS-MVP-ER-01 remains OPEN AND ACTIVE
B0-02	Verify WS5-A closure and accepted R4 baseline
B0-03	Record repository HEAD and working-tree state
B0-04	Verify the current XM8 manifest and pinned-file digests
B0-05	Inspect WS-4 coordination and participant contracts
B0-06	Inspect WS5-A persona dispatch and governance
B0-07	Complete R-17 dependency review
B0-08	Complete C-7b reconsideration
B0-09	Identify certified and excluded implementation surfaces
B0-10	Review all thirteen standing pauses
B0-11	Establish the permitted implementation surface schedule
B0-12	Verify grammar/parser invariance
B0-13	Establish targeted regression baseline
B0-14	Establish evidence and recording locations
B0-15	Return required Authority decision inputs
Opening determination

Zed SHALL record one of:

PASS
PASS WITH CONDITIONS
BLOCKED
REQUIRES AUTHORITY

Behavioural implementation requires PASS and resolution of any applicable Authority-reserved conditions.

Required opening record

WS5-B-OPENING-AND-DEPENDENCY-RECONCILIATION-01.md

4. R-17: Level-S Participant Work
4.1 Authority direction

R-17 SHALL be consumed as a mandatory WS5-B implementation dependency.

WS5-A has satisfied the single-persona prerequisite.

WS5-B SHALL address the remaining Level-S parallel-persona obligation.

Required capabilities
Persona execution as a Level-S participant.
Participant-qualified identity.
Authored persona identity preservation.
Correct participant result attribution.
Join eligibility.
Governance admission.
Failure and refusal.
Timeout and cancellation.
Deterministic replay.
Closure boundary

R-17 SHALL remain OPEN until its complete accepted Level-S requirements are demonstrated.

The Executor SHALL recommend closure only after successful WS5-B acceptance.

No automatic concern closure is authorised.

5. C-7b: Expected Participant-Set Reconsideration

The Authority confirms:

C-7b: OPEN, RECONSIDERATION REQUIRED DURING WS5-B0.

Zed SHALL investigate whether existing participant-scope rules adequately govern parallel persona participants.

Mandatory questions
Can the expected participant population be determined from accepted Chord source?
Can an unexpected participant enter a join?
Are missing participants detected?
Are abandoned participants distinguished?
Can participant identities be reconstructed from join evidence?
Are selected results restricted to eligible participants?
Is additional authoring syntax genuinely necessary?
Required recommendation

Zed SHALL recommend:

EXISTING CONTRACT SUFFICIENT
EXISTING CONTRACT SUFFICIENT WITH CONDITIONS
NARROW EXTENSION REQUIRED
SEPARATE LANGUAGE COMMISSION REQUIRED

No new expected-participant-set syntax is authorised.

C-7b remains under its existing FCQR ownership.

6. WS5-B Implementation Scope
6.1 Persona participant execution

The existing WS5-A persona execution pathway SHALL be reused.

A parallel persona participant SHALL retain:

Authored name and version.
Supported cognition configuration.
Resolved provider identity.
Governance context.
Execution result.
Provenance.
Replay attribution.

No synthetic replacement persona identity is permitted.

6.2 Existing WS-4 coordination

WS5-B SHALL consume the existing coordinator.

The following strategies SHALL be assessed:

Strategy	Required behaviour
ALL	All eligible participants accounted for
FIRST	Accepted first-completion semantics preserved
ANY	Eligible winner selected
QUORUM	Required eligible participant threshold respected
NAMED	Existing named-participant contract preserved

No new join strategy or coordinator selection algorithm is authorised.

6.3 Join-result binding

Eligible persona results SHALL enter the existing WS-3 joins. reference model.

The Executor SHALL NOT introduce:

A persona-specific result resolver.
A second binding namespace.
A competing participant-selection mechanism.
Raw runtime-state exposure.

7. Failure, Refusal and Cancellation

WS5-B SHALL preserve the distinction between:

Successful participant.
Failed participant.
Governance-refused participant.
Cancelled participant.
Abandoned participant.
Late participant.
Join-selected participant.
Mandatory safety rule

A participant that is failed, refused, abandoned or late SHALL NOT silently become a successful selected-result value.

Governance refusal SHALL remain attributable to the actual authored persona.

No prohibited provider execution may occur.

8. Parallel Persona Acceptance Matrix
ID	Test	Required outcome
PP-01	Two parallel personas	Both execute through existing PersonaExecutor
PP-02	Authored identity	Both identities and versions preserved
PP-03	Provider resolution	Correct provider per participant
PP-04	Governance admission	Admission evaluated independently
PP-05	ALL	Correct complete participant population
PP-06	FIRST	Accepted first-completion behaviour
PP-07	ANY	Correct eligible winner
PP-08	QUORUM	Correct eligible threshold
PP-09	NAMED	Correct named-participant behaviour
PP-10	Participant failure	Failure attributable
PP-11	Governance refusal	Refused participant excluded
PP-12	Timeout	Accepted timeout semantics
PP-13	Cancellation	No cancelled participant leakage
PP-14	Late result	Late participant excluded
PP-15	Join evidence	Selection and merge-order evidence preserved
PP-16	joins. binding	Eligible persona result consumed
PP-17	CLI output	Selected result returned
PP-18	Replay	Deterministic decision attribution
PP-19	Unsupported configuration	Loud failure
PP-20	Existing WS-4 behaviour	No regression

All twenty tests SHALL be assessed individually.

A test requiring additional authority SHALL be marked BLOCKED, not PASS.

9. End-to-End Acceptance

The Executor SHALL provide complete .chord fixtures demonstrating:

E2E-B1: Parallel ALL

Two authored personas execute concurrently and their eligible results are consumed.

E2E-B2: ANY

Two personas execute with different deterministic completion times.

The accepted winner is returned through joins..

E2E-B3: QUORUM

Three personas participate in a quorum decision.

Only eligible selected results are published.

E2E-B4: Governance refusal

One participant is refused.

The refusal is attributable and does not become a successful join result.

E2E-B5: Timeout and late result

The accepted timeout and late-result exclusions are demonstrated.

E2E-B6: Downstream consumption

A subsequent stage consumes the selected persona result and publishes it through the canonical OUTPUTS contract.

Evidence requirement

Each mandatory scenario SHALL exercise actual Chord source through the canonical runtime.

Component-only coordinator tests are insufficient for R4 acceptance.

10. Provider and Materialisation Compatibility

WS5-B SHALL reuse the accepted WS5-A provider and materialisation contracts.

The Executor SHALL preserve:

Mock/injectable provider conformance.
Actual resolved provider identity.
Existing governance admission.
Persona-specific content structure.
Existing response validation.
Common result metadata.
WS-3 typed binding.
Explicit materialisation failures.

The following remain outside WS5-B:

Provider/model authoring language changes.
CIET-owned IOValidator redesign.
General provider registry redesign.
Frozen tool-layer corrections under R-27.

11. Certified-Surface Authority

The WS5-A certified-surface exception does not automatically extend to parallel-persona implementation.

Zed SHALL identify:

Exact parallel dispatch surfaces.
Coordinator interaction points.
Frozen API dependencies.
Existing certified-surface exclusions.
Required governance changes.
Proposed modifications.
Mandatory rule

Any excluded certified surface requires a separate narrow Authority determination before modification.

The opening assessment SHALL return the proposed certified-surface schedule.

No general cluster or coordinator unfencing is authorised.

12. XM8 Preservation

The accepted WS5-A re-freeze is the starting baseline.

Manifest SHA-256:

761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab

Membership: 398.

Zed SHALL:

Verify current manifest and file digests.
Identify proposed pinned-surface modifications.
Record pre-change digests.
Maintain an attributable interim drift ledger.
Run relevant lockdown checks during implementation.
Stop on unexplained drift.
Prepare a separate re-freeze request.
Execute re-freeze only under Authority.

No manifest modification is authorised by this commission.

13. Efficient Regression and Test Scheduling
13.1 Authority determination

The Authority adopts a tiered regression strategy for WS5-B.

The full unit suite SHALL ordinarily be run once at the final workstream closure-review gate, rather than after every implementation increment.

This does not waive regression obligations.

13.2 Tier 1: During implementation

Run focused tests after relevant changes.

Examples:

Persona participant tests.
WS5-A compatibility tests.
WS-4 coordinator tests.
WS-3 binding tests.
Provider and governance tests.
Relevant negative-path tests.
Requirement

Every modified behaviour must have targeted passing evidence before its implementation gate is considered complete.

13.3 Tier 2: At major integration gates

Run the broader relevant test populations:

Parallel-persona integration.
WS5-A persona compatibility.
WS-4 coordination.
WS-3 join-result binding.
Chord sanity.
XM8 lockdown.

These are required at the relevant integration and preservation gates.

13.4 Tier 3: Final closure review

Run:

pytest tests/unit -q


The Executor SHALL use the repository's accepted environment and command conventions.

The full unit suite SHALL be run against the final implementation baseline.

Mandatory closure requirements
No unexplained new failures.
Existing skips attributable.
Test counts reconciled.
Accepted WS5-A baseline preserved.
Chord sanity green.
XM8 fully reconciled.
End-to-end conformance green.
13.5 Exception conditions

The Executor SHALL run the full unit suite earlier if:

A broad shared runtime contract changes.
A frozen or certified API is modified.
Targeted tests reveal an unexplained regression.
Governance or refusal integrity is uncertain.
An Authority stop condition requires broader verification.
A specific Authority act mandates the full suite.
Final rule

The full unit suite is deferred for efficiency, not waived.

14. Documentation Designators

WS5-B SHALL assess additive updates to:

docs/examples-matrix.md
docs/walkthrough-matrix.md
docs/tutorials-matrix.md

Required topics:

Parallel personas.
ALL/FIRST/ANY/QUORUM.
Participant-qualified results.
Governance refusal.
Timeout and cancellation.
Join-selected persona output.
Parallel-persona troubleshooting.

Existing DOC-WT-006 and DOC-TUT-009 remain EVIDENCE-PENDING until supported by accepted evidence.

No full tutorial generation is authorised.

15. Future Concerns

The Executor SHALL preserve:

Concern	WS5-B treatment
R-17	Mandatory Level-S implementation and closure assessment
C-7b	Mandatory participant-scope reconsideration
RC-WS5A-P-1..4	Existing destinations preserved
RC-WS5A-TOOL-BINDING-01	OPEN, R-27; no frozen tool-layer implementation
RC-WS3D-1	Runtime Resilience, excluded
RC-I11-1 / RC-P4-1	ECOS-J, excluded
RC-WS3C-3	Maintenance triage, excluded
RC-FCP-1B	Existing FCQR destination preserved

No concern may be silently closed or reassigned.

16. Required Deliverables

B-D1: Opening and Dependency Reconciliation.

B-D2: R-17 Level-S Scope Assessment.

B-D3: C-7b Reconsideration Report.

B-D4: Certified-Surface and Permitted-Modification Schedule.

B-D5: Persona Participant Carriage and Dispatch Report.

B-D6: WS-4 Coordination Compatibility Report.

B-D7: Governance, Failure and Cancellation Evidence.

B-D8: Join-Result Binding and Output Evidence.

B-D9: PP-01..PP-20 Acceptance Matrix.

B-D10: E2E-B1..B6 Execution Evidence.

B-D11: Fixtures and Chord Sanity Report.

B-D12: Tiered Regression and XM8 Preservation Report.

B-D13: Documentation Designator Updates.

B-D14: Residual Concerns and Successor Routing.

B-D15: Authority Completion Recommendation.

17. WS5-B Acceptance Gates

Gate	Requirement
WS5-B0	Opening dependencies and authority verified
WS5-B1	Persona participant identity and carriage
WS5-B2	Existing WS-4 coordination consumed
WS5-B3	ALL/FIRST/ANY/QUORUM/NAMED compatibility
WS5-B4	Governance, refusal and failure integrity
WS5-B5	Cancellation, timeout and late-result integrity
WS5-B6	Join-selected persona result binding
WS5-B7	End-to-end Chord execution
WS5-B8	Provenance, determinism and replay
WS5-B9	Fixtures and targeted regression
WS5-B10	Documentation and concern preservation
WS5-B11	Final full regression and XM8 closure readiness
Acceptance rule

All mandatory gates must be satisfied before WS5-B can be recommended for final closure.

WS5-B11 is a final closure-review gate, not a per-commit implementation requirement.

18. Stop Conditions

Zed SHALL stop and return to the Authority if:

Cluster cognition or consensus becomes implicated.
A new join strategy is necessary.
Existing coordinator semantics must change.
An excluded certified surface requires unauthorised modification.
Grammar or parser changes become necessary.
A new provider or binding resolver is required.
Governance refusal can leak into successful output.
Late or cancelled participants become selected results.
Authored persona identity is lost.
Unexplained XM8 drift appears.
A standing pause prohibits the work.
A new Fugue working surface is required without approval.
A regression cannot be attributed or resolved.
R-17 or C-7b ownership would change without authority.

19. Recording Requirements

WS5-B SHALL use the operational FM-M8 workstream lifecycle.

Session log:

.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md

Working State:

.fugue/state/CHORAIS-MVP-ER/active-tranche.md

Execution evidence:

tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/

Authority instruments:

.fugue/history/CHORAIS-MVP-ER/programme-history/

All substantial evidence SHALL be cited by exact path and stable locator.

No new .fugue/work/ population is authorised by default.

20. Completion Recommendation

Zed SHALL recommend one of:

PASS
PASS WITH RESIDUAL CONCERNS
RETURN FOR CORRECTION
BLOCKED

The report SHALL distinguish:

Implemented parallel-persona scope.
R-17 satisfaction.
C-7b reconsideration outcome.
Governance and refusal integrity.
Join-result correctness.
End-to-end evidence.
Replay and provenance.
Regression and preservation.
Documentation readiness.
Remaining Authority decisions.

No self-certification of WS5-B closure is permitted.

21. Final Authority Direction

The Authority commissions WS5-B for bounded parallel-persona realisation, subject to its mandatory opening gates.

WS5-B: OPEN FOR DEPENDENCY REVIEW AND IMPLEMENTATION PLANNING UPON ISSUE.

BEHAVIOURAL IMPLEMENTATION: OPENING-GATED.

R-17: MANDATORY WS5-B OBLIGATION.

C-7b: MANDATORY RECONSIDERATION.

WS5-A: ACCEPTED AND CLOSED.

WS-4 COORDINATION: REUSED, NOT REPLACED.

FULL UNIT REGRESSION: FINAL CLOSURE-REVIEW GATE BY DEFAULT.

TARGETED REGRESSION: MANDATORY THROUGHOUT IMPLEMENTATION.

XM8 RE-FREEZE: SEPARATE AUTHORITY REQUIRED.

THIRTEEN STANDING PAUSES: RETAINED.

WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01
Classification: BOUNDED IMPLEMENTATION, OPENING-GATED
WS5-B: FORMALLY OPENED UPON ISSUE
Implementation: SUBJECT TO WS5-B0
Full regression policy: TIERED, FINAL CLOSURE-REVIEW RUN
Remote push: NOT AUTHORISED

End of Authority Commission.

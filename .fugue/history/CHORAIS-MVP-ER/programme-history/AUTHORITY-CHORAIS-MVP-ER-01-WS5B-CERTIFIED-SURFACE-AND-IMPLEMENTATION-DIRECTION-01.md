AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01
Authority Disposition: WS5-B Opening Acceptance, Certified Parallel-Persona Surfaces, Level-S Implementation and WS5-C Scope Preservation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-B, Parallel Persona Participation
Classification: Opening acceptance, bounded certified-surface determination, implementation direction and future-scope preservation
Status: DRAFT FOR AUTHORITY ISSUE

Governing commission:
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01

Predecessor: WS5-A, ACCEPTED AND CLOSED WITH CARRIED CONCERNS

Evidence:
WS5-B-OPENING-AND-DEPENDENCY-RECONCILIATION-01.md

1. Purpose

The Authority considers the completed WS5-B0 opening assessment.

This disposition determines:

Acceptance of WS5-B0.
The certified implementation surfaces required for parallel-persona execution.
R-17 Level-S implementation boundaries.
C-7b participant-scope reconsideration.
WS-3 and WS-4 compatibility obligations.
XM8 preservation requirements.
Persona-materialisation findings and potential WS5-C scope.
The conditions for commencing WS5-B behavioural implementation.

No general cluster-cognition, provider or language implementation authority is granted.

2. WS5-B0 Opening Acceptance

The Authority ACCEPTS WS5-B0 AS PASS WITH CONDITIONS.

The Executor reports:

Requirement	Result
B0-01..B0-15	ALL EVIDENCED
Targeted baseline	49 + 120 tests passing
XM8 lockdown	3 passed, 404 subtests, zero failures
Chord sanity	149/149
Manifest membership	398
Manifest digest	761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab
Behavioural implementation	Not commenced

The sole opening condition is the certified-surface determination provided below.

Determination

WS5-B0: ACCEPTED.

WS5-B1..B11: AUTHORISED TO PROCEED WITHIN THE APPROVED SURFACE SCHEDULE.

3. Certified-Surface Determination
3.1 Primary ruling

The Authority AUTHORISES A NARROW PARALLEL-PERSONA CERTIFIED-SURFACE EXCEPTION.

The exception permits only the implementation necessary to connect Chord-authored persona participants to the existing WS-4 parallel execution and WS-3 join-result contracts.

It does not lift the general certified-surface pause.

3.2 Permitted implementation surfaces
Surface	Authorised modification
chord/ir/effective_builder.py	Preserve authored Level-I persona-row carriage
chorais/runtime/stage_executor.py	Dispatch Level-I persona rows through the accepted WS5-A persona pathway
chorais/runtime/runtime_loop.py	Record flush-locus join results through the existing WS3-B contract
Conditions

For each modified surface, Zed SHALL:

Verify its current digest.
Identify the exact function or code region.
Record the original certified-surface restriction.
Identify the minimum necessary change.
Preserve existing non-persona behaviour.
Record attributable XM8 drift where applicable.
Execute targeted conformance tests.

The permission is purpose-limited.

Listing a file does not authorise unrelated modifications within that file.

3.3 Verification-only surfaces

The following SHALL remain read-only under this determination:

chorais/scena/ast.py
chord/ir/builder.py

Zed SHALL investigate whether _extract_parallel_qualifier and its body-fallback behaviour preserve persona-stage authoring correctly.

If a behavioural correction is required in either file, Zed SHALL stop that activity and return a narrowly scoped Authority decision input.

No parser or grammar change is authorised.

3.4 Protected implementation boundaries

The following SHALL remain unchanged:

chorais/runtime/parallel_coordinator.py
chord/bootstrap/run_chord.py
chorais/runtime/persona_executor.py
chorais/runtime/context_builder.py
Chord grammar and generated parser.
Frozen provider and tool contracts.

The existing WS5-A provider and admission pathways remain authoritative.

4. Level-I Persona Participant Realisation

The Authority authorises the smallest implementation required for Level-I persona participation.

Mandatory behaviour
Chord-authored persona rows SHALL survive lowering.
Authored persona identity and version SHALL remain intact.
Supported cognition configuration SHALL remain intact.
Provider selection SHALL use the accepted WS5-A contract.
Governance admission SHALL occur before execution.
Persona execution SHALL delegate to the existing PersonaExecutor.
Results SHALL retain participant attribution.
Failures SHALL remain explicit.
Unsupported participant kinds SHALL retain their existing loud-failure behaviour.
Acceptance gate

WS5-B1: Level-I persona rows execute through the existing persona engine without introducing a second execution mechanism.

5. Level-S Persona Execution

The Authority accepts the opening finding that the existing deferred-flush work callable is stage-kind agnostic.

WS5-B SHALL reuse that mechanism.

Required evidence
Persona stage identity survives deferral.
The existing WS5-A dispatcher executes the persona.
Provider admission remains effective.
The participant result is attributable.
The participant participates in the accepted coordination decision.
No synthetic persona identity is introduced.
Mandatory restriction

WS5-B SHALL NOT replace the existing WS-4 deferred-work execution mechanism.

Any proposed change to coordinator selection requires separate Authority approval.

6. Flush-Locus Join-Result Recording

The Authority authorises the minimum change necessary to extend the existing WS3-B join-result recording contract to the applicable flush locus.

Required behaviour
Eligible persona results are identified.
Participant identity is preserved.
Selected results remain distinguishable from non-selected results.
Failed and refused participants are not presented as successful.
Late and cancelled participants remain subject to existing eligibility rules.
Join evidence is recorded.
Eligible results become available through the accepted joins. reference domain.
Downstream stages can consume selected results.
Declared composition outputs can publish the selected result.
Mandatory safeguard

No second join-result store, resolver or eligibility algorithm is authorised.

Acceptance gate

WS5-B6: Flush-locus persona results are recorded and consumed through the existing WS3-B contract.

7. R-17 Level-S Participant Work
Determination: CONSUME, IMPLEMENT AND PRESERVE ORIGINAL SCOPE

The Authority confirms that R-17 is a mandatory WS5-B dependency.

WS5-A has established the single-persona prerequisite.

WS5-B SHALL now demonstrate Level-S persona participation.

However, the original R-17 description concerns Level-S participant and tool work.

The Executor SHALL preserve that historical scope.

Closure requirements

R-17 may be recommended for closure only when:

The original Level-S requirements are inventoried.
Persona participation is demonstrated.
Existing tool-work obligations are reconciled.
Join and participant evidence is complete.
Remaining requirements are either satisfied or separately dispositioned.
The Authority explicitly accepts closure.

R-17 remains OPEN throughout implementation.

8. C-7b Expected Participant-Set Reconsideration
Determination: EXISTING CONTRACT SUFFICIENT WITH CONDITIONS

The Authority accepts the WS5-B0 recommendation as the implementation-design direction.

No new expected-participant-set declaration is required for the initial WS5-B scope.

Mandatory conformance

Zed SHALL demonstrate:

ID	Requirement
C7B-01	Expected participant population is determinable
C7B-02	Unexpected participants cannot silently enter a join
C7B-03	Missing participants are detected or explicitly classified
C7B-04	Abandoned participants remain distinguishable
C7B-05	Participant identity is attributable
C7B-06	Join eligibility is preserved
C7B-07	Selected results reflect the accepted participant population

If these requirements cannot be satisfied using existing contracts, Zed SHALL return for Authority adjudication.

Continuing status

C-7b: OPEN UNDER FCQR STREAM G.

The reconsideration trigger has been honoured, but closure requires implementation evidence and a separate Authority determination.

No new participant-set syntax is authorised.

9. Existing WS-4 Coordination

WS5-B SHALL preserve the accepted coordination strategies.

Strategy	Mandatory evidence
ALL	Correct eligible participant accounting
FIRST	Accepted first-completion behaviour
ANY	Correct eligible selection
QUORUM	Threshold and selected-result integrity
NAMED	Existing named-participant contract

The implementation SHALL also preserve:

Timeout behaviour.
Cancellation.
Late-result exclusion.
Failure attribution.
Governance refusal.
Merge ordering.
Deterministic replay.

The accepted WS-4 coordinator SHALL remain unchanged.

10. WS5-B Acceptance Gates

The following remain mandatory.

Gate	Required outcome
WS5-B1	Level-I persona carriage and dispatch
WS5-B2	Existing WS-4 coordination consumed
WS5-B3	ALL/FIRST/ANY/QUORUM/NAMED compatibility
WS5-B4	Governance and failure integrity
WS5-B5	Cancellation, timeout and late-result integrity
WS5-B6	Flush-locus join-result binding
WS5-B7	End-to-end Chord execution
WS5-B8	Provenance, determinism and replay
WS5-B9	Fixtures and targeted regression
WS5-B10	Documentation and concern preservation
WS5-B11	Final regression and XM8 closure readiness

The existing PP-01..PP-20 and E2E-B1..B6 acceptance populations remain binding.

No gate may be weakened merely because implementation is difficult.

11. Tiered Regression

The Authority reconfirms the WS5-B tiered testing policy.

During implementation

Run targeted tests for:

Persona carriage.
Parallel dispatch.
WS-4 coordination.
WS-3 joins.
Governance.
Failure and refusal.
Provider resolution.
Integration gates

Run:

Chord sanity.
Parallel-persona end-to-end tests.
Relevant WS5-A regression.
Relevant WS-4 regression.
XM8 lockdown.
Final closure review

Run the full unit suite once against the final implementation baseline.

An earlier full run is required only where a standing stop condition, broad contract change or unexplained regression justifies it.

The full regression obligation is deferred, not waived.

12. XM8 Preservation

The Authority confirms the WS5-A accepted manifest baseline:

761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab

Membership: 398.

Zed SHALL:

Verify each protected surface before modification.
Establish attributable drift-ledger entries.
Record original and resulting digests.
Run applicable lockdown checks.
Reconcile every discrepancy.
Stop on unexplained drift.
Prepare the consolidated WS5-B re-freeze request.
Obtain separate Authority before changing the manifest.

No automatic re-pin or membership change is authorised.

13. Persona Materialisation: Potential WS5-C Scope
13.1 Authority recognition

The Authority recognises the WS5-B0 materialisation findings as a legitimate future architectural concern.

The findings identify:

Schema-less personas may return raw provider text under the accepted opaque_text fallback.
Schema-declaring personas may receive JSON wrapped in Markdown fences.
The current materialiser rejects such fenced responses explicitly.
Authored io_schema is not carried into the provider request as an output-format instruction.
Structured materialisation is limited to the accepted declared fields.
Validation integration remains related to CIET ownership.

These findings do not invalidate WS5-A's accepted materialisation contract.

13.2 Proposed phase

The Authority designates:

WS5-C: Persona Response Materialisation and Structured Cognition Output Fidelity

as a POTENTIAL FUTURE WS-5 PHASE.

This is a scope candidate only.

WS5-C is not opened or commissioned by this disposition.

Proposed objectives

A future WS5-C assessment SHOULD investigate:

io_schema carriage into cognition requests.
Provider-facing structured-output instructions.
Common persona result-envelope consistency.
Persona-specific schema validation.
Markdown-fenced JSON handling.
Schema-less response behaviour.
Structured result provenance.
Compatibility with WS-3 bindings and CLI output.
CIET IOValidator integration.
13.3 Proposed WS5-C options
Option	Determination
A: Authoring guidance	ADOPT as current guidance
B: Prompt-side io_schema carriage	INVESTIGATE FOR WS5-C
C: Fence-tolerant parsing	DEFER, NOT AUTHORISED
D: Default structured projection	DEFER, NOT AUTHORISED
Design principle

Where a persona declares an output schema, the future architecture should ensure that the provider receives an appropriate output-format instruction and that the returned value is validated against the accepted schema.

This is a future design objective, not an implemented contract.

13.4 Future-concern recording

Zed SHALL inspect existing concerns for equivalent materialisation obligations.

Particular attention SHALL be given to:

RC-WS5A-P-3

which already carries the CIET IOValidator integration dependency.

The Executor SHALL:

Determine whether the WS5-C proposal is fully covered by an existing concern.
Distinguish provider-request schema carriage from response validation.
Avoid duplicating CIET-owned obligations.
Preserve the WS5-B0 evidence.
Record WS5-C as a proposed commissioning destination.
Return any required new concern for Authority allocation.

No new future-concern identifier is automatically created.

14. WS5-C Acceptance Designators

The following are proposed future acceptance requirements.

ID	Requirement
MC-01	Authored io_schema survives runtime carriage
MC-02	Provider receives appropriate output-format instruction
MC-03	Provider request remains attributable
MC-04	Valid structured response materialises
MC-05	Persona-specific fields remain intact
MC-06	Missing required fields fail explicitly
MC-07	Invalid field types fail explicitly
MC-08	Markdown-fenced JSON behaviour is explicitly determined
MC-09	Schema-less fallback remains contractually defined
MC-10	Governance refusal cannot become successful materialisation
MC-11	Existing WS-3 binding remains authoritative
MC-12	CLI structured output preserves types
MC-13	Provenance and replay remain attributable
MC-14	CIET ownership and validation boundaries preserved
MC-15	No competing materialisation engine introduced

These requirements are proposed, not accepted implementation tests.

15. WS5-B Implementation Boundaries
Permitted
Level-I persona carriage.
Existing PersonaExecutor dispatch.
Existing WS-4 coordination integration.
Flush-locus WS3-B join recording.
Additive tests and fixtures.
Documentation-designator updates.
Attributable XM8 drift recording.
Not authorised
Cluster cognition.
Consensus or arbitration.
New join strategies.
Coordinator redesign.
New Chord syntax.
Grammar or parser modification.
Provider transport redesign.
PersonaExecutor materialisation changes.
IOValidator redesign.
Markdown-fence parsing changes.
Default structured projection.
General frozen API changes.
System Probe modification.
Runtime Resilience implementation.
16. Stop Conditions

Zed SHALL stop the affected work if:

A certified surface outside §3 requires modification.
The contingent verification-only surfaces require behavioural changes.
Cluster execution becomes implicated.
The existing coordinator requires replacement.
Grammar or parser changes become necessary.
Persona governance cannot be preserved.
Participant identity is lost.
Join eligibility is weakened.
A refused participant becomes successful output.
An unexpected participant enters a join without attribution.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the proposed activity.
Persona materialisation requires an unauthorised change.
A future concern must be reassigned without Authority approval.

The Executor SHALL return the smallest corrective decision input.

17. Required Deliverables

The existing WS5-B B-D1..B-D15 schedule remains binding.

The Executor SHALL additionally provide:

B-AD1: Certified-Surface Compliance Report.

B-AD2: C-7b Seven-Question Conformance Matrix.

B-AD3: R-17 Original-Scope Reconciliation.

B-AD4: Flush-Locus Join Recording Evidence.

B-AD5: WS5-C Materialisation Future-Scope Assessment.

B-AD6: WS5-C Future-Concern Equivalence and Routing Report.

These may be incorporated into existing B-D deliverables where appropriate, with explicit cross-references rather than duplicate reports.

18. Recording Direction

Zed SHALL:

Record this disposition verbatim in programme history.
Mark WS5-B0 ACCEPTED WITH CONDITIONS DISCHARGED.
Append the Authority determinations to the tranche session log.
Update active-tranche Working State additively.
Record the exact permitted certified-surface schedule.
Implement only the authorised WS5-B scope.
Preserve R-17 and C-7b as OPEN.
Record the proposed WS5-C scope without opening it.
Reconcile existing materialisation future concerns.
Preserve the thirteen standing pauses.
Return B-D1..B-D15 and the additional decision evidence.
Make no remote Git push.

No new .fugue/work/ population is authorised by default.

19. Final Authority Determination

The Authority determines:

D-1: WS5-B0 is ACCEPTED.

D-2: A narrow parallel-persona certified-surface exception is AUTHORISED.

D-3: effective_builder.py, stage_executor.py and runtime_loop.py are the BOUNDED IMPLEMENTATION SURFACES.

D-4: scena/ast.py and chord/ir/builder.py remain VERIFICATION-ONLY.

D-5: Existing WS-4 coordination SHALL be reused unchanged.

D-6: Existing WS3-B join-result recording SHALL be reused at the flush locus.

D-7: R-17 remains OPEN, with WS5-B implementation and original-scope reconciliation required.

D-8: C-7b remains OPEN, with the existing contract provisionally accepted as sufficient with conditions.

D-9: Tiered regression remains binding.

D-10: XM8 re-freeze requires separate Authority.

D-11: WS5-C is recognised as a POTENTIAL FUTURE PHASE for persona materialisation.

D-12: Prompt-side schema carriage is designated for future assessment.

D-13: Fence-tolerant parsing and default structured projection are NOT AUTHORISED.

D-14: CIET ownership remains preserved.

D-15: WS5-B behavioural implementation is AUTHORISED WITHIN THE APPROVED SCOPE.

D-16: WS5-C and WS-6 remain UNOPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: WS5-B CERTIFIED-SURFACE AND IMPLEMENTATION DIRECTION
WS5-B: BEHAVIOURAL IMPLEMENTATION AUTHORISED UPON ISSUE
Certified surfaces: THREE BOUNDED IMPLEMENTATION SURFACES
WS5-C: POTENTIAL FUTURE MATERIALISATION PHASE, NOT OPENED
WS-6: NOT OPENED
XM8: INTERIM ATTRIBUTION; SEPARATE RE-FREEZE REQUIRED
Remote push: NOT AUTHORISED

End of Authority Disposition.

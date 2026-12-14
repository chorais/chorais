# AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01

Recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/` on 2026-12-13 by the Executor (Zed) under recording direction §13. Included below verbatim: the disposition and Addenda WS4-B, WS4-C and WS4-D as issued by the Authority.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01
Authority Disposition: WS-4 Implementation Acceptance, Strategy Determinations, Residual Concerns and Future-Concern Routing

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-4, Scheduling, Parallelism and Coordination
Classification: Authority acceptance, architectural determination and future-concern disposition
Date: 13 December 2026
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority considers the completed WS-4 evidence package:

WS4-DELIVERABLES-ALL-01.md

Including:

D1–D12.
Mandatory primitive inventory.
Strategy parsing evidence.
Chord-to-runtime traceability matrices.
Parallel execution implementation evidence.
Context isolation assessment.
Timeout and cancellation assessment.
System Probe conformance evidence.
Regression and replay assessments.
Freeze-digest ledger.
Executive recommendation.

The Authority determines:

Acceptance of the realised WS-4 capabilities.
Disposition of AI-1 through AI-8.
Classification of residual concerns.
Routing into the appropriate Fugue future-concern destinations.
Remaining acceptance and preservation requirements.
Conditions for WS-4 closure and WS-5 commissioning.
2. WS-4 Implementation Acceptance

The Authority ACCEPTS WS-4 IMPLEMENTATION WITH RESIDUAL CONCERNS.

The following capabilities are accepted as R4 RUNTIME-REALISED within their evidenced scope:

Bounded parallel fan-out.
Invocation-level concurrency.
Stage-level coordination.
ALL completion.
FIRST completion.
ANY completion.
NAMED completion at Level-S.
QUORUM completion using the quorum_<n> convention.
Participant timeout using continue.
Deferred cancellation with bounded drain.
Context isolation.
Deterministic aggregation.
Governance refusal under concurrency.
Join-level replay evidence.

The Authority accepts the demonstrated Chord-source-to-runtime traceability for these capabilities.

No R5 END-USER-REALISED determination is made for WS-4 concurrency.

That remains subject to separate entry-point parity evidence.

2.1 Regression acceptance

The Authority accepts the reported validation baseline:

24/24 WS-4 conformance tests passing.
10,106 unit tests passing.
12 skipped.
Zero unit-test failures.
Three XM8 drift entries attributed to authorised WS-4 modifications.

The outstanding XM8 re-freeze remains separately gated.

3. Language and Architectural Determination

The Authority confirms that the strategy-first architectural direction has been validated.

The accepted implementation:

Consumes existing Chord scheduling constructs.
Preserves the existing grammar.
Preserves the existing parser.
Preserves the Chord AST.
Preserves EffectiveIR.
Uses the canonical runtime.
Introduces no competing scheduler.
Preserves canonical governance.
Preserves attributable execution evidence.

The Authority determines that strategy-based coordination is the accepted WS-4 implementation model.

The following authoring conventions are recognised:

strategy ALL
strategy first
strategy any
strategy named
strategy quorum_2

The parenthesised QUORUM(2) form is not adopted.

No grammar change is authorised.

4. AI-1 Through AI-8 Determinations
Decision	Authority determination
AI-1	ACCEPT uppercase ALL as the documented authoring form. Preserve lowercase parsing limitation.
AI-2	ACCEPT deferred cancellation with bounded drain. Hard cancellation remains excluded.
AI-3	ACCEPT Level-I NAMED as explicitly deferred. Level-S NAMED remains realised.
AI-4	ACCEPT loud refusal for ambiguous same-stage parallel and wait composition.
AI-5	RETAIN barrier and stage-order limitations. Preserve their existing contract and disposition evidence.
AI-6	REQUIRE corrective disposition of partial/freeze consumption before final WS-4 closure.
AI-7	RECORD deterministic-authoring limitation as a future language concern.
AI-8	REQUIRE corrective disposition of zero-deferral wait behaviour before final WS-4 closure.

These determinations do not authorise implementation outside the existing WS-4 permitted surfaces.

5. Residual Concern Determinations

The Authority adopts the following identifiers.

RC-WS4-1: Deterministic Qualifier Authoring

Status: OPEN, DEFERRED

Finding: > deterministic cannot currently be combined with > parallel on the same stage through the existing grammar.

Disposition: Preserve the limitation without changing grammar.

Proposed destination: Chorais language/contract evolution, with ECOS-J consultation where plugin and execution-contract formalisation is affected.

Acceptance consequence: Does not block WS-4 implementation acceptance.

RC-WS4-2: Zero-Deferral Wait

Status: OPEN, PRE-CLOSURE CORRECTIVE GATE

Finding: A Level-S wait with no deferred participants can silently complete.

Disposition: Require an explicit failure or an evidence-backed determination that the behaviour is semantically valid.

Proposed owner: CHORAIS-MVP-ER-01 / WS-4.

Acceptance consequence: Blocks final WS-4 closure until dispositioned.

This concern SHALL NOT be silently transferred to a future programme merely to permit closure.

RC-WS4-3: Partial and Freeze Timeout Consumption

Status: OPEN, PRE-CLOSURE CORRECTIVE GATE

Finding: timeout partial and timeout freeze are represented and admitted, but runtime consumption has not been demonstrated.

Disposition: Require one of:

Complete runtime consumption and acceptance testing.
Restore explicit fail-closed refusal for unsupported modes.
Obtain a separate Authority-approved limitation that prevents unsupported execution claims.

Proposed owner: CHORAIS-MVP-ER-01 / WS-4.

Acceptance consequence: Blocks final WS-4 closure until the carriage-versus-consumption inconsistency is resolved.

RC-WS4-4: Concurrency Entry-Point Parity

Status: OPEN, DEFERRED WITH ACCEPTANCE GATE

Finding: Concurrency is runtime-realised, but equivalent execution through the accepted CLI and HTTP entry points has not been demonstrated.

Disposition: Commission an R5 parity assessment using the WS-1 Phase 5 precedent.

Proposed owner: CHORAIS-MVP-ER-01, with a dedicated validation commission.

Acceptance consequence: Does not invalidate R4. Blocks any R5 concurrency claim.

RC-WS4-5: Concurrent Replay Golden Evidence

Status: OPEN, DEFERRED

Finding: Join-level replay is demonstrated through execution evidence, but dedicated concurrent replay golden digests are not established.

Disposition: Preserve for the appropriate replay and preservation successor activity.

Proposed destination: Chorais runtime replay/conformance work, with existing RC future-concern lineage consulted rather than reopened automatically.

Acceptance consequence: Does not invalidate the accepted join-level replay evidence.

6. Fugue Future-Concern Routing
6.1 Governing principle

The Authority directs Zed to use the existing Fugue future-concern mechanism, not invent a parallel register.

Before recording, the Executor SHALL inspect:

.fugue/future/
The authoritative future-concern register.
The active FCQR register and its current allocation rules.
Relevant programme and tranche records.
Existing deferred-concern precedents.
Applicable closure and preservation requirements.

The Executor SHALL preserve the distinction between:

A concern retained within an active workstream.
A concern formally deferred to a successor.
A concern routed to an existing programme.
A concern requiring a new Authority decision.
A concern already represented by an existing future-concern record.

The assessment identifies FCQR as the active future-concern register and GOV/DX/RC as historical lineages with their own deferred-concern records. The Executor must therefore check existing ownership and avoid reopening those lineages merely to record a new concern.

6.2 Proposed routing matrix
Concern	Proposed destination	Treatment
RC-WS4-1	Chorais language evolution; ECOS-J consultation	Future concern
RC-WS4-2	CHORAIS-MVP-ER-01 / WS-4	Retained corrective gate
RC-WS4-3	CHORAIS-MVP-ER-01 / WS-4	Retained corrective gate
RC-WS4-4	CHORAIS-MVP-ER-01 / R5 validation successor	Future concern with explicit gate
RC-WS4-5	Chorais replay/conformance successor	Future concern
RC-I11-1	ECOS-J Plugin Formalisation	Preserve existing routing
RC-P4-1	ECOS-J or authorised bridge diagnostics	Preserve existing routing

These destinations are proposed ownership determinations. The exact .fugue/future/ record locations and identifiers must be resolved against the authoritative Fugue conventions before writing.

6.3 Record creation rules

For each concern requiring future deferral, Zed SHALL:

Search for an existing equivalent concern.
Preserve an existing authoritative identifier where one exists.
Identify the correct programme or tranche destination.
Apply the established Fugue identifier and file-naming convention.
Record the originating WS-4 evidence.
Record the Authority disposition.
State the precise deferred capability or defect.
Identify the future trigger for reconsideration.
Define the acceptance or closure condition.
Record dependencies and prohibited assumptions.
Update the applicable authoritative register.
Preserve traceability to the WS-4 residual identifier.
Mandatory prohibition

A future-concern entry SHALL NOT be treated as implementation authorisation or evidence that the underlying concern has been resolved.

7. Future-Concern Record Template

The Executor SHALL use the authoritative Fugue schema.

Where the established schema permits equivalent fields, each record should capture:

# <Authoritative Future Concern Identifier>

Origin:
  CHORAIS-MVP-ER-01 / WS-4

Originating evidence:
  <Exact WS-4 document and section>

Authority disposition:
  AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01

Concern:
  <Precise unresolved behaviour or contract gap>

Current realisation:
  <R1–R5 level, with evidence limitation>

Destination:
  <Existing programme, tranche or authorised successor>

Deferral rationale:
  <Why the concern is not resolved in the current scope>

Reconsideration trigger:
  <Specific future event or commissioning dependency>

Required acceptance:
  <Observable evidence necessary for resolution>

Dependencies:
  <Relevant contracts, workstreams and Authority gates>

Restrictions:
  No implementation authority conferred.
  Existing governance and preservation obligations remain binding.

Status:
  <Status permitted by the authoritative Fugue convention>


This is a content template, not a replacement for Fugue's existing record format.

8. Future-Concern Recording Acceptance

The future-concern recording activity SHALL NOT be complete unless:

All five WS-4 residual concerns are individually dispositioned.
RC-WS4-2 and RC-WS4-3 remain visible as pre-closure gates.
Existing FCQR and programme registers have been inspected.
No duplicate future concern has been created.
Every deferred concern has an authoritative destination.
Every deferred concern has a reconsideration trigger.
Every deferred concern has measurable acceptance requirements.
Existing RC-I11-1 and RC-P4-1 routing remains intact.
No closed programme is silently reopened.
No future-concern record grants implementation authority.
All register updates are attributable and additive.
The final routing ledger identifies the actual recorded paths and identifiers.
9. XM8 Preservation

The Authority accepts the WS-4 freeze ledger as preparation evidence.

The following pinned surfaces require a separately authorised re-freeze:

F2: chorais/runtime/stage_executor.py
F3: chorais/runtime/runtime_loop.py
F4/F4b: chorais/scena/ast.py

The Executor SHALL prepare a consolidated re-freeze request containing:

Original digest.
Intermediate digest, where applicable.
Final on-disk digest.
Authorising instrument.
Regression evidence.
Proposed manifest change.
Any remaining drift.

No manifest modification is authorised by this disposition.

The re-freeze should follow resolution of any corrective work affecting these surfaces, to avoid repeated preservation acts.

10. WS-4 Closure Conditions

The Authority determines that WS-4 is IMPLEMENTATION ACCEPTED WITH RESIDUAL CONCERNS.

Final closure remains conditional upon:

RC-WS4-2 disposition.
RC-WS4-3 disposition.
Completion of the Fugue future-concern routing ledger.
XM8 preservation reconciliation and authorised re-freeze.
Final regression evidence.
Confirmation that WS4-A through WS4-M remain satisfied.
Explicit Authority closure determination.

The Authority does not require R5 concurrency parity before WS-4 closure unless a subsequent act makes it a mandatory gate.

R4 concurrency may serve as the substrate for WS-5, subject to its own commissioning and dependency assessment.

11. Required Executor Deliverables

Zed SHALL return:

D1. Authority decision recording report.

D2. AI-1..AI-8 disposition matrix.

D3. RC-WS4-1..5 residual-concern register.

D4. Fugue future-concern routing ledger, including actual authoritative identifiers and paths.

D5. RC-WS4-2 corrective recommendation.

D6. RC-WS4-3 corrective recommendation.

D7. XM8 re-freeze preparation report.

D8. WS-4 closure-readiness assessment.

The Executor SHALL identify any conflict between the proposed routing and Fugue's established conventions rather than silently selecting a destination.

12. Final Authority Determination

The Authority determines:

D-1: WS-4 implementation evidence is ACCEPTED WITH RESIDUAL CONCERNS.

D-2: The demonstrated parallel and coordination subset is R4 RUNTIME-REALISED.

D-3: Strategy-first execution is accepted as the governing architectural model.

D-4: Zero grammar/parser/Chord-AST/EffectiveIR modification is accepted as a successful architectural outcome.

D-5: AI-1..AI-8 are dispositioned as recorded in §4.

D-6: RC-WS4-1..5 are adopted as the WS-4 residual-concern population.

D-7: RC-WS4-2 and RC-WS4-3 remain PRE-CLOSURE CORRECTIVE GATES.

D-8: RC-WS4-1, RC-WS4-4 and RC-WS4-5 are approved for future-concern routing, subject to the authoritative Fugue conventions.

D-9: RC-I11-1 and RC-P4-1 retain their existing ECOS-J routing.

D-10: XM8 re-freeze remains separately authorised.

D-11: No standing pause is lifted.

D-12: No additional parser, grammar or System Probe implementation authority is granted.

D-13: WS-4 closure remains reserved to the Authority.

13. Recording Direction

Zed SHALL:

Record this disposition in the appropriate programme history.
Update the active tranche with the WS-4 acceptance determination.
Inspect and apply the authoritative Fugue future-concern conventions.
Create or update the required future-concern records.
Preserve existing concern identifiers and ownership.
Record the final future-concern routing ledger.
Prepare the RC-WS4-2 and RC-WS4-3 corrective decision inputs.
Prepare the consolidated XM8 re-freeze request.
Return the WS-4 closure-readiness assessment.

The Executor SHALL NOT:

Close WS-4.
Open WS-5.
Modify the parser or grammar.
Extend System Probe.
Execute the XM8 re-freeze.
Implement RC-WS4-2 or RC-WS4-3 corrections without separate authority.
Reassign existing concerns without an explicit Authority decision.
Sign-off

Authority: figurativelycthulhu
Disposition: WS-4 IMPLEMENTATION ACCEPTED WITH RESIDUAL CONCERNS
Realisation: R4 RUNTIME-REALISED
Future concerns: PRESERVED AND ROUTED SUBJECT TO FUGUE CONVENTIONS
Pre-closure gates: RC-WS4-2, RC-WS4-3, XM8 PRESERVATION
WS-4 closure: NOT AUTHORISED

End of Authority Disposition

---

ADDENDUM WS4-B
RC-WS4-2: Zero-Deferral Wait Semantic Integrity Correction

Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Authority: figurativelycthulhu
Executor: Zed
Classification: Binding corrective implementation addendum
Priority: IMMEDIATE, PRE-CLOSURE
Status: Draft for Authority issue
Concern: RC-WS4-2

1. Purpose

The Authority directs correction of the identified Level-S wait behaviour.

The current implementation can encounter a Chord-authored > wait declaration without an available deferred participant set and proceed without performing meaningful coordination.

This creates ambiguity between declared Chord semantics and actual Chorais execution.

The Authority determines that such ambiguity is unacceptable.

2. Required Behaviour

A Chord-authored wait SHALL be evaluated against the actual coordination scope.

The runtime SHALL distinguish:

Valid pending participants: The named participants exist and are awaiting coordination.
Already completed participants: The named participants have completed and their results remain available through an authorised coordination record.
Invalid or unavailable participants: The named participants cannot be resolved to an authorised coordination scope.
Empty coordination scope: No relevant participants exist.

The Executor SHALL establish which of these conditions the existing Chord and runtime contracts permit.

3. Mandatory Semantic Rule

A > wait declaration SHALL NOT silently succeed merely because the deferred-participant buffer is empty.

Where the named dependencies are valid and already satisfied, successful completion MAY be permitted only if the runtime can demonstrate that the dependencies were previously executed and their completion evidence remains available.

Otherwise, the runtime SHALL fail explicitly.

4. Authorised Correction

The Executor MAY modify the existing Level-S coordination logic within:

chorais/runtime/runtime_loop.py

The correction SHALL be limited to:

Wait-target validation.
Deferred-participant resolution.
Completed-participant evidence lookup, if already supported.
Explicit diagnostic generation.
Join-result integrity.

No additional scheduler or coordination architecture is authorised.

5. Required Failure Behaviour

The Executor SHALL establish a stable, typed diagnostic for an unsatisfied wait with no valid coordination scope.

Proposed diagnostic:

runtime.join.wait_without_participants

The exact identifier SHALL be checked against existing runtime diagnostic conventions before adoption.

The diagnostic SHALL identify:

The authored wait stage.
Required participant names.
Available deferred participants.
Whether completion evidence exists.
The reason coordination cannot proceed.

No synthetic participant completion may be fabricated.

6. Acceptance Test Matrix
ID	Scenario	Required outcome
W2-01	Valid > wait B with B deferred	Waits for B
W2-02	Valid > wait A, B	Both required participants honoured
W2-03	> wait B with no deferred B	Explicit failure unless B has valid completion evidence
W2-04	Empty deferral buffer	No silent success
W2-05	B previously completed	Success only with valid completion evidence
W2-06	Unknown participant	Explicit failure
W2-07	Required participant refused	Attributable failure
W2-08	Required participant timed out	Timeout propagated
W2-09	No > wait authored	Existing sequential behaviour unchanged
W2-10	Repeated execution	Deterministic result and diagnostics
W2-11	Canonical Chord execution	Source-to-runtime behaviour demonstrated
W2-12	Governance	No bypass or unauthorised execution
7. Evidence Requirements

The Executor SHALL provide:

Minimal Chord fixtures for positive and negative cases.
Grammar, AST and EffectiveIR trace.
Runtime coordination trace.
Evidence of actual participant execution.
Evidence of explicit failure where appropriate.
No-fallback and no-synthetic-success tests.
Regression results.
Freeze-digest evidence.
Updated D11/D12 traceability records.
8. Acceptance Gate

WS4-B-ACCEPTANCE

The correction is acceptable only when:

Every authored wait is accounted for.
Empty coordination cannot silently satisfy a required wait.
Valid completed dependencies are not incorrectly rejected.
Existing NAMED and ALL behaviour remains intact.
No parser or EffectiveIR modification occurs.
Canonical Chord execution demonstrates the result.
All relevant regression tests pass.
9. Closure Condition

Upon successful validation, Zed SHALL recommend:

RC-WS4-2: RESOLVED, CLOSURE RECOMMENDED.

The Executor SHALL NOT independently close the concern.

Final closure remains reserved to the Authority.

ADDENDUM WS4-C
RC-WS4-3: Partial and Freeze Timeout Runtime Consumption

Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Authority: figurativelycthulhu
Executor: Zed
Classification: Binding corrective implementation addendum
Priority: IMMEDIATE, PRE-CLOSURE
Status: Draft for Authority issue
Concern: RC-WS4-3

1. Purpose

The Authority directs completion of runtime consumption for the existing Chord timeout modes:

continue
partial
freeze

The accepted D3 Join Semantics Contract defines these modes, but D5 identifies partial and freeze as admitted without complete behavioural validation.

The Authority determines that this inconsistency must be resolved before WS-4 closure.

2. Binding Semantic Contract

The Executor SHALL consume the existing D3 contract without introducing new timeout semantics.

CONTINUE

The existing participant-level timeout behaviour SHALL remain unchanged.

A timed-out participant is recorded as timed out, while the join continues according to its strategy.

PARTIAL

When the authored scope deadline expires:

The coordinator determines which participants have successfully completed.
Successful results are selected according to the applicable strategy and partial-completion contract.
Unfinished participants are excluded from aggregation.
The stage records a distinguishable partial-completion outcome.
Excluded participants remain attributable through bounded-drain evidence.
No late result may alter the completed join.

FREEZE

When the authored scope deadline expires:

The coordinator stops waiting for the join.
The stage fails explicitly.
The failure is attributed to the authored timeout.
Unfinished participants are excluded from aggregation.
Outstanding work follows the existing deferred-cancellation and bounded-drain policy.
No late result may convert the failure into success.

Freeze does not imply forced subprocess termination.

3. Host Limit Precedence

The existing host execution limits remain authoritative.

The effective deadline SHALL never exceed the applicable host limit.

An authored timeout may tighten, but not relax, the host execution ceiling.

The Executor SHALL verify the precedence behaviour for all three modes.

4. Authorised Implementation

The Executor MAY modify the existing WS-4 coordination surfaces only where necessary:

chorais/runtime/parallel_coordinator.py
chorais/runtime/runtime_loop.py
chorais/runtime/stage_executor.py

Any modification to chorais/scena/ast.py requires evidence that existing qualifier carriage is insufficient and remains subject to its existing freeze controls.

No modification is authorised to:

Chord grammar.
Chord parser.
Chord AST.
EffectiveIR.
Plugin admission.
Tool governance.
Provider adapters.
System Probe distribution.
Lattice or MCP surfaces.

5. Acceptance Test Matrix
ID	Scenario	Required outcome
T3-01	continue, participant exceeds deadline	Existing participant timeout preserved
T3-02	partial, all participants complete before deadline	Normal successful completion
T3-03	partial, some participants complete	Only eligible completed results aggregated
T3-04	partial, no participants complete	Explicit, attributable partial/empty outcome under D3
T3-05	freeze, all complete before deadline	Normal successful completion
T3-06	freeze, deadline expires	Explicit timeout failure
T3-07	freeze, late participant completes	Late result cannot change failure
T3-08	partial, late participant completes	Late result excluded from aggregation
T3-09	Authored timeout exceeds host limit	Host ceiling enforced
T3-10	Invalid timeout mode	Explicit failure before dispatch
T3-11	Concurrent governance refusal	Refused subprocess never starts
T3-12	Repeated execution	Stable join decision and aggregation
T3-13	Level-I parallel scope	Correct timeout behaviour
T3-14	Level-S coordination scope	Correct timeout behaviour
T3-15	Canonical Chord execution	Full source-to-runtime evidence
T3-16	Existing ALL/ANY/NAMED/QUORUM tests	No regression

6. Determinism and Replay

The Executor SHALL demonstrate that timeout decisions are attributable and replayable.

Evidence must include:

Authored timeout.
Effective deadline.
Timeout mode.
Participant completion states.
Join decision.
Selected results.
Excluded participants.
Bounded-drain outcomes.
Stable aggregation order.

Wall-clock timestamps may vary.

The recorded semantic decision must remain reproducible from equivalent execution evidence.

7. Evidence Requirements
Chord source for each timeout mode.
AST and EffectiveIR carriage evidence.
Runtime deadline calculation.
Actual concurrent execution evidence.
Timeout and completion traces.
Partial-result evidence.
Freeze-failure evidence.
Late-result exclusion evidence.
Governance and refusal evidence.
Deterministic replay evidence.
Regression results.
Freeze-digest reconciliation.
D11/D12 traceability updates.

8. Acceptance Gate

WS4-C-ACCEPTANCE

The correction is acceptable only when:

All three authored timeout modes have operational runtime consumers.
Their behaviour matches the accepted D3 contract.
No mode is merely admitted and ignored.
Host execution limits remain binding.
Governance remains authoritative.
Late results cannot alter completed joins.
Replay and provenance remain intact.
Canonical Chord execution demonstrates the behaviour.
No parser or language modification occurs.
Relevant regression tests pass.

9. Closure Condition

Upon successful validation, Zed SHALL recommend:

RC-WS4-3: RESOLVED, CLOSURE RECOMMENDED.

Final closure remains reserved to the Authority.

ADDENDUM WS4-D
Combined Corrective Acceptance and Preservation Gate

Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Authority: figurativelycthulhu
Classification: Binding pre-closure acceptance control

1. Execution Order

The Executor SHALL:

Record the WS4-B and WS4-C addenda.
Verify the current permitted-surface and freeze baseline.
Correct RC-WS4-2.
Validate the wait-semantics test family.
Correct RC-WS4-3.
Validate all timeout modes.
Re-run the complete WS-4 conformance matrix.
Re-run the full unit regression suite.
Reconcile the freeze ledger.
Return a combined corrective acceptance report.

2. Mandatory Combined Tests

The final corrective validation SHALL include:

All existing P4-01..P4-12 tests.
All applicable STG-01..STG-07 tests.
W2-01..W2-12.
T3-01..T3-16.
Existing sequential System Probe tests.
Governance refusal-before-execution tests.
Context-isolation tests.
Replay and deterministic-aggregation tests.

3. No Silent Carriage

For every relevant Chord scheduling construct, the Executor SHALL demonstrate one of:

CONSUMED: The declared semantics materially affect runtime behaviour.

REJECTED-LOUD: The construct is explicitly refused before unsupported execution.

DEFERRED-AUTHORISED: The construct remains deferred under an explicit Authority decision and cannot silently execute as though supported.

4. Preservation

The Executor SHALL:

Record original and resulting digests for every modified pinned surface.
Keep F2, F3 and F4/F4b attribution intact.
Add any corrective modifications as separately identifiable digest-chain entries.
Preserve the lockdown manifest until the separately authorised XM8 re-freeze.
Preserve all thirteen standing pauses.
Preserve the R-17-6 concern ledger.
Preserve existing ECOS-J concern routing.

5. Stop Conditions

Implementation SHALL stop if either correction requires:

Grammar or parser modification.
EffectiveIR redesign.
A second scheduler.
A second governance pathway.
An excluded provider-surface modification.
Unauthorised frozen-API changes.
System Probe extension.
New distributed execution machinery.
A change to the accepted D3 semantics.

Any such requirement must return to the Authority with evidence and a proposed narrow disposition.

6. Required Deliverables

CD1: RC-WS4-2 Implementation and Evidence Report.

CD2: RC-WS4-3 Implementation and Evidence Report.

CD3: Combined Acceptance Test Matrix.

CD4: Chord-to-Runtime Traceability Update.

CD5: Regression and Freeze Reconciliation.

CD6: Residual Concern Register Update.

CD7: Authority Closure Recommendation.

7. Final Acceptance

The combined corrective package SHALL recommend one of:

PASS: Both concerns fully resolved.
PASS WITH RESIDUAL CONCERNS: Both mandatory semantic-integrity requirements satisfied; unrelated concerns remain.
RETURN FOR CORRECTION: One or more tests fail within authorised scope.
BLOCKED: Additional Authority is required.

WS-4 SHALL NOT be recommended for closure while RC-WS4-2 or RC-WS4-3 remains unresolved.

Final Authority Direction

The Authority directs Zed to prioritise these corrections immediately, ahead of XM8 re-freeze and WS-4 closure.

The purpose is to ensure that the runtime faithfully executes the semantics Chord actually declares, rather than accepting contractual carriage as operational realisation.

Authority: figurativelycthulhu
Addenda: WS4-B, WS4-C and WS4-D
Priority: IMMEDIATE
Implementation: Authorised only within the stated bounded surfaces upon formal issue
WS-4 closure: RESERVED

End of Addenda.

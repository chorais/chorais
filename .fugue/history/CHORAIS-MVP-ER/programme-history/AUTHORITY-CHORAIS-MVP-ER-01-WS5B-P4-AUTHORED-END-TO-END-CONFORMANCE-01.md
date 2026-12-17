DOCUMENT 2
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P4-AUTHORED-END-TO-END-CONFORMANCE-01
Authority Implementation Commission: Authored Parallel-Persona Execution, Join-Result Consumption and PP16-F09 Closure Evidence

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-B P4
Classification: Bounded fixture, integration and end-to-end conformance commission
Status: DRAFT FOR AUTHORITY ISSUE

Parent commission:
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01

Predecessor: WS5-B P3, ACCEPTED

Implementation authority: Additive fixtures, tests and existing-authority corrections only.

1. Purpose

The Authority commissions P4 to demonstrate that the accepted parallel-persona implementation works through actual Chord-authored compositions.

P4 SHALL establish:

Canonical parallel-persona execution.
Existing WS-4 coordination compatibility.
Participant identity and provider attribution.
Governance and refusal integrity.
Join-selected result accessibility.
Field-level participant-result consumption.
Canonical CLI output.
Provenance and replay.
Regression and XM8 integrity.

PP16-F09 is a mandatory P4 acceptance requirement.

2. Opening Gate P4-0

Before creating fixtures or changing tests, Zed SHALL:

Verify the P3 acceptance disposition is recorded.
Record repository HEAD and working-tree state.
Verify the accepted WS5-A baseline.
Verify the P3 corrections and resulting digests.
Confirm the existing WS-4 coordinator remains unchanged.
Verify the current XM8 manifest.
Confirm all three drift rows remain attributable.
Inspect accepted Chord fixture conventions.
Identify the existing CLI execution route.
Confirm permitted evidence locations.
Confirm all thirteen standing pauses remain binding.

P4-0 must PASS before fixture execution begins.

3. Authored Fixture Requirements

The Executor SHALL create six positive or negative .chord scenario families.

Every fixture SHALL:

Use accepted Chord syntax.
Execute through the canonical runtime.
Use deterministic mock/injectable providers.
Preserve authored persona identity.
Preserve provider attribution.
Exercise existing WS-4 coordination.
Produce attributable execution evidence.
Avoid external network dependencies.
Preserve governance.
Fail explicitly where required.

Fixture filenames SHALL follow the existing repository conventions.

No new fixture hierarchy is authorised.

4. E2E-B1: ALL Strategy
Required scenario

Two Chord-authored personas execute as parallel participants.

Acceptance
Both participants execute through the existing PersonaExecutor.
Both authored identities are preserved.
Provider resolution occurs independently.
Both eligible results are recorded.
ALL completion semantics are preserved.
Results are available through the accepted join-result contract.

Gate E2E-B1: PASS required.

5. E2E-B2: ANY Strategy
Required scenario

Two authored personas participate with deterministic completion or failure differences.

Acceptance
The accepted eligible winner is selected.
Failed participants are not selected.
Participant identity remains attributable.
Late results do not overwrite the decision.
The existing coordinator determines the outcome.

Gate E2E-B2: PASS required.

6. E2E-B3: QUORUM Strategy
Required scenario

Three authored personas participate in a quorum_2 decision.

Acceptance
The quorum threshold is two.
Two eligible participants satisfy the decision.
The third participant is excluded where the accepted decision-time contract requires.
The excluded straggler retains its attributable terminal status.
Join evidence identifies the selected population.
No late result changes the completed selection.

The previously observed terminal_status=abandoned behaviour SHALL be preserved where applicable.

Gate E2E-B3: PASS required.

7. E2E-B4: Governance Refusal
Required scenario

One parallel persona participant is refused by existing governance.

Acceptance
Admission occurs before provider execution.
The refusal preserves X9.E002.
Terminal status is refused.
refused_before_provider_execution=True is evidenced.
Provider invocation is prevented.
The participant is excluded from selected, eligible and merge-order populations.
No successful output is published for the refused participant.

Gate E2E-B4: PASS required.

8. E2E-B5: Timeout and Late-Result Exclusion
Required scenario

A parallel-persona composition exercises accepted timeout or late-result behaviour.

Acceptance
The relevant timeout is attributable.
Participant terminal states remain distinguishable.
Cancellation and abandonment follow existing WS-4 semantics.
Late results cannot enter the selected population.
The completed join decision is not retrospectively changed.
Replay evidence preserves the decision.

Gate E2E-B5: PASS required.

9. E2E-B6: PP16-F09 Field-Level Consumption
9.1 Mandatory scenario

A Chord-authored composition SHALL:

Execute an authored persona participant named Ana.
Record the participant under join J.
Select the participant through the accepted coordination contract.
Resolve the participant's output field.
Pass the resolved value to a downstream stage.
Publish the downstream result through the canonical OUTPUTS contract.
Required authored reference
${joins.J.participants.Ana.output}


This is the accepted reference form to be tested.

The Executor SHALL embed it in a complete, syntactically valid .chord fixture using the repository's accepted authoring conventions.

9.2 PP16-F09 Acceptance

The test SHALL demonstrate:

F09-01: The .chord fixture parses and lowers.

F09-02: The authored persona executes.

F09-03: Join J records the eligible participant.

F09-04: The output field is projected through the existing WS3-B result structure.

F09-05: The existing WS-3 resolver resolves the field.

F09-06: The downstream stage receives the actual typed value.

F09-07: The declared composition output publishes the expected result.

F09-08: The CLI displays the result independently of trace level.

F09-09: No internal stage: key is required in Chord source.

F09-10: No new binding namespace or resolver is introduced.

Mandatory result

PP16-F09 may be recommended for PASS only when all ten requirements are demonstrated through actual canonical Chord execution.

Component-level evidence alone is insufficient.

10. PP-16 Negative Fixtures

P4 SHALL also preserve the existing negative-path behaviour.

Test	Required result
Unknown participant	binding.reference.unknown_participant
Missing participant field	binding.reference.unresolved_path
Colon-bearing internal identity form	Existing filter-expression failure
Governance-refused participant	No successful downstream consumption

The negative tests SHALL establish that failures occur before prohibited provider execution.

Literal None

The existing _lookup_path behaviour remains a documented limitation.

A field containing literal None may be treated as unresolved under the accepted current contract.

No correction is authorised.

11. Cross-Command CLI Evidence

The Executor SHALL verify that declared results remain observable through the accepted CLI presentation pathways.

At minimum:

chord run.
chorais run.

Where both commands support the relevant invocation, the underlying selected value SHALL be equivalent.

The accepted output-format and trace-independence contracts remain binding.

No CLI redesign is authorised.

12. Acceptance Test Matrix
ID	Requirement
P4-A01	P4 opening gate passed
P4-A02	All six authored scenario families present
P4-A03	Actual canonical runtime execution
P4-A04	Persona identity preserved
P4-A05	Provider resolution attributable
P4-A06	Existing WS-4 coordinator reused
P4-A07	ALL semantics correct
P4-A08	ANY semantics correct
P4-A09	QUORUM semantics correct
P4-A10	Governance refusal correct
P4-A11	Timeout and late-result exclusion correct
P4-A12	PP16-F09 fully demonstrated
P4-A13	Negative references fail explicitly
P4-A14	Join-selected results use WS-3 bindings
P4-A15	CLI outputs correct
P4-A16	Provenance and replay preserved
P4-A17	No grammar/parser changes
P4-A18	No unauthorised certified-surface changes
P4-A19	XM8 drift fully attributed
P4-A20	Targeted regression green

All twenty requirements SHALL be individually assessed.

13. Regression and Preservation
13.1 Targeted testing

During P4, Zed SHALL run:

Authored persona end-to-end tests.
WS5-A compatibility tests.
WS-4 coordination tests.
WS3-B binding tests.
Governance and refusal tests.
Relevant negative-path tests.
13.2 Integration validation

At the P4 integration gate:

Run Chord sanity.
Run XM8 lockdown.
Verify all drift entries.
Run the relevant integration battery.
Record fixture-count changes.
13.3 Full unit regression

The complete unit suite remains deferred to the final WS5-B closure review unless an earlier exception is triggered.

The full suite SHALL run earlier if a broad shared contract changes, an unexplained regression appears, or a separate Authority requirement mandates it.

13.4 XM8

The manifest SHALL remain unchanged.

The Executor SHALL:

Recompute current protected-file digests.
Preserve the existing three-row interim ledger.
Attribute any additional authorised changes.
Stop on unexplained drift.
Prepare a consolidated re-freeze request after implementation stabilises.

No re-freeze is authorised.

14. R-17 and C-7b

The Authority confirms:

R-17: OPEN.

P4 SHALL provide evidence for the Level-S persona-participation component.

The original Level-S tool-work obligations remain subject to final reconciliation.

C-7b: OPEN.

P4 SHALL test the accepted participant-scope contract, including eligibility and selected-result integrity.

No new expected-participant-set syntax is authorised.

Neither concern is closed by P4.

15. WS5-C Boundary

The potential WS5-C materialisation phase remains unopened.

P4 SHALL NOT implement:

Prompt-side io_schema carriage.
Fence-tolerant JSON parsing.
Default structured projection.
CIET IOValidator changes.
New provider/model authoring syntax.

Any such need SHALL be returned as a future-scope or Authority decision input.

16. Stop Conditions

Zed SHALL stop the affected activity if:

A grammar or parser change becomes necessary.
A certified surface outside the approved schedule requires modification.
The existing coordinator requires modification.
A second binding resolver is needed.
Authored persona identity is lost.
A refused participant becomes successful output.
Late results alter a completed join.
PP16-F09 cannot be demonstrated without changing accepted reference semantics.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the work.
A new provider or materialisation contract becomes necessary.
Historical evidence requires retrospective modification.
17. Required Deliverables

P4-D1: Opening and Fixture Scope Record.

P4-D2: Authored Fixture Inventory.

P4-D3: E2E-B1..B6 Execution Evidence.

P4-D4: PP16-F09 End-to-End Acceptance Record.

P4-D5: Negative Reference and Governance Evidence.

P4-D6: CLI Output and Type Integrity Report.

P4-D7: Provenance and Replay Assessment.

P4-D8: Targeted Regression and Chord Sanity Report.

P4-D9: XM8 Interim Drift Reconciliation.

P4-D10: R-17/C-7b Evidence and Remaining Obligations.

P4-D11: Residual Concerns and Authority Decision Inputs.

P4-D12: Phase P4 Completion Recommendation.

18. Recording Direction

Zed SHALL:

Record both the P3 disposition and P4 commission verbatim in programme history.
Append the P3 acceptance and P4 opening milestones to the tranche session log.
Update active-tranche Working State additively.
Create the accepted .chord fixtures.
Execute E2E-B1..B6.
Complete PP16-F09.
Run targeted regression and preservation checks.
Preserve all standing concerns.
Return P4-D1..D12 for Authority review.
Leave WS5-C and WS-6 unopened.
Make no remote Git push.

No new .fugue/work/ population is authorised.

19. Final Authority Direction

The Authority commissions WS5-B P4 to establish authored end-to-end conformance.

E2E-B1..B6: MANDATORY.

PP16-F09: MANDATORY END-TO-END GATE.

NATURAL DOTTED JOIN REFERENCES: REQUIRED.

INTERNAL COLON-KEY AUTHORING: NOT REQUIRED.

EXISTING WS-3 RESOLVER: PRESERVED.

EXISTING WS-4 COORDINATOR: PRESERVED.

TARGETED REGRESSION: MANDATORY.

FULL UNIT REGRESSION: FINAL CLOSURE-REVIEW GATE.

XM8 RE-FREEZE: SEPARATE AUTHORITY REQUIRED.

WS5-C AND WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P4-AUTHORED-END-TO-END-CONFORMANCE-01
Classification: BOUNDED END-TO-END CONFORMANCE
PP16-F09: REQUIRED FOR ACCEPTANCE
Additional architectural authority: NONE
Remote push: NOT AUTHORISED

End of Authority Commission.

# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-PLAN-AND-ACCEPTANCE-01

WS6-D D5: Multi-Round Deliberation, Chairman Procedure, Appointed Arbiter and Governed Conflict Resolution

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Milestone: D5, Multi-Round Deliberation and Institutional Adjudication
Classification: Binding implementation plan, risk controls, rollback requirements and executable acceptance specification
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## Governing authority

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01
WS6-D D4b Authority Checkpoint Disposition.

## Accepted predecessor evidence

WS6D-D4B-CCE-INTEGRATION-IMPLEMENTATION-REPORT-01.md

D4b established the three decision modes, independent CCE and Equal-Voice evaluation, explicit model conflicts and journalled collective outcomes. Its remaining replay-harness integration limitation is carried into D6.

## 1. Purpose

The Authority directs Zed to implement the accepted D5 scope:

- Bounded multi-round deliberation.
- Deterministic round ordering.
- Explicit round termination.
- Governance revalidation.
- Member contribution and revision attribution.
- Optional Chairman procedural control.
- Explicitly appointed Arbiter adjudication.
- Governed conflict-resolution strategies.
- Explicit escalation.
- Valid non-convergence following unresolved deliberation.
- Compatibility with all three accepted decision modes.
- Preservation of existing collective provenance and replay boundaries.

D5 SHALL NOT implement general distributed recovery, mesh rebinding or unbounded execution.

## 2. Implementation Architecture

### 2.1 Reuse the accepted runtime

D5 SHALL extend the existing canonical cluster execution pathway.

It SHALL NOT introduce:

- A second scheduler.
- A second WS-3 resolver.
- A competing collective executor.
- A second consensus engine.
- An independent Registry-selection mechanism.

The existing CCE adapter and Equal-Voice implementation remain authoritative.

### 2.2 Separate three responsibilities

| Responsibility | Owner |
| --- | --- |
| Round progression | Canonical cluster runtime |
| Procedural control | Explicitly appointed Chairman, where authorised |
| Institutional adjudication | Explicitly appointed Arbiter, where authorised |

A Chairman SHALL NOT automatically become an Arbiter.

An Arbiter SHALL NOT automatically control deliberation rounds.

## 3. Proposed D5 Execution Contract

The following is a conceptual representation. Zed SHALL reconcile exact field names with the accepted D0 configuration vocabulary before implementation.

```
collective_decision:
  mode: both

  conflict_resolution:
    strategy: bounded_deliberation
    max_rounds: 3

  chairman:
    member_alias: Chair
    authority:
      - manage_rounds

  arbiter:
    member_alias: Judge
    authority:
      - resolve_model_conflict
      - resolve_deadlock
```

### Mandatory validation

- max_rounds must be a positive bounded integer.
- Chairman and Arbiter references must resolve to declared member aliases.
- Appointments must be unique where the contract requires singular authority.
- Authority must be explicitly declared.
- Unknown permissions must fail.
- Unsupported strategies must fail.
- Conflicting appointments must fail.
- Governance must validate the appointed actor.
- No appointment may be inferred from a persona name.
- Invalid configuration must fail before member dispatch.

No new grammar production is authorised solely by this implementation plan.

## 4. Round Lifecycle

D5 SHALL implement the following conceptual lifecycle.

### Step 1: Initial evaluation

Execute the accepted collective decision mode.

Preserve:

- Eligible members.
- Member contributions.
- Decision procedure.
- CCE evidence where applicable.
- Equal-Voice evidence where applicable.
- Decision status.
- Non-convergence reason.

### Step 2: Determine whether another round is authorised

A further round requires:

- An authored deliberation strategy.
- A remaining round allowance.
- Governance permission.
- A valid continuation condition.
- No binding veto or other terminal prohibition.

### Step 3: Prepare the next round

The next round SHALL receive an explicitly defined view of prior-round evidence.

No implicit mutable shared state is permitted.

### Step 4: Execute the round

Re-evaluate eligible participants under the accepted mode.

Preserve revised contributions and their original identities.

### Step 5: Evaluate termination

Terminate when:

- A valid decision is reached.
- An authorised Arbiter resolves the permitted conflict.
- An authorised escalation occurs.
- A binding veto prevents further action.
- The round ceiling is reached.
- Governance refuses continuation.
- An applicable execution failure prevents further evaluation.

### Step 6: Publish the outcome

The calling Scena SHALL receive a valid structured result or an explicit runtime failure, as appropriate.

Failure to converge is not automatically execution failure.

## 5. Round Identity and Provenance

Each round SHALL have a stable identity within its execution.

### Required logical dimensions

- Execution identity.
- Stage identity.
- Cluster identity.
- Round index.
- Decision mode.
- Participating member identities.
- Contribution references.
- Decision status.
- Continuation or termination reason.

### Ordering

Round indices SHALL be:

- Zero-based or one-based under one explicitly selected convention.
- Monotonic.
- Unique within the stage execution.
- Deterministically assigned.

Recommended convention: zero-based round indices.

The initial evaluation is round 0.

A three-round ceiling permits rounds 0, 1 and 2, not four evaluations.

## 6. Chairman Procedural Contract

The Chairman is optional.

### Permitted responsibilities

An authorised Chairman MAY:

- Convene the next permitted round.
- Apply authored procedural ordering.
- Enforce the round ceiling.
- Record procedural decisions.
- Request reconsideration where authorised.
- End deliberation under an explicit procedural rule.

### Prohibited responsibilities without separate authority

The Chairman SHALL NOT automatically:

- Cast a deciding vote.
- Override a collective decision.
- Exercise veto.
- Appoint an Arbiter.
- Change participant weights.
- Bypass governance.
- Extend the round ceiling.
- Change the decision mode.

### Chairman absence

If a required Chairman is unavailable or refused:

Return an attributable unresolved outcome, unless the authored contract explicitly permits a Chairman-free continuation.

No implicit substitute is authorised.

## 7. Arbiter Adjudication Contract

An Arbiter must be explicitly appointed.

### Permitted adjudication

An appointed Arbiter MAY resolve only the conflict classes authorised by its appointment.

Examples:

- MODEL_CONFLICT
- DEADLOCK
- NO_AGREEMENT, where explicitly permitted.

### Mandatory restrictions

- Arbiter identity must resolve through the accepted authored alias/PPRST contract.
- Appointment authority must be validated before invocation.
- Governance admission must pass.
- The Arbiter must receive attributable decision evidence.
- The adjudication must preserve a typed result.
- The rationale must be recorded.
- The Arbiter cannot override a binding governance refusal.
- The Arbiter cannot silently override a binding veto.
- An unavailable Arbiter cannot be replaced implicitly.
- No Arbiter privilege arises from the persona name.

### Failure outcome

An unavailable, refused or invalid Arbiter SHALL produce:

AUTHORITY_UNAVAILABLE

where the evaluation itself completed correctly.

Actual execution or integrity failures retain their existing failure classifications.

## 8. Conflict-Resolution Strategies

D5 SHALL implement only strategies authorised by the accepted design.

| Strategy | Required behaviour |
| --- | --- |
| fail_explicit | Return the unresolved collective outcome |
| bounded_deliberation | Continue within the authored round ceiling |
| appointed_arbiter | Invoke the explicitly appointed and admitted Arbiter |
| escalate | Produce an attributable escalation outcome |

### Default

fail_explicit remains the safe default.

No silent fallback from one strategy to another is permitted.

### Precedence

Zed SHALL preserve the accepted D0 precedence, subject to exact contract reconciliation:

1. Governance refusal.
2. Binding veto.
3. Valid decided outcome.
4. Model conflict.
5. Deadlock or insufficient agreement.
6. Authorised bounded deliberation.
7. Authorised Arbiter adjudication.
8. Authorised escalation.
9. Final unresolved outcome.

A later step SHALL NOT override a terminal restriction from an earlier step.

## 9. D5 Implementation Increments

D5 SHALL be executed in four bounded increments.

### D5-I1: Round Contract and Validation

Implement:

- Round ceiling.
- Round identity.
- Continuation conditions.
- Pre-dispatch validation.
- Explicit termination.

Exit: Round contract and negative-path tests green.

### D5-I2: Multi-Round Execution

Implement:

- Repeated governed evaluation.
- Prior-round evidence carriage.
- Member contribution revisions.
- Deterministic progression.
- Ceiling exhaustion.

Exit: Bounded deliberation tests green.

### D5-I3: Institutional Procedure

Implement:

- Chairman appointment.
- Procedural authority.
- Arbiter appointment.
- Governed adjudication.
- Explicit escalation.

Exit: Institutional authority and refusal tests green.

### D5-I4: Integration and Evidence

Implement or verify:

- Three-mode compatibility.
- Calling-Scena outcome publication.
- Round provenance.
- Journal compatibility.
- Negative-path conformance.
- Tight blast-radius regression.

Exit: DS-01..DS-18 and D5 acceptance gates pass.

### Execution rule

Zed MAY progress through I1–I4 within the authorised D5 milestone, provided no stop condition occurs.

A mandatory Authority checkpoint occurs after I4, before D6.

## 10. D5 Risk Register

| Risk | Consequence | Required control |
| --- | --- | --- |
| R-D5-01: Unbounded rounds | Runaway execution | Hard ceiling, pre-round check |
| R-D5-02: Duplicate invocation | Repeated provider/tool effects | Explicit round identity and invocation attribution |
| R-D5-03: Governance drift | Previously admitted member becomes prohibited | Revalidate before each round |
| R-D5-04: Implicit authority | Chairman/Arbiter gains undeclared powers | Closed permission vocabulary |
| R-D5-05: Veto bypass | Prohibited decision becomes executable | Terminal veto precedence |
| R-D5-06: Member identity loss | Contributions become unattributable | Preserve PPRST member IDs |
| R-D5-07: Non-deterministic ordering | Replay mismatch | Stable round and participant ordering |
| R-D5-08: Incorrect convergence | Fabricated decision | Typed decision evaluation |
| R-D5-09: Shared mutable state | Cross-round or parallel races | Immutable prior-round snapshots |
| R-D5-10: Journal identity collision | Conflicting round records | Distinct round attribution; explicit conflict |
| R-D5-11: Legacy regression | WS6-C/D4a/D4b behaviour changes | Mode-absent compatibility tests |
| R-D5-12: Preservation drift | XM8 mismatch | Interim digest ledger |
| R-D5-13: Scope expansion | Mesh/recovery functionality enters D5 | Explicit exclusion and stop |
| R-D5-14: Error conflation | Deadlock treated as runtime failure | Separate execution and decision statuses |

Zed SHALL report each risk as:

CONTROL VERIFIED
OPEN WITH MITIGATION
BLOCKING
NOT APPLICABLE

No risk may be silently omitted.

## 11. Pre-Implementation Risk Checklist

D5-RISK01..RISK16

Before behavioural implementation:

- RISK01: D4b acceptance recorded.
- RISK02: Current HEAD and working tree attributed.
- RISK03: XM8 manifest and membership verified.
- RISK04: Existing 13 XM8 discrepancies reconciled.
- RISK05: Exact D5 certified surfaces identified.
- RISK06: Current stage executor digest verified.
- RISK07: Existing three-mode behaviour baselined.
- RISK08: Round-ceiling contract specified.
- RISK09: Governance revalidation point specified.
- RISK10: Chairman permission vocabulary closed.
- RISK11: Arbiter permission vocabulary closed.
- RISK12: Conflict-resolution precedence confirmed.
- RISK13: Round identity and journal boundary confirmed.
- RISK14: Rollback anchor identified.
- RISK15: Targeted regression baseline recorded.
- RISK16: No excluded certified surface requires modification.

D5-RISK01..RISK16 SHALL PASS before the first behavioural edit.

## 12. Rollback Strategy

Rollback must preserve historical evidence and accepted prior milestones.

### 12.1 Rollback anchor

The accepted post-D4b local commit is:

5fd43c4d

Zed SHALL verify the complete commit hash and working-tree state before implementation.

### Protected baseline

XM8 remains:

88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922

Membership: 399.

The CCE engine remains byte-identical at its accepted digest.

### 12.2 Rollback levels

**Level 1: Local correction**

Use when a defect is confined to an authorised D5 edit.

- Preserve failure evidence.
- Correct within the authorised surface.
- Run targeted tests.
- Update the interim ledger.
- Continue only when green.

**Level 2: D5 milestone rollback**

Use when D5 changes cannot be corrected safely within scope.

- Stop execution.
- Preserve D5 evidence and diffs.
- Restore affected implementation files to the verified D4b baseline.
- Preserve additive governance records.
- Recompute protected digests.
- Run D4b compatibility tests.
- Return for Authority.

**Level 3: Authority-directed recovery**

Required when:

- Frozen contracts are affected.
- Governance integrity is uncertain.
- Journal identity is corrupted.
- An excluded surface was modified.
- XM8 drift is unexplained.
- Rollback cannot restore the accepted baseline.

No destructive repository reset or historical rewrite is authorised.

## 13. Rollback Checklist

D5-RB01..RB12

| Gate | Requirement |
| --- | --- |
| RB01 | Stop affected execution |
| RB02 | Preserve failure evidence |
| RB03 | Identify changed files |
| RB04 | Verify rollback anchor |
| RB05 | Identify accepted D4b source digests |
| RB06 | Preserve additive governance records |
| RB07 | Restore only affected D5 implementation surfaces |
| RB08 | Verify Registry and CCE engine unchanged |
| RB09 | Verify XM8 manifest unchanged |
| RB10 | Run D4b compatibility regression |
| RB11 | Reconcile interim drift ledger |
| RB12 | Return rollback evidence and Authority recommendation |

This checklist applies if rollback is triggered.

It is not permission to perform a destructive reset.

## 14. Executable Acceptance Fixtures

The following eighteen fixtures are mandatory.

Each SHALL use executable assertions.

Component-only evidence may supplement but SHALL NOT replace an authored end-to-end fixture where canonical execution is required.

### DS-01: Round Ceiling Enforcement

Scenario: A cluster configured for three rounds remains unresolved.

Expected:

- Exactly rounds 0, 1 and 2 execute.
- No fourth round begins.
- Final status: CEILING_EXCEEDED.
- decision.reached = false.
- No fabricated decision value.

Evidence: Round count, invocation count and final outcome.

### DS-02: Deterministic Round Ordering

Scenario: Multiple eligible members participate in two rounds.

Expected:

- Round order deterministic.
- Member execution order follows the accepted coordination contract.
- Repeated execution produces identical ordering evidence.

Evidence: Round and member trace comparison.

### DS-03: Governance Revalidation

Scenario: A member admitted in round 0 becomes refused before round 1.

Expected:

- Governance is revalidated.
- Refused member makes zero round-1 provider calls.
- Refusal remains attributable.
- No unauthorised contribution influences the decision.

Evidence: Admission trace and wire-call assertions.

### DS-04: Member Revision Attribution

Scenario: A member changes its typed decision between rounds.

Expected:

- Both contributions preserved.
- Revision linked to the same logical member.
- Round identity distinguishes the versions.
- Earlier evidence remains immutable.

Evidence: Contribution and provenance records.

### DS-05: Chairman Appointment

Scenario: A declared member alias is appointed Chairman.

Expected:

- Appointment resolves through PPRST.
- Canonical persona identity preserved.
- Procedural authority validated.
- No privilege inferred from persona name.

Evidence: Appointment and identity assertions.

### DS-06: Chairman Authority Boundary

Scenario: Chairman attempts an unauthorised casting vote or veto.

Expected:

- Action rejected.
- Existing collective decision unchanged.
- No governance bypass.
- Failure attributable to the attempted permission.

Evidence: Permission and outcome assertions.

### DS-07: Arbiter Appointment

Scenario: A declared member alias is appointed Arbiter for MODEL_CONFLICT.

Expected:

- Appointment validated.
- Conflict class authorised.
- Arbiter receives attributable evidence.
- No implicit appointment.

Evidence: Appointment and adjudication trace.

### DS-08: Bounded Arbiter Adjudication

Scenario: Both mode produces MODEL_CONFLICT; appointed Arbiter resolves it.

Expected:

- Arbiter invoked only after authorised conflict.
- Typed adjudication result produced.
- Rationale preserved.
- Governance admission verified.
- Final outcome identifies the adjudicating authority.

Evidence: Conflict, invocation, decision and provenance assertions.

### DS-09: Missing or Refused Arbiter

Scenario: Required Arbiter is absent or governance-refused.

Expected:

- No substitute appointed.
- No implicit fallback.
- Final outcome: AUTHORITY_UNAVAILABLE.
- No unauthorised provider calls.

Evidence: Negative appointment and refusal traces.

### DS-10: No Implicit Casting Vote

Scenario: Equal-Voice reaches a 50/50 deadlock with a Chairman present.

Expected:

- Outcome remains DEADLOCK.
- Chairman does not cast an implicit deciding vote.
- No Arbiter invoked without appointment and authority.

Evidence: Decision and invocation counts.

### DS-11: Bounded Deliberation Reaches Agreement

Scenario: Initial round produces disagreement; second round produces agreement.

Expected:

- Exactly two rounds execute.
- Revised contributions attributable.
- Final outcome: DECIDED.
- Decision procedure correctly identified.
- No unnecessary third round.

Evidence: Round trace and final collective outcome.

### DS-12: Ceiling Exhaustion

Scenario: Disagreement persists through the maximum permitted rounds.

Expected:

- Final outcome: CEILING_EXCEEDED.
- Execution completes as valid non-convergence.
- Decision value omitted.
- Reason addressable by calling Scena.

Evidence: Final StageResult and WS-3 binding.

### DS-13: Model-Conflict Preservation

Scenario: Both mode produces conflicting CCE and Equal-Voice results across rounds.

Expected:

- Both evaluations preserved independently.
- No silent preference.
- Conflict remains attributable.
- Round-specific evidence retained.

Evidence: CCE/Equal-Voice outcome comparison.

### DS-14: Governance Refusal Cannot Be Overridden

Scenario: Appointed Arbiter attempts to decide using a governance-refused contribution.

Expected:

- Refused contribution remains ineligible.
- Arbiter cannot override refusal.
- No successful unauthorised decision.
- Governance evidence preserved.

Evidence: Eligibility and decision assertions.

### DS-15: Round Identity and Provenance

Scenario: Three rounds contain contributions from repeated persona instances.

Expected:

- Every round uniquely attributable.
- Member IDs remain stable.
- Output indices remain correct.
- Round identity prevents evidence collision.

Evidence: PPRST, member/output and round identity assertions.

### DS-16: Legacy Three-Mode Compatibility

Scenario: Existing CCE-Only, Equal-Voice and Both-mode clusters execute without D5 deliberation configuration.

Expected:

- Accepted D4b outcomes unchanged.
- No additional rounds.
- No implicit Chairman/Arbiter.
- Existing collective-result schema preserved.

Evidence: Byte-compatible outcome comparison.

### DS-17: Tight Blast-Radius Regression

Scenario: Execute affected D5, D4b, D4a, WS6-C, governance, binding and EMR tests.

Expected:

- Zero new non-lockdown failures.
- Existing 13 XM8 discrepancies remain attributed.
- No unexplained drift.
- CCE engine remains unchanged.

Evidence: Exact test counts and digest reconciliation.

### DS-18: XM8 Preservation and Milestone Boundary

Scenario: Complete D5 and verify preservation and governance posture.

Expected:

- XM8 manifest unchanged.
- Membership remains 399.
- All D5 drift ledgered.
- No Registry or consensus-engine modification.
- No remote push.
- D6 not commenced.
- D5 report returned for Authority checkpoint.

Evidence: Manifest digest, ledger, HEAD, working-tree and milestone records.

## 15. DS-01..DS-18 Acceptance Matrix

| Gate | Fixture | Acceptance subject |
| --- | --- | --- |
| D5-01 | DS-01 | Round ceiling |
| D5-02 | DS-02 | Deterministic ordering |
| D5-03 | DS-03 | Governance revalidation |
| D5-04 | DS-04 | Member revision provenance |
| D5-05 | DS-05 | Chairman appointment |
| D5-06 | DS-06 | Chairman authority |
| D5-07 | DS-07 | Arbiter appointment |
| D5-08 | DS-08 | Bounded adjudication |
| D5-09 | DS-09 | Missing/refused Arbiter |
| D5-10 | DS-10 | No implicit casting vote |
| D5-11 | DS-11 | Successful deliberation |
| D5-12 | DS-12 | Ceiling exhaustion |
| D5-13 | DS-13 | Model-conflict preservation |
| D5-14 | DS-14 | Governance integrity |
| D5-15 | DS-15 | Round identity |
| D5-16 | DS-16 | Legacy compatibility |
| D5-17 | DS-17 | Regression |
| D5-18 | DS-18 | Preservation |

D5-01..D5-18 and DS-01..DS-18 SHALL each achieve 18/18 PASS.

## 16. Regression Policy

D5 is a normal behavioural milestone.

### Required targeted populations

- D5 multi-round tests.
- D4b CCE integration.
- D4a weighted agreement.
- WS6-C governed agreement.
- Governance and refusal.
- WS-3 binding.
- Relevant EMR journal/replay.
- PPRST identity.
- XM8 lockdown.

### Full unit suite

Do not run the complete unit suite solely because D5 completes.

The complete suite remains scheduled for D7 unless an authorised parser-regeneration cycle occurs.

### Preservation failures

The thirteen existing XM8 lockdown subfailures remain recorded failures.

Any additional authorised drift SHALL be separately attributed.

No re-freeze is authorised.

## 17. Mandatory Stop Conditions

Zed SHALL stop if:

- An excluded certified surface requires modification.
- A second scheduler or resolver becomes necessary.
- Chairman or Arbiter gains implicit authority.
- Governance refusal can be overridden.
- A round exceeds its ceiling.
- Duplicate execution cannot be prevented or attributed.
- A valid unresolved outcome becomes a runtime failure.
- Historical replay requires provider reinvocation.
- CCE engine internals require modification.
- Registry modification becomes necessary.
- Unexplained XM8 drift appears.
- A frozen contract requires incompatible modification.
- Rollback cannot restore the accepted D4b baseline.

Return the smallest corrective Authority request.

## 18. D5 Completion Deliverables

- D5-D01: Opening and Risk Checklist.
- D5-D02: Round Contract and Validation.
- D5-D03: Multi-Round Execution.
- D5-D04: Chairman Procedural Contract.
- D5-D05: Arbiter Appointment and Adjudication.
- D5-D06: Conflict-Resolution and Escalation.
- D5-D07: Round Identity and Provenance.
- D5-D08: Governance and Refusal.
- D5-D09: DS-01..DS-18 Fixture Matrix.
- D5-D10: D5-01..D5-18 Acceptance Matrix.
- D5-D11: Targeted Regression and XM8 Drift.
- D5-D12: Risk Register and Rollback Readiness.
- D5-D13: Residual Qualifications and D6 Dependencies.
- D5-D14: Final Milestone Recommendation.

## 19. Execution and Recording Direction

Zed SHALL:

- Record this implementation plan verbatim.
- Complete D5-RISK01..RISK16.
- Verify the rollback anchor.
- Implement D5-I1..I4.
- Execute DS-01..DS-18.
- Complete D5-01..D5-18.
- Run tight blast-radius regression.
- Maintain the XM8 interim ledger.
- Preserve CCE and Registry boundaries.
- Produce D5-D01..D14.
- Append the milestone to the session log.
- Update Working State additively.
- Return GREEN / AMBER / RED.
- Request CONTINUE / HOLD / RETURN / STOP.
- STOP before D6.

No remote push, XM8 re-freeze or historical rewriting is authorised.

## 20. Final Authority Determinations

- D-1: The D5 four-increment implementation plan is ADOPTED.
- D-2: D5-RISK01..RISK16 are mandatory pre-implementation controls.
- D-3: D5-RB01..RB12 are mandatory if rollback is triggered.
- D-4: DS-01..DS-18 are mandatory executable fixtures.
- D-5: D5-01..D5-18 require 18/18 PASS.
- D-6: Chairman authority remains procedural unless explicitly expanded.
- D-7: Arbiter authority requires explicit appointment and governance.
- D-8: Round ceilings and deterministic termination are mandatory.
- D-9: Valid non-convergence remains an accepted collective outcome.
- D-10: Tight blast-radius regression applies.
- D-11: XM8 re-freeze remains reserved for D7.
- D-12: D6 commencement requires separate Authority approval.
- D-13: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: ADOPT D5 MULTI-ROUND DELIBERATION IMPLEMENTATION PLAN, RISK CONTROLS, ROLLBACK PROCEDURE AND EXECUTABLE ACCEPTANCE FIXTURES

D5: AUTHORISED UNDER EXISTING COMMISSION
Implementation: D5-I1..I4
Acceptance fixtures: DS-01..DS-18
Acceptance gates: D5-01..D5-18
Rollback anchor: Post-D4b accepted baseline
Regression: Targeted, tight blast radius
XM8: 399 MEMBERS, LOCKED
D6: NOT RELEASED
Remote push: NOT AUTHORISED

End of Authority Implementation Plan.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D7-LIVE-CONFORMANCE-REGRESSION-AND-PRESERVATION-ACCEPTANCE-CHECKLIST-01

WS6-D Final Behavioural Acceptance, Governed Live LLM Testing, Institutional Provenance, Replay and XM8 Preservation Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D, Advanced Collective and Institutional Intelligence
Milestone: D7, Live Conformance, Final Regression and Preservation
Classification: Binding acceptance checklist and evidence requirements
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-PLAN-01
- WS6-D D6 Authority Checkpoint Disposition.

Accepted predecessor evidence:

WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-REPORT-01.md

D6 established actual replay-harness consumption of CollectiveOutcomeRecord, source-of-origin provenance chains and institutional replay evidence. Six qualifications remain recorded.

1. Purpose

The Authority directs Zed to complete the final WS6-D implementation acceptance cycle.

D7 SHALL establish:

- Actual governed LLM execution.
- All three collective decision modes.
- Typed decision projection.
- Weighted agreement and veto.
- Valid deadlock and non-convergence.
- Multi-round deliberation.
- Chairman procedural authority.
- Explicit Arbiter adjudication.
- Predicate-filtered discovery and CSP compatibility.
- Source-of-origin provenance.
- Collective-outcome journalling.
- Actual replay-harness consumption.
- Typed calling-Scena binding.
- Final targeted integration.
- Complete unit regression.
- XM8 preservation readiness.
- Residual concern and qualification reconciliation.
- WS6-D closure-readiness recommendation.

Implementation acceptance, XM8 re-freeze and formal WS6-D closure remain separate Authority determinations.

2. Starting Baseline

Before any live invocation, Zed SHALL independently verify:

| Anchor | Required value |
|---|---|
| XM8 manifest | tests/fixtures/mvp/lockdown_manifest.json |
| SHA-256 | 88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922 |
| Membership | 399 |
| Version | X.M.8 |
| Status | LOCKED |
| Known XM8 discrepancies | 15 attributed |
| Known stale M7 pins | 4 attributed |
| Unexplained drift | Zero |

The repository HEAD SHALL be recorded from the actual D7 opening state.

The accepted D6 completion reports local HEAD 5e0b9724. Zed SHALL verify the complete commit identity rather than infer it from the abbreviated value.

No XM8 manifest modification is authorised.

3. Mandatory D7 Acceptance Gates — D7-AC01..AC24

| Gate | Required outcome |
|---|---|
| AC01 | Starting repository and XM8 baseline verified |
| AC02 | LIVE-G0 safeguards pass before each live batch |
| AC03 | Actual authorised LLM execution demonstrated |
| AC04 | CCE-Only mode executes live |
| AC05 | Equal-Voice mode executes live |
| AC06 | Both mode executes live |
| AC07 | Typed decision projection validated |
| AC08 | Weighted agreement and member-level veto conformance demonstrated |
| AC09 | 50/50 deadlock and non-convergence correctly represented |
| AC10 | CCE ranking and Equal-Voice agreement remain distinct |
| AC11 | Multi-round deliberation executes within ceilings |
| AC12 | Governance revalidated before each live round |
| AC13 | Chairman procedural authority remains bounded |
| AC14 | Appointed Arbiter adjudication governed and attributable |
| AC15 | Predicate-filtered uses and CSP remain compatible |
| AC16 | Calling Scena consumes typed collective outcomes |
| AC17 | Source-of-origin provenance is evidence-grounded |
| AC18 | Institutional and round evidence journalled |
| AC19 | Replay harness consumes recorded collective outcomes |
| AC20 | Replay makes zero provider/tool and Registry/CSP rediscovery calls |
| AC21 | Negative paths and governance refusals fail closed |
| AC22 | Final targeted integration and complete unit regression executed |
| AC23 | XM8 drift and stale preservation pins fully reconciled |
| AC24 | Final implementation and closure-readiness package returned |

D7-AC01..AC24 SHALL be individually evidenced.

A gate requiring actual live inference SHALL NOT be satisfied by deterministic mock or component-only evidence.

4. LIVE-G0: Mandatory Pre-Invocation Safeguards

LIVE-G0 SHALL pass before every live batch, not merely once at D7 commencement.

The existing accepted LIVE-G0 implementation and provider-governance pattern SHALL be reused.

LIVE-G0 Evidence Matrix:

| Gate | Required safeguard | Mandatory evidence |
|---|---|---|
| G0-01 | Authorised provider | Provider identity and governing approval |
| G0-02 | Authorised model | Actual model identifier and model-set approval |
| G0-03 | Endpoint configuration | Configuration variable names and redacted endpoint attribution |
| G0-04 | Endpoint reachability | Successful reachability check from Zed's execution environment |
| G0-05 | Governance admission | Admission decision and applicable policy evidence |
| G0-06 | Synthetic inputs | Non-sensitive fixture and prompt classification |
| G0-07 | Invocation ceiling | Maximum permitted calls and actual count |
| G0-08 | Timeout ceiling | Configured timeout and enforcement evidence |
| G0-09 | Resource ceilings | Applicable token, concurrency and execution limits |
| G0-10 | Retry prohibition | No automatic or silent retries |
| G0-11 | Response integrity | No automatic repair or unapproved transformation |
| G0-12 | Provider fidelity | No mock fallback or silent model substitution |
| G0-13 | Strict validation | Parsing and applicable CIET validation enabled |
| G0-14 | Attribution and redaction | Wire-call attribution, provider/model evidence and sensitive-value redaction |
| G0-15 | Repository integrity | HEAD, XM8 digest, membership and authorised drift recorded |

Mandatory verdict:

LIVE-G0: 15/15 PASS REQUIRED BEFORE INVOCATION.

A failed or unknown safeguard blocks the affected batch.

No live call may proceed under an assumed PASS.

5. LIVE-G0 Evidence Requirements

Zed SHALL produce a separate LIVE-G0 evidence record for each batch.

5.1 Batch identity:

- Batch identifier.
- Execution timestamp.
- Test-runner version or digest.
- Repository HEAD.
- XM8 manifest digest.
- Model-set authorisation.
- Applicable Authority instrument.
- Planned scenario population.

5.2 Provider and model:

The authorised baseline remains:

Provider: Remote Ollama
Baseline model: gemma4:12b

Supplementary models may be used only under existing authorisation.

The evidence SHALL distinguish:

- Authored model declaration.
- Runtime-selected model.
- Actual model in the provider-wire request.
- Provider-reported model identity, where available.

Where canonical metadata retains "default", the qualification SHALL remain visible.

No actual model identity may be inferred solely from a declaration.

5.3 Endpoint:

The accepted runtime configuration remains:

CHORAIS_OLLAMA_ENDPOINT

The runner may use:

OLLAMA_ENDPOINT

only through the previously accepted explicit mapping.

Evidence SHALL record:

- Which configuration variable was used.
- Whether mapping occurred.
- Whether the endpoint was reachable.
- Whether the intended provider was contacted.

Do not record endpoint secrets or credentials.

5.4 Invocation accounting:

For every live batch, record:

- Planned maximum calls.
- Actual provider calls.
- Calls per scenario.
- Calls per member.
- Calls per deliberation round.
- Refused-member calls.
- Timeouts.
- Failed invocations.
- Any separately authorised rerun.

A batch exceeding its authorised ceiling SHALL fail.

5.5 Response validation:

Record:

- Raw-response evidence reference, appropriately redacted.
- Parsing verdict.
- CIET validation verdict.
- Output cardinality.
- Member/output identity.
- Accepted or rejected materialisation.
- Failure classification.

Malformed outputs SHALL NOT be silently repaired.

5.6 Governance:

Record:

- Admission policy.
- Member eligibility.
- Refused members.
- Chairman appointment.
- Arbiter appointment.
- Authority permissions.
- Round-by-round governance decisions.
- Veto authority.

Refused members SHALL make zero provider calls.

5.7 Evidence integrity:

Every batch SHALL preserve:

- Actual wire-call attribution.
- Relevant output digests.
- Decision-mode evidence.
- Journal references.
- Provenance references.
- Final batch verdict.
- Any failure and remediation record.

A failed batch SHALL remain preserved even if a later corrected batch passes.

6. Mandatory Live Scenarios — LIVE-D01..LIVE-D16

| Scenario | Required live evidence |
|---|---|
| LIVE-D01 | Two or more authored members execute against an authorised LLM |
| LIVE-D02 | CCE-Only produces ranked candidates with actual model-generated contributions |
| LIVE-D03 | Equal-Voice reaches a typed collective decision |
| LIVE-D04 | Both mode preserves independent CCE and Equal-Voice evaluations |
| LIVE-D05 | Both mode reaches a compatible decision |
| LIVE-D06 | Both mode produces attributable MODEL_CONFLICT |
| LIVE-D07 | Equal-Voice 50/50 produces valid DEADLOCK |
| LIVE-D08 | Weighted agreement preserves one participation unit per member |
| LIVE-D09 | Governed veto and refusal boundaries remain effective |
| LIVE-D10 | Bounded deliberation executes more than one live round |
| LIVE-D11 | Round ceiling prevents further invocation |
| LIVE-D12 | Chairman convening is attributable and non-adjudicative |
| LIVE-D13 | Appointed Arbiter adjudication is attributable and governed |
| LIVE-D14 | Calling Scena consumes decision status, reason and typed value where present |
| LIVE-D15 | Source-of-origin and institutional provenance are journalled |
| LIVE-D16 | Replay harness reconstructs the recorded outcome with zero provider calls and zero Registry rediscovery |

Evidence-class requirement:

For each scenario, Zed SHALL identify:

- Actual live LLM execution.
- Canonical authored Chord execution.
- Deterministic mock execution.
- Component-level execution.
- Static contract verification.

The live scenario SHALL contain actual model inference where the requirement calls for it.

Deterministic fixtures MAY supplement live evidence for negative paths, provided they are not represented as live execution.

7. Source-of-Origin Provenance Acceptance — PROV-D01..PROV-D10

The D6 implementation established observed, inherited and unavailable evidence classifications. D7 SHALL test their behaviour under actual live execution.

| Gate | Required outcome |
|---|---|
| PROV-D01 | Actual provider/model attribution recorded where evidenced |
| PROV-D02 | Authored member identity preserved |
| PROV-D03 | PPRST logical member ID preserved |
| PROV-D04 | Member/output index preserved |
| PROV-D05 | Round identity preserved |
| PROV-D06 | Source reference and digest preserved where available |
| PROV-D07 | CCE/Equal-Voice transformations attributable |
| PROV-D08 | Chairman/Arbiter actions attributable |
| PROV-D09 | Forward and backward provenance tracing works |
| PROV-D10 | Missing source evidence explicitly classified |

Evidence qualifications:

The accepted D6 return identifies two limitations:

- Prior-stage origin linkage was component-evidenced, while the authored pathway did not deliver the necessary binding events.
- Tool-origin provenance was component-only.

D7 SHALL distinguish those limitations from actual live source-origin evidence.

No claim of complete authored source-origin coverage may be made without corresponding execution evidence.

8. Replay-Harness Acceptance — REPLAY-D01..REPLAY-D10

| Gate | Required outcome |
|---|---|
| REPLAY-D01 | CollectiveOutcomeRecord consumed through the actual replay harness |
| REPLAY-D02 | Recorded typed decision reconstructed |
| REPLAY-D03 | Non-converged outcome reconstructed |
| REPLAY-D04 | Multi-round identity preserved |
| REPLAY-D05 | Chairman/Arbiter evidence preserved |
| REPLAY-D06 | CCE/Equal-Voice evidence preserved |
| REPLAY-D07 | Zero provider/tool calls |
| REPLAY-D08 | Zero Registry/CSP rediscovery |
| REPLAY-D09 | Missing, mismatched and tampered records rejected |
| REPLAY-D10 | Legacy replay compatibility preserved |

Mandatory distinction:

Collective-outcome replay is implemented and accepted under D6.

Collective-result replay remains a separate, unwired legacy pathway.

D7 SHALL NOT claim that the latter is implemented merely because collective-outcome replay succeeds.

9. Final Regression Plan

9.1 Targeted integration:

Before the final complete unit suite, run:

- WS6-D D1 institutional identity.
- D2 language implementation.
- D3 Candidate Selection Process.
- D4a weighted agreement.
- D4b CCE integration.
- D5 multi-round deliberation.
- D6 institutional provenance.
- WS6-C collective agreement and replay.
- WS6-B collective-result compatibility.
- WS-3 binding and joins.
- WS-4 coordination.
- WS5-A/B/C materialisation and governance.
- EMR journal and replay.
- Chord sanity.
- Relevant MVP and end-to-end tests.

Record exact counts, failures and attribution.

9.2 Full unit suite:

Run the complete unit suite once against the final WS6-D behavioural baseline.

This SHALL occur after:

- Live acceptance.
- Required behavioural remediation.
- Targeted integration.
- Final source changes.

Failure handling:

If the complete suite fails:

- Preserve the failure artifact.
- Attribute each failure.
- Distinguish behavioural regressions from known preservation drift.
- Remediate within authorised scope.
- Run targeted confirmation.
- Rerun the complete suite when required.
- Return unresolved failures for Authority adjudication.

Passing-suite policy:

A passing complete suite SHALL NOT be rerun solely for:

- Additive evidence.
- Governance recording.
- Documentation.
- Manifest-only re-freeze.
- Golden-fingerprint correction.
- Authority review.

Known preservation failures SHALL remain recorded failures until resolved.

10. XM8 Preservation Assessment

10.1 Starting position:

Manifest SHA-256:

88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922

Membership: 399.

Existing discrepancies:

- Fifteen attributed XM8 lockdown subfailures.
- Four stale M7 digest pins.
- Zero unexplained drift.

10.2 Required reconciliation:

Zed SHALL:

- Independently recompute every affected file digest.
- Reconcile all D1..D7 interim ledger entries.
- Identify superseded digest entries.
- Identify unchanged protected surfaces.
- Identify new protected-surface candidates.
- Verify the current manifest remains unchanged.
- Verify no unexplained drift.
- Prepare the exact proposed re-pin schedule.
- Prepare any proposed new-member schedule.
- Identify required stale test-pin corrections.
- Preserve historical evidence.
- Return a consolidated preservation proposal.

11. Six XM8 Membership Candidates

The following SHALL receive individual membership recommendations.

| Candidate | Required assessment |
|---|---|
| expression_evaluator.py | Language evaluation and type safety |
| uses_resolution.py | Predicate-filtered discovery |
| candidate_selection.py | CSP execution |
| cce_adapter.py | CCE integration |
| accepted_output_journal.py | Collective journal and integrity |
| institutional_provenance.py | Source-origin evidence |

For each, Zed SHALL report:

- Full path.
- Complete SHA-256.
- Whether already a manifest member.
- Whether load-bearing.
- Whether frozen/certified.
- Proposed membership action.
- Regression implications.
- Authority decision required.

Membership calculation:

If all six are genuinely absent and separately approved, membership would increase from 399 to 405.

This is a conditional calculation, not an authorised membership change.

No new pin may be added without explicit Authority.

12. Stale M7 Pin Reconciliation

The four known stale assertions concern:

- stage_executor.py
- accepted_output_journal.py
- replay_contract.py
- replay_harness.py

Zed SHALL:

- Verify complete original and resulting digests.
- Attribute each difference.
- Identify exact affected test constants.
- Determine whether each pin should be updated.
- Preserve historical evidence.
- Prepare the smallest authorised correction.

No stale-pin correction is authorised by this checklist.

13. Preservation Deliverable

Zed SHALL produce:

WS6D-D7-XM8-AND-STALE-PIN-CONSOLIDATED-PRESERVATION-PROPOSAL-01.md

The proposal SHALL include:

- Starting manifest SHA-256.
- Current membership.
- Complete drift inventory.
- Fifteen-lockdown reconciliation.
- Four-stale-pin reconciliation.
- Six membership assessments.
- Proposed manifest diff.
- Proposed test-pin diff.
- Expected resulting membership.
- Regression evidence.
- Historical preservation plan.
- Exact Authority decisions requested.

No manifest modification SHALL occur before a separate preservation instrument.

14. D7 Implementation Acceptance Matrix

The final D7 package SHALL reconcile:

- D7-AC01..AC24.
- LIVE-G0 G0-01..G0-15.
- LIVE-D01..LIVE-D16.
- PROV-D01..PROV-D10.
- REPLAY-D01..REPLAY-D10.

Required result:

Every mandatory gate SHALL receive:

- PASS.
- PASS WITH RECORDED QUALIFICATION, where the governing contract permits.
- FAIL.
- BLOCKED.

A qualification SHALL NOT silently substitute for a mandatory live acceptance requirement.

15. D7 Required Deliverables

- D7-D01: Baseline and LIVE-G0 Verification.
- D7-D02: Live Execution Batch Register.
- D7-D03: Three-Mode Live Conformance.
- D7-D04: Weighted Agreement, Deadlock and Veto Evidence.
- D7-D05: Multi-Round Deliberation.
- D7-D06: Chairman and Arbiter Authority.
- D7-D07: Predicate/CSP Integration.
- D7-D08: Calling-Scena Typed Binding.
- D7-D09: Source-of-Origin Provenance.
- D7-D10: Collective Journalling.
- D7-D11: Replay-Harness Acceptance.
- D7-D12: Final Targeted Integration.
- D7-D13: Complete Unit Regression.
- D7-D14: XM8 and Stale-Pin Preservation Proposal.
- D7-D15: Residual Concerns and Qualifications.
- D7-D16: Final WS6-D Implementation Acceptance and Closure-Readiness Recommendation.

16. Mandatory Stop Conditions

Zed SHALL stop if:

- LIVE-G0 cannot pass.
- An unauthorised provider/model is required.
- Live execution requires prohibited transport changes.
- Governance admission is bypassed.
- A refused member makes an unauthorised provider call.
- CCE ranking silently becomes institutional authority.
- Multiple outputs multiply member voting influence.
- A non-converged outcome is converted into runtime failure.
- An implicit Arbiter or Chairman is activated.
- Replay requires provider/tool calls or Registry rediscovery.
- Provenance fabricates source-of-origin evidence.
- An excluded certified surface requires modification.
- An unexplained XM8 discrepancy appears.
- A frozen contract requires incompatible modification.
- Historical evidence would require rewriting.
- A standing pause prohibits the work.

Return the smallest corrective Authority decision input.

17. Recording and Authority Return

Zed SHALL:

- Record this checklist verbatim.
- Verify the D7 opening baseline.
- Complete LIVE-G0 before every live batch.
- Execute the authorised live scenarios.
- Preserve failed-batch evidence.
- Complete the D7 acceptance matrices.
- Run final targeted integration.
- Run the complete unit suite under §9.
- Reconcile XM8 and stale pins.
- Produce D7-D01..D16.
- Append the milestone to the session log.
- Update Working State additively.
- Preserve all outstanding concerns.
- Make no remote push.
- STOP before WS6-D acceptance, preservation execution or closure.

18. Final Authority Determinations

D-1: D7-AC01..AC24 are mandatory.
D-2: LIVE-G0 G0-01..G0-15 SHALL PASS before every live batch.
D-3: LIVE-D01..LIVE-D16 are mandatory live-conformance scenarios.
D-4: PROV-D01..PROV-D10 are mandatory provenance gates.
D-5: REPLAY-D01..REPLAY-D10 are mandatory replay gates.
D-6: Final targeted integration and complete unit regression are mandatory.
D-7: Fifteen XM8 discrepancies and four stale M7 pins SHALL be reconciled.
D-8: Six XM8 membership candidates SHALL be individually assessed.
D-9: XM8 re-freeze and test-pin correction remain separately authorised.
D-10: WS6-D implementation acceptance and closure remain Authority-reserved.
D-11: All thirteen standing pauses remain binding outside existing narrow WS6-D exceptions.
D-12: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: DIRECT WS6-D D7 FINAL LIVE CONFORMANCE, FULL REGRESSION AND PRESERVATION READINESS

D7: AUTHORISED
LIVE-G0: MANDATORY BEFORE EVERY BATCH
Live acceptance: Three modes, institutional authority and replay
Source-of-origin: Evidence-grounded attribution required
Replay: Actual harness consumption, zero provider/Registry calls
Full regression: Once at final behavioural baseline
XM8: Reconciliation and proposal only
WS6-D closure: Authority-reserved
Remote push: Not authorised

End of Authority Checklist.

---

Acceptance rationale

This checklist establishes a complete evidence chain:

Live model contribution → typed member output → collective evaluation → institutional decision or valid non-convergence → provenance → journal → replay → calling-Scena consumption.

It also prevents three important overclaims:

- Treating mock or component evidence as live inference.
- Treating journal retrieval as complete replay-harness integration.
- Treating Registry definition identity as proof of the factual origin of generated content.

The final D7 return should establish whether WS6-D is ready for implementation acceptance, while keeping XM8 preservation and formal closure under separate Authority control.

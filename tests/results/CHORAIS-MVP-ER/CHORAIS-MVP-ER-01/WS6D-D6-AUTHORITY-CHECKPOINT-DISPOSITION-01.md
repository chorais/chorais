WS6-D D6: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Milestone: D6, Institutional Provenance and Collective Replay
Disposition: GREEN, ACCEPTED WITH SIX RECORDED QUALIFICATIONS. CONTINUE TO D7.

The completed WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-REPORT-01.md supports D6 acceptance. Most importantly, D6-09 is satisfied through actual replay-harness consumption of CollectiveOutcomeRecord, rather than journal lookup alone.

1. D6 Acceptance

| Population | Accepted result |
|---|---|
| D6-IMP01..IMP16 | 16/16 PASS |
| D6-01..D6-18 | 18/18 PASS |
| ORIGIN01..ORIGIN12 | 12/12 PASS |
| RP-01..RP-08 | 8/8 PASS |
| OR-F01..OR-F12 | 12/12 PASS |
| D6 unit suite | 34 passed, 8 subtests |
| D5 regression | 35 passed |
| D4b regression | 36 passed |
| D4a regression | 29 passed, 4 subtests |
| WS6 legacy regression | 144 passed |
| EMR/binding/WS5A regression | 108 passed |
| New non-lockdown functional failures | Zero |

The Authority accepts the implementation and targeted regression evidence.

The preservation-related failures remain outstanding and are not reclassified as passing tests.

2. Principal D6-09 Determination

D6-09: ACCEPTED AS PASS.

The Authority accepts the implemented:

ReplayOrchestrator._run_collective_outcome_replay

Accepted behaviour:

- Consumes an accepted CollectiveOutcomeRecord.
- Resolves the correct execution, stage and decision mode.
- Verifies record integrity.
- Verifies provenance-chain integrity.
- Preserves typed decision values.
- Preserves multi-round evidence.
- Preserves institutional authority evidence.
- Rejects missing or mismatched records.
- Rejects tampering.
- Makes zero provider/tool calls.
- Makes zero Registry/CSP rediscovery calls.
- Preserves legacy replay compatibility.

Governance:

- Current governance refusal prevents record consumption and reuse.
- Historical evidence is not silently replaced or re-executed.

This discharges the previously carried Q-D5-7 replay-harness integration obligation.

3. Source-of-Origin Provenance Acceptance

The Authority accepts the implemented provenance-chain contract.

Accepted capabilities:

- Stable source and contribution identities.
- Source categories.
- Observed, inherited and unavailable evidence classifications.
- Origin and contribution digests.
- Member/output identity.
- Round and execution attribution.
- Chairman procedural evidence.
- Arbiter appointment and adjudication evidence.
- CCE ranking provenance.
- Equal-Voice participation evidence.
- Forward source-to-outcome tracing.
- Backward outcome-to-source tracing.
- Explicit absence where source evidence is unavailable.

Important qualification:

A Registry definition identity is not automatically the factual origin of a generated contribution.

The accepted chain preserves this distinction.

No unsupported source-of-origin claim is authorised.

4. Six Carried Qualifications

| Qualification | Determination |
|---|---|
| Q-D6-1 | Prior-stage origin linkage is component-evidenced; authored end-to-end delivery of binding events remains unproven. |
| Q-D6-2 | Tool-origin provenance is component-only; no authored tool-origin fixture was demonstrated. |
| Q-D6-3 | The journal write-boundary deep-copy defect was found and corrected during D6. |
| Q-D6-4 | Provider identity is evidenced, but model identity is absent on the authored spy pathway; no model identity is fabricated. |
| Q-D6-5 | _docs_text requires raw document dictionaries; double-serialisation is a fixture error. |
| Q-D6-6 | Collective-outcome replay is wired; legacy collective-result replay consumption remains outside D6 scope. |

These qualifications do not block D6 acceptance.

D7 evidence requirements:

D7 SHALL distinguish:

- Live provider/model attribution from component-level provenance.
- Actual authored source-origin evidence from synthetic component evidence.
- Collective-outcome replay from collective-result replay.
- Same-process replay from durable restart.

No stronger capability claim may be made without corresponding evidence.

5. XM8 Preservation

The Authority accepts the D6-1..D6-5 interim drift attribution.

Newly drifted protected surfaces:

- chorais/runtime/replay_contract.py
- chorais/runtime/replay_harness.py

Both changes are attributable to the authorised D6 replay integration.

Final D6 preservation posture:

Manifest SHA-256:

88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922

Membership: 399
Status: LOCKED

The Executor reports:

- Fifteen attributed XM8 lockdown subfailures.
- Four stale M7 digest pins.
- Zero unexplained drift.
- No manifest modification.

D7 membership candidates:

The following six surfaces SHALL be assessed for potential XM8 inclusion:

- expression_evaluator.py
- uses_resolution.py
- candidate_selection.py
- cce_adapter.py
- accepted_output_journal.py
- institutional_provenance.py

No re-freeze or membership addition is authorised by this checkpoint.

6. D7 Commencement Authority

The Authority explicitly directs CONTINUE TO D7.

D7 SHALL complete:

- Governed live LLM conformance.
- Three-mode execution validation.
- Multi-round deliberation evidence.
- Chairman and Arbiter authority validation.
- Predicate/CSP conformance.
- Typed calling-Scena binding.
- Source-of-origin provenance.
- Collective journalling.
- Actual replay-harness consumption.
- Zero-provider-call replay.
- Final targeted integration.
- Complete unit regression.
- XM8 drift reconciliation.
- Preservation proposal.
- WS6-D closure-readiness assessment.

Live safeguards:

LIVE-G0 remains mandatory before every live batch.

The authorised baseline model remains:

gemma4:12b

No mock fallback, response repair, unauthorised provider substitution or governance bypass is permitted.

7. D7 Regression and Preservation

Final regression:

The complete unit suite SHALL run once against the final WS6-D behavioural baseline.

If failures occur:

- Preserve the failure evidence.
- Attribute the cause.
- Remediate within authorised scope.
- Run targeted confirmation.
- Rerun the complete suite where required.

Preservation:

Zed SHALL:

- Recompute all affected protected-file digests.
- Reconcile the fifteen XM8 discrepancies.
- Reconcile the four stale M7 pins.
- Assess the six new membership candidates.
- Verify zero unexplained drift.
- Preserve the current manifest unchanged.
- Return the consolidated re-freeze proposal.

XM8 re-freeze remains separately Authority-reserved.

8. D7 Authority Checkpoint

At D7 completion, Zed SHALL return:

WS6D-D7-LIVE-CONFORMANCE-AND-FINAL-REGRESSION-REPORT-01.md

Together with:

- Live acceptance matrix.
- LIVE-G0 evidence.
- Source-origin provenance evidence.
- Replay-harness conformance.
- Final regression.
- XM8 preservation proposal.
- Residual qualifications.
- WS6-D closure-readiness recommendation.

WS6-D SHALL NOT BE SELF-CERTIFIED AS CLOSED.

9. Final Authority Determinations

D-1: D6 is ACCEPTED WITH SIX RECORDED QUALIFICATIONS.
D-2: D6-09 replay-harness consumption is ACCEPTED.
D-3: Source-of-origin provenance chains are ACCEPTED WITH EVIDENCE QUALIFICATIONS.
D-4: The journal write-boundary correction is ACCEPTED.
D-5: D7 live conformance and final regression are AUTHORISED TO COMMENCE.
D-6: LIVE-G0 and final acceptance evidence are mandatory.
D-7: XM8 re-freeze remains separately authorised.
D-8: WS6-D and WS-6 closure remain Authority-reserved.
D-9: No remote push or publication is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT D6; AUTHORISE D7 LIVE CONFORMANCE, FINAL REGRESSION AND PRESERVATION PREPARATION

D6: ACCEPTED
D7: AUTHORISED
XM8: 399 MEMBERS, LOCKED
Regression: Full suite at D7 completion
Remote push: NOT AUTHORISED

End of D6 Authority Checkpoint.

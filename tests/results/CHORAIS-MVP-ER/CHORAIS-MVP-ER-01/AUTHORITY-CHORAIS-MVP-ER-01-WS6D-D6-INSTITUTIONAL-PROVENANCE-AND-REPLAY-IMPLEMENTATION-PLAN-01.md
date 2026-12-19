# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-PLAN-01

## Institutional Provenance, Source-of-Origin Chains, Collective EMR Replay and Integrity Acceptance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-D
Milestone: D6, Institutional Provenance and Replay
Classification: Binding implementation plan, certified-surface controls and executable acceptance specification
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

### Governing authority

- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-PLAN-AND-ACCEPTANCE-01
- WS6-D D5 Authority Checkpoint Disposition.

### Accepted predecessor evidence

- WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-REPORT-01.md

The D5 implementation established bounded rounds, explicit Chairman and Arbiter authority, and deterministic institutional outcomes. It also identified the remaining replay-harness integration gap as Q-D5-7.

## 1. Purpose

The Authority commissions D6 to establish a complete institutional evidence and recorded-replay contract.

D6 SHALL deliver:

- Versioned institutional collective-outcome records.
- Source-of-origin provenance chains.
- Member contribution and output attribution.
- Multi-round provenance.
- Chairman procedural attribution.
- Arbiter appointment and adjudication attribution.
- CCE ranking and Equal-Voice evidence preservation.
- Conflict-resolution and non-convergence evidence.
- Replay-harness consumption of collective outcomes.
- Integrity verification.
- Explicit missing/conflicting-record failures.
- Legacy EMR compatibility.
- Typed calling-Scena outcome preservation.
- Deterministic replay without provider or Registry rediscovery.

D6 SHALL NOT implement durable cross-process restart, distributed recovery or mesh rebinding.

## 2. Binding Provenance Principle

The Authority establishes:

- Every accepted collective outcome SHALL be traceable through an attributable chain to the recorded sources and execution events that contributed to it.
- The chain SHALL distinguish the original source, the member that consumed or produced the contribution, the execution and materialisation events, any subsequent transformations, the collective evaluation, and the final decision or non-converged outcome.
- Provenance SHALL preserve the difference between evidence that is directly observed, evidence that is inherited from an upstream record, and information that is unavailable.
- Missing provenance SHALL NOT be fabricated.
- A final member identity alone is insufficient to establish source of origin.

## 3. Source-of-Origin Provenance Contract

### 3.1 Required provenance dimensions

Each contribution SHALL preserve the applicable information.

| Dimension | Required evidence |
| --- | --- |
| Origin identity | Source record, authored input, tool result or provider response |
| Origin type | Declared source category |
| Origin reference | Stable reference to the originating evidence |
| Origin digest | Integrity digest where available |
| Authored identity | Persona/cluster declaration and version |
| Member identity | PPRST logical member ID and authored alias |
| Execution identity | Execution ID, stage ID and invocation identity |
| Round identity | Round index and applicable deliberation context |
| Provider/model identity | Actual identity where evidenced |
| Output identity | Member ID and output index |
| Transformation history | Materialisation, projection, ranking or aggregation steps |
| Decision participation | Whether and how the contribution influenced evaluation |
| Governance evidence | Admission, refusal or exclusion |
| Journal reference | Accepted record identity and integrity digest |

The exact field names SHALL be reconciled against existing accepted EMR contracts.

No unnecessary frozen public schema expansion is authorised.

### 3.2 Origin categories

Zed SHALL design a bounded origin vocabulary covering at least:

- Authored Chord input.
- Calling-Scena input.
- Prior stage output.
- Persona-generated output.
- Tool-generated output.
- Provider/model response.
- Registry-resolved object.
- Recorded replay input.
- Collective-derived result.

**Important distinction**

A Registry object may establish the identity of a persona definition without being the original source of a generated claim.

Similarly, a provider response may establish where text was generated without proving the factual origin of every claim within it.

The provenance contract SHALL NOT claim more than its evidence establishes.

## 4. Provenance Chain Representation

The Authority prefers an append-only directed provenance chain, using the existing accepted identity and journal machinery.

Conceptual representation

```
provenance_chain:
  schema_version: 1

  outcome_id: collective-outcome:example

  nodes:
    - id: origin:001
      kind: provider_response
      source_reference: journal:provider-output-001
      digest: "<sha256>"

    - id: contribution:001
      kind: member_output
      member_id: member:example
      authored_alias: Rev
      output_index: 0

    - id: evaluation:001
      kind: equal_voice_evaluation
      decision_mode: both
      round_index: 1

    - id: outcome:001
      kind: collective_outcome
      decision_status: DECIDED

  edges:
    - from: origin:001
      to: contribution:001
      relation: produced

    - from: contribution:001
      to: evaluation:001
      relation: evaluated

    - from: evaluation:001
      to: outcome:001
      relation: contributed_to
```

This is a conceptual schema, not an existing runtime representation.

Mandatory properties

- Every node has a stable identity.
- Every edge has an explicit relationship.
- Origin references are attributable.
- Round and member identities remain stable.
- Transformations are recorded in execution order.
- The chain contains no fabricated nodes.
- Missing origin evidence is explicitly classified.
- Cyclic or invalid references fail integrity validation.
- Replay reconstructs the recorded chain.
- Historical records are not rewritten.

## 5. Source-of-Origin Query Requirements

D6 SHALL support tracing in both directions.

Forward trace

- From a source record to the collective outcome it influenced.

Backward trace

- From a collective outcome to the originating contribution and available source evidence.

Required questions

The accepted provenance chain SHALL be able to answer:

- Which source produced this contribution?
- Which persona or tool consumed the source?
- Which member instance produced the resulting output?
- Which execution and round produced it?
- Which provider/model was used, where evidenced?
- Which output document was selected?
- Was the contribution ranked, agreed with, rejected or excluded?
- Did it influence the final decision?
- Was the final decision made by collective agreement or an appointed Arbiter?
- Which governance decision authorised the operation?

Evidence limitation

- If a source is unavailable, the chain SHALL return an explicit absence classification.
- It SHALL NOT invent an origin or silently substitute another source.

## 6. Institutional Provenance

### 6.1 Chairman

The provenance record SHALL identify:

- Appointed Chairman member ID.
- Authored alias.
- Appointment authority.
- Permitted procedural action.
- Round convened or terminated.
- Governance admission.
- Procedural result.

A Chairman action SHALL NOT be recorded as an adjudication unless separately authorised.

### 6.2 Arbiter

The provenance record SHALL identify:

- Appointed Arbiter member ID.
- Authored alias.
- Appointment contract.
- Authorised conflict class.
- Permission exercised.
- Governance admission.
- Evidence presented.
- Typed adjudication result.
- Rationale.
- Final decision attribution.

No authority may be inferred from the persona name.

### 6.3 Collective decision models

The provenance chain SHALL preserve:

- CCE ranking candidates and scores.
- Engine dissent ratio.
- Member-level dissent ratio.
- Equal-Voice decision values.
- Applied weights and thresholds.
- Decision projection.
- Model compatibility or conflict.
- Conflict-resolution strategy.
- Final decision status.

CCE ranking, Equal-Voice agreement and institutional adjudication SHALL remain independently attributable.

## 7. Multi-Round Provenance

Every deliberation round SHALL preserve:

- Round index.
- Participating member identities.
- Governance eligibility.
- Contribution references.
- Revised contribution references.
- Decision mode.
- Decision status.
- Non-convergence reason.
- Chairman procedural actions.
- Arbiter actions, if applicable.
- Continuation decision.
- Termination classification.

Immutable history

- A later round SHALL NOT overwrite an earlier contribution or decision record.
- Revisions SHALL create new attributable records linked to the prior contribution.

Round identity

- The accepted D5 zero-based round identity remains authoritative.

## 8. EMR Record Contract

### 8.1 Required record classes

Zed SHALL assess and implement the minimum additive record support necessary for:

- Institutional collective outcome.
- Multi-round decision evidence.
- Provenance chain.
- Source-origin references.
- Institutional authority actions.
- Replay selection.

The implementation SHALL reuse existing accepted EMR record and integrity machinery wherever possible.

### 8.2 Integrity

Preserve:

- Canonical-JSON SHA-256.
- Record-version attribution.
- Same-identity/same-digest idempotency.
- Same-identity/different-digest conflict.
- Deep-copy isolation.
- Execution-scope isolation.
- Explicit tamper rejection.
- Legacy record compatibility.

Identity rule

- A record identity SHALL distinguish different rounds and institutional events where required.
- No two distinct accepted events may silently collapse into one journal identity.

## 9. D6-09: Mandatory Replay-Harness Consumption

### 9.1 Principal acceptance requirement

D6-09 SHALL NOT PASS THROUGH JOURNAL LOOKUP ALONE.

The existing replay harness SHALL consume an accepted CollectiveOutcomeRecord and reconstruct the recorded institutional collective outcome.

The test SHALL exercise the actual replay-harness entry point, not merely call a journal lookup helper.

Required sequence

1. Execute an authored collective scenario.
2. Produce an accepted collective-outcome journal record.
3. Preserve the record and provenance chain.
4. Establish a replay execution context.
5. Invoke the accepted replay harness.
6. Locate the recorded collective outcome by its accepted identity.
7. Verify record version and digest.
8. Verify member/output and round identities.
9. Reconstruct the typed collective outcome.
10. Reconstruct the institutional provenance chain.
11. Publish the replayed outcome through the accepted result contract.
12. Verify zero provider calls.
13. Verify zero Registry rediscovery.
14. Compare replayed values and evidence with the accepted recorded outcome.

Every step SHALL be evidenced.

### 9.2 Mandatory D6-09 fixtures

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| RP-01 | Decided collective outcome | Replay a DECIDED Both-mode outcome. Same typed decision; same CCE and Equal-Voice evidence; same member/output identities; same provenance chain; zero provider calls. |
| RP-02 | Non-converged collective outcome | Replay a MODEL_CONFLICT or DEADLOCK. Same unresolved status; decision.reached = false; decision.value_present = false; no fabricated decision value; same reason and evidence; zero provider calls. |
| RP-03 | Multi-round outcome | Replay a two- or three-round deliberation. Exact round sequence; stable member identities; preserved revisions; same final outcome; no new round execution. |
| RP-04 | Arbiter adjudication | Replay an appointed Arbiter decision. Appointment identity preserved; authority and governance evidence preserved; typed adjudication reproduced; no Arbiter reinvocation. |
| RP-05 | Missing collective record | Remove the required collective record from the replay fixture. Explicit missing-record classification; no provider fallback; no Registry rediscovery. |
| RP-06 | Tampered collective record | Alter the recorded outcome or provenance digest. Integrity failure; no accepted replay result; no silent repair. |
| RP-07 | Identity mismatch | Supply a record with an incorrect execution, stage, member or round identity. Explicit identity-mismatch failure; no substitution of a nearby record. |
| RP-08 | Legacy replay | Replay an accepted pre-WS6-D record. Existing legacy interpretation preserved; no new mandatory institutional fields imposed; existing replay behaviour unchanged. |

RP-01..RP-08 SHALL PASS through the replay harness.

## 10. Replay Safety

The replay implementation SHALL NOT:

- Reinvoke an LLM.
- Reinvoke a tool.
- Rediscover Registry candidates.
- Re-execute CSP selection.
- Re-run institutional adjudication.
- Recalculate an alternative decision.
- Replace missing evidence with live output.
- Rewrite accepted historical records.

Governance

- Existing replay governance checks remain binding.
- Where governance revalidation is required, it SHALL occur without changing the historical decision being reconstructed.
- A refusal to reuse a record SHALL be reported as a refusal, not silently repaired through new execution.

## 11. D6 Implementation Increments

I recommend four internal increments.

- D6-I1: Record and Identity Reconciliation — Inventory existing EMR contracts; define minimum additive record extensions; confirm identity/version rules; preserve legacy compatibility. Exit: Record-contract tests green.
- D6-I2: Source-of-Origin Provenance — Implement provenance nodes and relationships; preserve origin references; record transformation and decision participation; establish forward/backward trace. Exit: Provenance-chain tests green.
- D6-I3: Replay-Harness Integration — Wire CollectiveOutcomeRecord consumption; reconstruct typed outcomes; reconstruct provenance chains; implement negative-path integrity handling. Exit: RP-01..RP-08 PASS.
- D6-I4: Integration and Acceptance — Execute institutional and multi-round scenarios; verify calling-Scena output; run targeted regression; reconcile XM8 drift; return the D6 package. Exit: D6 acceptance gates PASS.

Zed MAY progress through I1–I4 within the existing D6 authority, subject to stop conditions.

The mandatory Authority checkpoint occurs before D7.

## 12. D6 Risk Register

| Risk | Consequence | Control |
| --- | --- | --- |
| R-D6-01 | Provenance source fabricated | Evidence-backed origin references only |
| R-D6-02 | Origin identity lost | Stable source and contribution IDs |
| R-D6-03 | Round records collide | Round-aware record identity |
| R-D6-04 | Historical evidence overwritten | Append-only records |
| R-D6-05 | Arbiter authority misattributed | Explicit appointment/permission evidence |
| R-D6-06 | CCE ranking confused with decision | Separate evaluation provenance |
| R-D6-07 | Replay invokes provider | Zero-call assertion |
| R-D6-08 | Replay rediscovers candidates | Zero-Registry-call assertion |
| R-D6-09 | Tampered evidence accepted | Digest and identity validation |
| R-D6-10 | Legacy replay broken | Versioned compatibility fixtures |
| R-D6-11 | Missing source silently substituted | Explicit absence classification |
| R-D6-12 | Frozen EMR contract weakened | Certified-surface checks |
| R-D6-13 | XM8 drift unexplained | Interim ledger reconciliation |
| R-D6-14 | Durable restart falsely claimed | Same-process replay classification |

Every risk SHALL be classified as CONTROL VERIFIED, OPEN WITH MITIGATION, BLOCKING or NOT APPLICABLE.

## 13. Pre-Implementation Checklist

D6-IMP01..IMP16

| Gate | Requirement |
| --- | --- |
| IMP01 | D5 acceptance recorded |
| IMP02 | Current HEAD and working tree attributed |
| IMP03 | XM8 baseline verified |
| IMP04 | Thirteen existing XM8 discrepancies reconciled |
| IMP05 | Exact D6 certified surfaces identified |
| IMP06 | Existing journal record contracts inventoried |
| IMP07 | Existing replay-harness entry point identified |
| IMP08 | CollectiveOutcomeRecord identity verified |
| IMP09 | Record versioning and legacy compatibility specified |
| IMP10 | Source-origin schema specified |
| IMP11 | Provenance-chain integrity specified |
| IMP12 | Institutional authority provenance specified |
| IMP13 | Zero-provider-call replay plan prepared |
| IMP14 | Zero-Registry-rediscovery replay plan prepared |
| IMP15 | Targeted regression baseline recorded |
| IMP16 | No excluded certified surface requires modification |

D6-IMP01..IMP16 SHALL PASS before behavioural implementation.

## 14. Mandatory D6 Acceptance Gates

The previously established D6-01..D6-18 remain binding.

The following evidence requirements strengthen them.

| Gate | Required result |
| --- | --- |
| D6-01 | Institutional outcome record versioned |
| D6-02 | Round identities preserved |
| D6-03 | Member revisions attributable |
| D6-04 | Chairman actions attributable |
| D6-05 | Arbiter authority and rationale preserved |
| D6-06 | CCE and Equal-Voice evidence preserved |
| D6-07 | Decision-mode provenance correct |
| D6-08 | Valid unresolved outcomes journalled |
| D6-09 | Replay harness consumes CollectiveOutcomeRecord; RP-01..RP-08 PASS |
| D6-10 | Replay makes zero provider/tool calls |
| D6-11 | Replay makes zero Registry/CSP rediscovery calls |
| D6-12 | Tampered records rejected |
| D6-13 | Missing records fail explicitly |
| D6-14 | Conflicting records fail explicitly |
| D6-15 | Legacy accepted-output replay compatible |
| D6-16 | Calling-Scena outcome typed and addressable |
| D6-17 | Targeted regression green |
| D6-18 | XM8 drift fully attributed |

D6-01..D6-18 SHALL be individually evidenced.

## 15. Additional Provenance Acceptance Gates

D6-ORIGIN01..ORIGIN12

| Gate | Requirement |
| --- | --- |
| ORIGIN01 | Original source reference preserved |
| ORIGIN02 | Source category recorded |
| ORIGIN03 | Source integrity digest preserved where available |
| ORIGIN04 | Authored member and canonical identity preserved |
| ORIGIN05 | Execution/stage/round identity preserved |
| ORIGIN06 | Provider/model identity recorded where evidenced |
| ORIGIN07 | Output-index identity preserved |
| ORIGIN08 | Transformation chain reconstructable |
| ORIGIN09 | Decision participation attributable |
| ORIGIN10 | Forward source-to-outcome trace works |
| ORIGIN11 | Backward outcome-to-source trace works |
| ORIGIN12 | Missing origin evidence explicit, never fabricated |

D6-ORIGIN01..ORIGIN12 SHALL PASS.

## 16. Executable Provenance Fixtures

OR-F01..OR-F12

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| OR-F01 | Authored input produces member output | Origin linked to contribution |
| OR-F02 | Prior-stage output consumed | Upstream stage identity preserved |
| OR-F03 | Tool result consumed | Tool invocation reference preserved |
| OR-F04 | Provider-generated contribution | Provider/model attribution where evidenced |
| OR-F05 | Multi-output member | Distinct output indices |
| OR-F06 | Member revises contribution in later round | Revision chain preserved |
| OR-F07 | CCE ranks candidate | Ranking transformation recorded |
| OR-F08 | Equal-Voice agreement | Decision participation recorded |
| OR-F09 | Chairman convenes round | Procedural source and authority recorded |
| OR-F10 | Arbiter adjudicates conflict | Appointment, evidence and rationale linked |
| OR-F11 | Outcome traced backward | Origin chain reconstructable |
| OR-F12 | Source evidence unavailable | Explicit absence, no fabricated source |

Each fixture SHALL assert actual provenance nodes, relationships, identities and integrity evidence.

## 17. Regression Policy

D6 remains a normal behavioural milestone.

Required targeted populations

- D6 provenance-chain tests.
- D6 replay-harness tests.
- D5 multi-round deliberation.
- D4b CCE integration.
- D4a weighted agreement.
- WS6-C collective EMR.
- Existing EMR journal and replay.
- Governance and refusal.
- WS-3 binding.
- Relevant legacy WS5/WS6 compatibility.
- XM8 lockdown.

Full unit suite

- Do not run the complete unit suite solely because D6 completes.
- The full suite remains scheduled for D7 unless an authorised parser-regeneration cycle occurs.

Known preservation posture

- The thirteen existing XM8 lockdown failures remain attributed and unresolved.
- Any new D6 drift SHALL be separately recorded.
- No XM8 re-freeze is authorised.

## 18. Certified-Surface and Stop Controls

Zed SHALL verify exact permitted paths and digests before modification.

Candidate surfaces

- chorais/runtime/accepted_output_journal.py
- chorais/runtime/replay_contract.py
- chorais/runtime/replay_harness.py
- Existing collective-result provenance integration in stage_executor.py

Any additional required surface must be returned for Authority approval.

Mandatory stop conditions

Stop if:

- Replay-harness integration requires a second replay engine.
- Existing accepted-output identity semantics must be broken.
- Historical replay requires provider or Registry calls.
- Provenance requires fabricated origin evidence.
- A source cannot be represented without changing an excluded frozen contract.
- Governance refusal is bypassed.
- Arbiter authority is inferred rather than recorded.
- Earlier round records are overwritten.
- An unexplained XM8 discrepancy appears.
- Durable restart is claimed without persistence evidence.
- An excluded certified surface requires modification.
- Historical evidence would require rewriting.

Return the smallest corrective Authority request.

## 19. D6 Completion Deliverables

- D6-D01: Opening and Certified-Surface Compliance.
- D6-D02: Institutional Outcome Record Contract.
- D6-D03: Source-of-Origin Provenance Schema.
- D6-D04: Provenance Chain Construction.
- D6-D05: Chairman and Arbiter Authority Evidence.
- D6-D06: Multi-Round Provenance.
- D6-D07: CCE and Equal-Voice Evidence.
- D6-D08: Collective Replay-Harness Integration.
- D6-D09: RP-01..RP-08 Replay Acceptance Matrix.
- D6-D10: ORIGIN01..ORIGIN12 Acceptance Matrix.
- D6-D11: OR-F01..OR-F12 Fixture Evidence.
- D6-D12: D6-01..D6-18 Acceptance Matrix.
- D6-D13: Targeted Regression and XM8 Drift.
- D6-D14: Residual Qualifications and D7 Dependencies.
- D6-D15: Final Milestone Recommendation.

## 20. Milestone-End Authority Checkpoint

At D6 completion, Zed SHALL:

- Produce D6-D01..D15.
- Complete D6-IMP01..IMP16.
- Complete D6-01..D6-18.
- Complete D6-ORIGIN01..ORIGIN12.
- Execute RP-01..RP-08.
- Execute OR-F01..OR-F12.
- Run tight blast-radius regression.
- Reconcile XM8 interim drift.
- Preserve the CCE engine and Registry boundaries.
- Record the milestone additively.
- Return GREEN / AMBER / RED.
- Request CONTINUE / HOLD / RETURN / STOP.
- STOP before D7.

No silent progression is authorised.

## 21. Final Authority Determinations

- D-1: D6 institutional provenance and replay implementation is AUTHORISED UNDER THE EXISTING D5 CHECKPOINT.
- D-2: Source-of-origin provenance chains are MANDATORY.
- D-3: Provenance SHALL distinguish observed, inherited and unavailable evidence.
- D-4: Forward and backward provenance tracing are mandatory.
- D-5: D6-09 SHALL require actual replay-harness consumption of CollectiveOutcomeRecord.
- D-6: RP-01..RP-08 are mandatory replay fixtures.
- D-7: D6-ORIGIN01..ORIGIN12 and OR-F01..OR-F12 are mandatory.
- D-8: Zero-provider-call and zero-Registry-rediscovery replay remain binding.
- D-9: Existing EMR integrity and legacy compatibility SHALL be preserved.
- D-10: Tight blast-radius regression applies.
- D-11: XM8 re-freeze remains reserved for D7.
- D-12: D7 commencement requires separate Authority approval.
- D-13: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE D6 INSTITUTIONAL PROVENANCE, SOURCE-OF-ORIGIN CHAINS AND REPLAY-HARNESS INTEGRATION

- D6: AUTHORISED
- Replay-harness consumption: MANDATORY
- Source-of-origin provenance: MANDATORY
- Replay: Zero provider calls, zero Registry rediscovery
- Regression: Targeted, tight blast radius
- XM8: 399 MEMBERS, LOCKED
- D7: NOT RELEASED
- Remote push: NOT AUTHORISED

End of Authority Implementation Plan.

---

## Drafting rationale

The plan makes D6-09 an actual replay-harness integration test, rather than a journal-integrity demonstration.

It also establishes source-of-origin provenance as a chain of attributable evidence, allowing Chorais to explain not only which member produced a result, but where the supporting information came from, how it was transformed and how it contributed to the collective decision.

This provides the evidence foundation needed for D7 live conformance and eventual WS-6 closure.

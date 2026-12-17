# RECEIPT-RECORD — WS6-D D0 ADDENDUM 01 RECORDED VERBATIM

- **Recorded by:** Zed (Executor) — FM-M7 Fugue-Fast, additive recording cycle, 2026-12-17.
- **Instrument status:** ISSUED BY AUTHORITY (figurativelycthulhu). Binding design clarification and acceptance-contract addendum supplementing the D0 commission (recorded separately in programme-history).
- **Baseline verified at recording:** HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`; membership 399; status X.M.8 LOCKED.
- **Execution posture:** evidence-only; no behavioural implementation, no certified-surface modification, no XM8 edit, no remote push (§14 D-10..D-13 binding).
- The instrument text below is recorded verbatim. No historical record retrospectively rewritten.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01
WS6-D D0 Design Addendum
Structured Collective Decision Outcomes, Calling-Scena Addressability, Non-Convergence and Concrete Acceptance Criteria

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-D
Milestone: D0, Architectural and Contract Readiness
Classification: Binding design clarification and evidence-only acceptance-contract commission
Status: DRAFT FOR AUTHORITY ISSUE

Controlling commission

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01

This addendum supplements D0. It does not authorise behavioural implementation or modification of frozen contracts.

1. Authority Intent

The Authority determines:

Every valid collective execution SHALL produce an attributable, structured collective outcome that can be inspected by its calling Scena.

A valid outcome may contain a reached decision or a legitimate unresolved state.

The absence of consensus SHALL NOT automatically invalidate the collective execution.

A calling Scena SHALL be able to distinguish decision status, decision value, contributing members, model evaluations, disagreement, deadlock, veto, escalation and supporting evidence through stable WS-3 references.

No decision value SHALL be fabricated for a non-converged outcome.

The Executor SHALL design this contract as an additive extension of the accepted WS6-C collective-result envelope.

2. Proposed Collective Outcome Schema
2.1 Conceptual schema

The following JSON illustrates the intended contract. Field names and serialisation remain subject to D0 design validation.

{
  "collective_outcome": {
    "schema_version": "ws6d-collective-outcome:1.0",
    "execution_status": "completed",
    "decision_status": "DEADLOCK",
    "decision_mode": "equal_voice",
    "decision": {
      "reached": false,
      "value": null,
      "selected_member_id": null,
      "selected_output_index": null
    },
    "reason": {
      "code": "equal_voice_tie",
      "description": "No decision value exceeded the required majority threshold."
    },
    "evaluations": {
      "equal_voice": {
        "procedure": "majority_agreement",
        "eligible_count": 4,
        "abstained_count": 0,
        "threshold": {
          "type": "strict_majority",
          "required_count": 3
        },
        "groups": [
          {
            "value": "APPROVE",
            "count": 2
          },
          {
            "value": "REJECT",
            "count": 2
          }
        ]
      },
      "cce": null
    },
    "resolution": {
      "strategy": "fail_explicit",
      "attempted": false,
      "result": "unresolved"
    },
    "evidence": {
      "member_references": [],
      "dissent_references": [],
      "journal_reference": null
    }
  }
}


This is an illustrative deadlock, not actual execution evidence.

2.2 Mandatory fields

The D0 design SHALL specify:

Field	Requirement
schema_version	Versioned outcome contract
execution_status	Execution completion independent of decision success
decision_status	Typed decision outcome
decision_mode	Authored cluster decision mode
decision.reached	Explicit Boolean
decision.value	Typed value or explicit absence
decision.selected_member_id	Selected logical member identity where applicable
decision.selected_output_index	Selected materialised output identity
reason.code	Machine-readable outcome reason
evaluations.equal_voice	Equal-Voice evidence where evaluated
evaluations.cce	CCE evidence where evaluated
resolution	Conflict-resolution attempt and result
evidence	Provenance and journal references
Invariants
decision.reached = false SHALL prohibit a successful selected decision value.
decision.reached = true SHALL require a valid decision value, subject to the authored schema's treatment of null.
decision_status = DEADLOCK SHALL NOT be represented as a runtime failure when evaluation completed correctly.
decision_mode = both SHALL preserve both model evaluations.
Missing or unevaluated models SHALL be distinguishable from models that returned no decision.
An invalid authored configuration SHALL fail before dispatch.
Governance refusal SHALL not be disguised as a legitimate tie.
The schema SHALL preserve typed values without stringification.
3. Decision-Status Vocabulary

The Authority directs Zed to assess the following closed initial vocabulary.

Status	Execution meaning	Decision value
DECIDED	Valid collective decision reached	Present
NO_AGREEMENT	Insufficient support	Absent
DEADLOCK	Tied competing outcomes	Absent
MODEL_CONFLICT	CCE and Equal-Voice incompatible	Absent unless authorised resolution succeeds
VETOED	Authorised veto prevents decision	Absent
ESCALATED	Referred to authorised authority	Absent pending resolution
AUTHORITY_UNAVAILABLE	Required authority unavailable	Absent
CEILING_EXCEEDED	Deliberation limit reached	Absent
Error distinction

The following remain errors rather than valid collective outcomes:

Invalid authored configuration.
Invalid schema.
Malformed provider output.
Governance violation.
Unauthorised decision procedure.
Integrity failure.
Missing required identity evidence.

The design SHALL specify how these errors interact with the existing frozen runtime error taxonomy.

4. Calling-Scena Output Contract
4.1 Required addressability

The calling Scena SHALL be able to address the collective outcome through the existing WS-3 binding mechanism.

Proposed root
${stages.Deliberate.collective_outcome}

Decision status
${stages.Deliberate.collective_outcome.decision_status}

Decision reached
${stages.Deliberate.collective_outcome.decision.reached}

Decision value
${stages.Deliberate.collective_outcome.decision.value}

Non-convergence reason
${stages.Deliberate.collective_outcome.reason.code}

Equal-Voice evaluation
${stages.Deliberate.collective_outcome.evaluations.equal_voice}

CCE evaluation
${stages.Deliberate.collective_outcome.evaluations.cce}

Conflict resolution
${stages.Deliberate.collective_outcome.resolution.result}

Member contributions

Existing alias-indexed member addressing SHALL remain available:

${stages.Deliberate.members.Rev.outputs.0.statement}


The new collective-outcome object SHALL NOT replace or invalidate the accepted WS6-C member-output contract.

5. Additional Addressable Objects

Zed SHALL design stable references for the following.

5.1 Individual model results
${stages.Deliberate.collective_outcome.evaluations.cce.ranked_candidates}

${stages.Deliberate.collective_outcome.evaluations.equal_voice.groups}

5.2 Dissent and abstention
${stages.Deliberate.collective_outcome.evidence.dissent_references}

${stages.Deliberate.collective_outcome.evaluations.equal_voice.abstained_count}

5.3 Selected identity
${stages.Deliberate.collective_outcome.decision.selected_member_id}

${stages.Deliberate.collective_outcome.decision.selected_output_index}

5.4 Journal evidence
${stages.Deliberate.collective_outcome.evidence.journal_reference}

5.5 Institutional resolution

Where an authorised Arbiter or Chairman participates, the outcome SHALL expose:

Appointed authority identity.
Applicable authority contract.
Resolution action.
Resolution result.
Rationale.
Escalation reference.
Governance evidence.

The exact nested schema remains a D0 design deliverable.

6. WS-3 Binding Semantics

The design SHALL preserve the existing single authoritative WS-3 resolver.

Mandatory rules
The collective outcome is a typed object.
Nested fields remain addressable.
Arrays remain zero-indexed.
Missing fields fail explicitly.
A non-converged decision does not fabricate a value.
Explicit null and missing fields remain distinguishable.
Existing selected.value references remain backward-compatible.
Existing members.<alias>.outputs.<index> references remain backward-compatible.
No second binding resolver is authorised.
No silent fallback to first_non_empty is permitted.
Important design question

Zed SHALL determine whether:

${stages.Deliberate.collective_outcome.decision.value}


may resolve to explicit null for non-convergence or must produce an absence classification.

My preferred contract is explicit null when the outcome exists but no decision was reached, provided that the existing WS-3 null/absence semantics permit it without ambiguity.

The calling Scena should inspect decision.reached before consuming the value.

7. Valid Non-Convergence Acceptance

The Authority establishes that non-convergence is a legitimate collective outcome.

Required example

Four eligible members produce:

Two APPROVE.
Two REJECT.

Under strict majority:

Execution completes.
Agreement evaluation completes.
No majority exists.
Decision status is DEADLOCK.
decision.reached is false.
No selected decision value is fabricated.
The calling Scena can inspect the result.
The outcome is journalled.
Recorded replay reproduces the deadlock without provider calls.

This scenario SHALL NOT be accepted as a runtime error merely because no collective decision was reached.

8. Concrete Acceptance Criteria

The following acceptance population is added to the D0 commission.

D0-OUT01..D0-OUT24
Gate	Required outcome
OUT01	Versioned collective-outcome schema defined
OUT02	Execution status separated from decision status
OUT03	Closed decision-status vocabulary specified
OUT04	Typed decision values preserved
OUT05	No decision value fabricated for non-convergence
OUT06	Explicit null versus absence contract defined
OUT07	CCE-Only outcome represented
OUT08	Equal-Voice outcome represented
OUT09	Both-mode outcome preserves both evaluations
OUT10	CCE ranking ties represented
OUT11	Equal-Voice 50/50 deadlock represented
OUT12	Abstention-adjusted majority handled
OUT13	Model conflict represented without silent preference
OUT14	Authorised veto represented
OUT15	Arbiter resolution attributable
OUT16	Chairman procedural activity attributable
OUT17	Calling Scena can inspect decision status
OUT18	Calling Scena can inspect non-convergence reason
OUT19	Calling Scena can inspect both model evaluations
OUT20	Alias-indexed member references remain compatible
OUT21	Missing references fail explicitly
OUT22	Valid unresolved outcomes journalled
OUT23	Recorded replay reproduces unresolved outcomes with zero provider calls
OUT24	Existing WS6-C contracts remain compatible

D0-OUT01..OUT24 SHALL be individually evidenced.

A design gate passes when the contract, compatibility approach and proposed acceptance fixture are fully specified. It does not imply implementation.

9. Required Design Fixtures

Zed SHALL prepare proposed fixtures for:

CCE-Only ranked decision.
CCE-Only ranking tie.
CCE veto.
Equal-Voice unanimous agreement.
Equal-Voice majority agreement.
Equal-Voice 50/50 deadlock.
Equal-Voice abstention-adjusted majority.
Both-mode compatible outcomes.
Both-mode model conflict.
Both-mode deadlock with CCE ranking available.
Valid unresolved outcome consumed downstream.
Invalid configuration rejected before dispatch.
Missing decision value.
Explicit null decision value.
Journalled unresolved outcome.
Replay of unresolved outcome without provider calls.
Appointed Arbiter resolution.
Missing/refused Arbiter.
Chairman procedural action without casting vote.
Legacy WS6-C compatibility.

Fixtures SHALL include expected typed outputs and negative-path classifications.

10. Additional D0 Deliverables

The original WS6D-D0-D01..D18 remain mandatory.

The following are added:

WS6D-D0-D19: Versioned Collective Outcome Schema.

WS6D-D0-D20: Calling-Scena WS-3 Binding Contract.

WS6D-D0-D21: Non-Convergence and Deadlock Fixture Specification.

WS6D-D0-D22: Execution-versus-Decision Status Compatibility Assessment.

WS6D-D0-D23: Institutional Outcome Provenance and Replay Schema.

WS6D-D0-D24: D0-OUT01..OUT24 Acceptance Matrix.

11. Required Design Questions

Zed SHALL explicitly determine:

Can collective_outcome be added to the existing stage result without changing frozen public signatures?
Can valid non-convergence be represented without raising a runtime error?
Does WS-3 preserve explicit null distinctly from missing fields?
Can a calling Scena branch on decision.reached?
Can CCE ranking evidence be mapped to typed member/output identities?
How should a CCE tie be represented?
How should a CCE veto interact with Equal-Voice agreement?
What is the precedence between governance refusal, veto, deadlock and Arbiter adjudication?
How should an unresolved result be journalled?
Can historical replay reproduce the outcome without Registry discovery or provider calls?
Can existing WS6-C selected.value consumers remain compatible?
Which certified surfaces require modification?
Which standing-pause exceptions would be required for implementation?
Does the proposed outcome schema require a new concern or Authority decision?
Can the entire design be implemented without introducing a second binding resolver?
12. Certified-Surface and Preservation Assessment

Zed SHALL assess the proposed outcome contract against:

chorais/runtime/stage_executor.py
Existing WS-3 binding machinery.
chorais/runtime/accepted_output_journal.py
chorais/runtime/replay_contract.py
chorais/runtime/replay_harness.py
Effective IR and PPRST.
Chord grammar/parser.
CCE consensus interfaces.

The assessment SHALL identify:

Required modifications.
Frozen public contracts.
XM8-pinned surfaces.
New versioned schema obligations.
Compatibility requirements.
Negative-path tests.
Required Authority exceptions.

No modification is authorised by this addendum.

13. Recording and Return

Zed SHALL:

Record this addendum verbatim.
Preserve the original D0 commission.
Incorporate D0-OUT01..OUT24.
Produce WS6D-D0-D19..D24.
Reconcile D0-G01..G24.
Update the D0 implementation-readiness assessment.
Record any frozen-contract conflicts.
Append the design milestone to the session log.
Update Working State additively.
Preserve the XM8 baseline.
Return one consolidated D0 design package.
Await the next Authority commission.

No behavioural implementation, manifest edit, consensus wiring or remote push is authorised.

14. Final Authority Determination

D-1: Structured collective outcomes are MANDATORY.

D-2: Legitimate non-convergence SHALL be a VALID COLLECTIVE EXECUTION RESULT.

D-3: Decision status and execution status SHALL remain distinct.

D-4: The calling Scena SHALL receive addressable decision and evidence objects.

D-5: CCE, Equal-Voice and Both modes SHALL use one versioned outcome contract.

D-6: 50/50 deadlock SHALL remain a valid non-converged outcome.

D-7: No selected decision value may be fabricated.

D-8: Existing WS-3 and WS6-C contracts SHALL remain compatible.

D-9: D0-OUT01..OUT24 and WS6D-D0-D19..D24 are MANDATORY.

D-10: No behavioural implementation or certified-surface modification is authorised.

D-11: O-R10 and all thirteen standing pauses remain binding.

D-12: XM8 remains locked at 399 members.

D-13: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AMEND WS6-D D0 DESIGN TO REQUIRE STRUCTURED, ADDRESSABLE COLLECTIVE OUTCOMES AND VALID NON-CONVERGENCE

Decision modes: CCE-Only / Equal-Voice / Both
Outcome schema: Versioned, typed, addressable
Deadlock: Valid outcome
Calling Scena: Explicit decision/evidence access
Replay: Zero provider calls
WS6-C compatibility: Mandatory
Behavioural implementation: Not authorised
Remote push: Not authorised

End of Authority Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01

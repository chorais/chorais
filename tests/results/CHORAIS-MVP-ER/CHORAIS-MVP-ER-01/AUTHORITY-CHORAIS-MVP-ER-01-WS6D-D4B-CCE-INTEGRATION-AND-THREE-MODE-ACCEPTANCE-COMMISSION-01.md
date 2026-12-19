# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01

WS6-D D4b: CCE Integration, Three-Mode Collective Decisions, Conflict Detection and Governed Non-Convergence

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D, Advanced Collective and Institutional Intelligence
Milestone: D4b, CCE Integration and Three-Mode Execution
Classification: Bounded implementation commission and mandatory acceptance specification
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-THREE-MODE-COLLECTIVE-DECISION-AND-INSTITUTIONAL-CONTRACT-DESIGN-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D0-DECISION-OUTCOME-SCHEMA-SCENA-BINDING-AND-ACCEPTANCE-ADDENDUM-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01
WS6-D D4a Authority Checkpoint Disposition.

Accepted predecessor evidence

WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-REPORT-01.md

D4a completed its 12 opening gates, 20 acceptance gates and 24 fixtures. The existing CCE engine remained unchanged and unwired.

## 1. Purpose

The Authority commissions D4b to implement the accepted three-mode collective decision architecture.

The milestone SHALL deliver:

CCE-Only execution.
Equal-Voice compatibility.
Both-mode independent evaluation.
A bounded CCE adapter.
Typed decision projection.
Ranking-tie detection.
CCE veto evidence.
Member-level governed veto.
Explicit model-conflict detection.
Valid non-converged collective outcomes.
Calling-Scena addressability.
Collective provenance.
Journalled decision evidence.
Recorded replay.
Legacy WS6-C/D4a compatibility.

D4b SHALL NOT implement multi-round deliberation, Chairman procedure or Arbiter adjudication.

Those remain D5 responsibilities.

## 2. Binding Architectural Model

The Authority confirms three distinct decision operations.

| Operation | Responsibility |
| --- | --- |
| CCE ranking | Evaluate and rank eligible contribution candidates |
| Equal-Voice agreement | Evaluate typed decisions from eligible members |
| Institutional adjudication | Exercise explicitly appointed authority over unresolved outcomes |

D4b implements the first two and their combined evaluation.

Institutional adjudication remains inactive.

Mandatory separation

A highest-ranked CCE candidate SHALL NOT automatically become an Equal-Voice majority decision.

An Equal-Voice majority SHALL NOT silently override an authorised veto.

A conflict between valid CCE and Equal-Voice outcomes SHALL NOT be resolved by implicit preference.

## 3. Authorised Decision Modes

The accepted mode vocabulary is:

- `cce_only`
- `equal_voice`
- `both`

The implementation SHALL use the existing WS6-D configuration-carriage contract.

### 3.1 CCE-Only

The cluster SHALL:

Evaluate eligible contributions through CCE.
Preserve candidate ranking evidence.
Preserve scoring and dissent evidence.
Identify the highest-ranked eligible candidate where unambiguous.
Apply only authorised ranking and veto rules.
Produce a typed collective outcome.
Return explicit non-convergence when selection is unresolved.

Ranking versus decision

The CCE engine's `selected_persona_id` is ranking evidence.

It SHALL NOT automatically establish `decision_status = DECIDED`.

A completed decision requires an explicitly authorised ranking-to-decision policy.

### 3.2 Equal-Voice

The accepted WS6-C and D4a agreement machinery remains authoritative.

D4b SHALL preserve:

- `first_non_empty` compatibility.
- `unanimous_agreement`.
- `majority_agreement`.
- `weighted_majority`, where explicitly configured.
- Existing abstention rules.
- Existing governed veto.
- Existing non-convergence semantics.

No existing Equal-Voice result may change merely because the CCE adapter has been introduced.

### 3.3 Both

Both mode SHALL:

Evaluate CCE ranking.
Evaluate Equal-Voice agreement.
Preserve both results independently.
Project the CCE-ranked contribution onto the authored typed decision field.
Compare the two outcomes.
Produce a compatible decision where the authored contract permits.
Produce `MODEL_CONFLICT` where valid outcomes disagree.
Preserve deadlock, veto and insufficient-agreement evidence.
Avoid implicit arbitration.
Journal the complete combined evaluation.

Default conflict handling

Until D5 implements authorised conflict-resolution execution:

Unresolved conflicts SHALL return valid non-converged outcomes.

No automatic Arbiter, Chairman, additional round or escalation is authorised.

## 4. Certified-Surface Authority

### 4.1 Primary implementation surface

File:

`chorais/runtime/stage_executor.py`

The accepted D4a resulting digest is:

`5a4258ba083de6b157cba100aa09b8bb70b3463a7e0cdfe1300264b1219be2e2`

Zed SHALL independently verify the current digest before modification.

Permitted changes

CCE adapter invocation.
Mode dispatch.
CCE candidate construction.
Typed decision projection.
Both-mode evaluation.
Ranking-tie handling.
Model-conflict detection.
Collective-outcome enrichment.
Provenance integration.
Journal integration through existing accepted interfaces.

### 4.2 Adapter implementation

A narrowly scoped adapter may be introduced within the approved runtime integration boundary.

The adapter SHALL:

Reuse the existing CCE engine.
Preserve existing member identity.
Preserve output-index identity.
Avoid introducing a second consensus engine.
Avoid modifying CCE ranking algorithms.
Avoid modifying Registry selection.
Preserve WS6-C and D4a compatibility.

Any new adapter file SHALL be identified in the certified-surface inventory and considered for D7 XM8 membership.

### 4.3 Excluded surfaces

Without separate Authority, Zed SHALL NOT modify:

`cognition/consensus/engine.py`
Registry implementations.
Chord grammar or generated parser.
Provider transports.
`chorais/runtime/parallel_coordinator.py`
Unrelated EMR record contracts.
Distributed runtime or mesh machinery.

The CCE engine SHALL remain byte-identical.

## 5. CCE Adapter Contract

### 5.1 Input mapping

The adapter SHALL map accepted WS6-C identities into CCE's persona-oriented input contract.

Required identity preservation

Each candidate SHALL retain:

Logical member ID.
Authored alias.
Canonical persona identity.
Output index.
Candidate identity.
Governance eligibility.
Typed contribution.
Applicable scoring evidence.

Multiple outputs

A member producing three outputs MAY contribute three CCE ranking candidates.

However:

The same member SHALL contribute only one participation unit to Equal-Voice agreement.

### 5.2 Candidate and member counts

The outcome SHALL preserve:

`candidate_count`
`eligible_member_count`

These counts SHALL remain distinct.

Mandatory invariant

`eligible_member_count <= candidate_count`

This relationship applies where every eligible member has at least one valid candidate. Zed SHALL explicitly classify members excluded for missing or invalid candidate output rather than silently treating them as eligible.

Candidate multiplicity SHALL NOT change member-level agreement weight.

### 5.3 CCE result mapping

The adapter SHALL preserve:

Ranked candidates.
Selected ranked candidate identity.
Scores and weights where provided.
Engine dissent ratio.
Engine veto flag.
Ranking mode.
Ranking rationale.
Applicable candidate metadata.

No CCE result field may silently acquire a different meaning.

## 6. Dissent and Veto

D4b SHALL preserve two distinct dissent measures.

Engine dissent

The existing CCE engine's document-level dissent ratio.

Member dissent

The accepted D4a member-level dissent ratio.

Member-level dissent remains authoritative for governed institutional veto.

Mandatory outcome evidence

The outcome SHALL identify:

`engine_dissent_ratio`
`member_dissent_ratio`
Applied veto-policy identity.
Veto threshold.
Veto result.
Whether the engine's veto flag was informational or consequential.

The engine's `veto_triggered` SHALL NOT automatically become a binding institutional veto.

Governance

A refused member SHALL NOT:

Contribute to eligible agreement.
Exercise veto.
Become the selected institutional decision-maker.
Bypass admission through CCE ranking.

## 7. Ranking Ties

CCE ranking ties SHALL be handled explicitly.

Required behaviour

Where the highest-ranked candidates cannot be distinguished under the accepted ranking contract:

Decision status: `NO_AGREEMENT`

Reason: `cce_ranking_tie`

This SHALL remain distinct from Equal-Voice:

Decision status: `DEADLOCK`

Reason: `equal_voice_tie`

No random tie-break or silent first-candidate selection is permitted.

Important implementation requirement

If the existing CCE engine returns an ordered winner despite equal scores, the adapter SHALL independently establish whether the ranking is semantically unambiguous under the authorised policy.

The engine's incidental ordering SHALL NOT become an unapproved tie-break.

## 8. Typed Decision Projection

Both mode requires a shared decision projection.

Required contract

An authored decision field SHALL identify the typed value to compare.

Conceptually:

```
decision_projection:
  field: verdict
  comparison: typed_exact
```

Mandatory semantics

CCE candidate identity resolves to its originating output document.
The authored field is extracted from that document.
The field's Chord type is preserved.
Equal-Voice uses its accepted member-level projection.
Values are compared using deterministic typed equality.
Missing or incompatible values produce explicit non-success.
No natural-language similarity is inferred.
No implicit numeric/string coercion occurs.

Multiple-output reconciliation

The adapter SHALL preserve the distinction between:

A ranked output document.
Its originating member.
The member's single Equal-Voice decision value.

These identities SHALL NOT be collapsed.

## 9. Valid Non-Convergence

D4b SHALL preserve the accepted outcome vocabulary:

- `DECIDED`
- `NO_AGREEMENT`
- `DEADLOCK`
- `MODEL_CONFLICT`
- `VETOED`
- `ESCALATED`
- `AUTHORITY_UNAVAILABLE`
- `CEILING_EXCEEDED`

Only statuses applicable to D4b need executable producers at this milestone.

Mandatory rule

A cluster may execute successfully without reaching a collective decision.

For an unresolved outcome:

```json
{
  "execution_status": "completed",
  "decision_status": "MODEL_CONFLICT",
  "decision": {
    "reached": false,
    "value_present": false
  },
  "reason": {
    "code": "model_conflict"
  }
}
```

This is an illustrative representation.

Required invariants

No fabricated decision value.
No fabricated selected member.
No runtime failure merely because agreement was not reached.
Explicit reason.
Attributable model evaluations.
Downstream addressability.
Journalled evidence.
Recorded replay.

## 10. Calling-Scena Addressability

The collective outcome SHALL remain available through the existing WS-3 resolver.

Required references

`${stages.Deliberate.collective_outcome.decision_status}`
`${stages.Deliberate.collective_outcome.decision.reached}`
`${stages.Deliberate.collective_outcome.reason.code}`
`${stages.Deliberate.collective_outcome.evaluations.cce}`
`${stages.Deliberate.collective_outcome.evaluations.equal_voice}`

Both-mode evidence

The calling Scena SHALL be able to inspect both evaluations independently.

The outcome SHALL NOT replace existing:

`${stages.Deliberate.members.Rev.outputs.0.statement}`

Absence semantics

Where no decision is reached:

`decision.value_present = false`.
`decision.value` is omitted.
Accessing the absent value fails explicitly.

No WS-3 null-semantics modification is authorised.

## 11. D4b Pre-Implementation Checklist

### D4B-IMP01..IMP16

| Gate | Requirement |
| --- | --- |
| IMP01 | D4a Authority acceptance recorded |
| IMP02 | Current HEAD and working tree attributed |
| IMP03 | XM8 baseline independently verified |
| IMP04 | Thirteen existing XM8 discrepancies reconciled |
| IMP05 | `stage_executor.py` current digest verified |
| IMP06 | CCE engine digest verified |
| IMP07 | CCE input/output contract inventoried |
| IMP08 | Adapter identity mapping specified |
| IMP09 | Candidate/member multiplicity rules confirmed |
| IMP10 | Typed decision projection specified |
| IMP11 | Ranking-tie contract specified |
| IMP12 | Engine/member dissent separation confirmed |
| IMP13 | Governance and veto precedence confirmed |
| IMP14 | Journal/replay integration boundary confirmed |
| IMP15 | Targeted regression baseline established |
| IMP16 | No excluded certified surface requires modification |

D4B-IMP01..IMP16 SHALL PASS before behavioural edits.

## 12. Mandatory Acceptance Gates

### D4B-AC01..AC24

| Gate | Required result |
| --- | --- |
| AC01 | CCE engine remains byte-identical |
| AC02 | CCE-Only mode executes |
| AC03 | Equal-Voice mode remains compatible |
| AC04 | Both mode executes independent evaluations |
| AC05 | CCE input identity mapping is correct |
| AC06 | Ranked output indices remain attributable |
| AC07 | Candidate multiplicity does not multiply member participation |
| AC08 | Candidate/member counts remain distinct |
| AC09 | Typed decision projection is correct |
| AC10 | Ranking ties produce explicit non-convergence |
| AC11 | Equal-Voice deadlock remains distinct |
| AC12 | Engine dissent and member dissent remain separate |
| AC13 | Governed veto uses authorised member-level policy |
| AC14 | Governance refusal excludes prohibited participation |
| AC15 | Compatible Both-mode results produce an authorised decision |
| AC16 | Incompatible Both-mode results produce MODEL_CONFLICT |
| AC17 | No implicit Arbiter or Chairman |
| AC18 | No silent conflict-resolution fallback |
| AC19 | Non-convergence is a valid collective outcome |
| AC20 | Calling Scena can inspect both evaluations |
| AC21 | Collective journal preserves actual mode and result |
| AC22 | Recorded replay requires zero provider calls |
| AC23 | Legacy WS6-C/D4a behaviour remains compatible |
| AC24 | Targeted regression and XM8 drift attribution pass |

All twenty-four gates SHALL be individually evidenced.

## 13. Mandatory Acceptance Fixtures

### D4B-F01..F32

A. CCE-Only

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F01 | Valid CCE ranking | Ranked evidence produced |
| F02 | Authorised ranking-to-decision policy | DECIDED |
| F03 | Ranking without decision authority | No fabricated decision |
| F04 | Equal highest-ranked scores | NO_AGREEMENT |
| F05 | CCE dissent-ratio veto | Engine veto evidence preserved |
| F06 | Governance-refused candidate | Excluded |
| F07 | Missing ranking evidence | Explicit non-success |
| F08 | Invalid CCE configuration | Pre-dispatch failure |

B. Equal-Voice Compatibility

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F09 | Legacy majority agreement | Unchanged |
| F10 | Weighted majority | Unchanged |
| F11 | Equal-Voice 50/50 | DEADLOCK |
| F12 | Dissent below authorised veto threshold | No veto |

C. Both Mode

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F13 | Compatible CCE and Equal-Voice decisions | DECIDED |
| F14 | CCE and Equal-Voice disagree | MODEL_CONFLICT |
| F15 | Equal-Voice deadlock, CCE ranking available | Valid unresolved outcome |
| F16 | CCE ranking tie, Equal-Voice decision available | Explicit unresolved classification |
| F17 | Authorised veto conflicts with majority | VETOED |
| F18 | Missing decision projection | Explicit non-success |
| F19 | Incompatible typed projections | Explicit non-success |
| F20 | Both mode without conflict-resolution authority | No implicit arbitration |

D. Multiplicity and Identity

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F21 | One member, three outputs | Three ranking candidates, one participation |
| F22 | Multiple outputs with conflicting decision values | Member excluded from Equal-Voice |
| F23 | Alias/member/output identity mapping | Exact attribution |
| F24 | Candidate ordering permutation | Deterministic result and evidence |
| F25 | Document/member dissent ratios differ | Member-level veto authoritative |

E. Governance, Binding and Replay

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F26 | Refused member attempts veto | No veto authority |
| F27 | Valid unresolved outcome consumed downstream | Typed status and reason |
| F28 | Both evaluations consumed downstream | Independent addressability |
| F29 | Journalled CCE-Only outcome | Correct mode and evidence |
| F30 | Journalled Both-mode conflict | Correct non-convergence evidence |
| F31 | Recorded replay | Zero provider calls |
| F32 | Legacy mode-absent cluster | Byte-compatible accepted behaviour |

D4B-F01..F32 SHALL have executable assertions and individually recorded outcomes.

Component-only evidence SHALL NOT substitute for required canonical cluster execution.

## 14. Regression Policy

D4b is a normal behavioural milestone.

Mandatory targeted populations

Zed SHALL run:

D4b adapter tests.
D4a weighted-agreement tests.
WS6-C governed-agreement tests.
WS6-C R-28 multiple-output tests.
WS6-B collective-result tests.
D1 institutional configuration tests.
D2 typed-expression and conditional tests affected by the integration.
D3 CSP compatibility tests.
Governance and refusal tests.
EMR journal and replay tests.
WS-3 downstream binding tests.
Targeted XM8 lockdown checks.

Full unit suite

Do not run the complete unit suite solely because D4b completes.

The next mandatory full-suite run remains D7, unless an authorised parser-regeneration cycle is required.

XM8

The thirteen existing attributed discrepancies remain recorded failures.

New D4b drift SHALL be recorded separately.

No manifest modification or re-freeze is authorised.

## 15. D4b Required Deliverables

D4B-D01: Opening and Certified-Surface Compliance.

D4B-D02: CCE Adapter Contract and Implementation.

D4B-D03: CCE-Only Mode Conformance.

D4B-D04: Equal-Voice Compatibility.

D4B-D05: Both-Mode Evaluation and Conflict Detection.

D4B-D06: Typed Decision Projection.

D4B-D07: Candidate Multiplicity and Member Participation.

D4B-D08: Dissent and Veto Evidence.

D4B-D09: Valid Non-Convergence and Calling-Scena Binding.

D4B-D10: Governance and Refusal Conformance.

D4B-D11: Journal and Replay Evidence.

D4B-D12: D4B-AC01..AC24 Acceptance Matrix.

D4B-D13: D4B-F01..F32 Fixture Matrix.

D4B-D14: Targeted Regression and XM8 Drift.

D4B-D15: Residual Concerns and Qualifications.

D4B-D16: Final Milestone Recommendation.

## 16. Stop Conditions

Zed SHALL stop and return if:

The CCE engine requires modification.
An excluded certified surface must change.
Ranking silently becomes institutional decision authority.
Multiple outputs increase member voting weight.
Engine dissent is substituted for member-level veto evidence.
Governance refusal can be overridden.
CCE ranking ties are resolved through incidental ordering.
Both-mode disagreement is silently resolved.
Valid non-convergence becomes a runtime failure.
An implicit Arbiter or Chairman is activated.
Historical replay requires provider reinvocation or Registry rediscovery.
Legacy WS6-C/D4a behaviour changes.
An unexplained XM8 discrepancy appears.
A frozen contract requires incompatible modification.
A standing pause prohibits the work.

The Executor SHALL return the smallest corrective Authority decision input.

## 17. Milestone-End Authority Checkpoint

At D4b completion, Zed SHALL:

Complete D4B-IMP01..IMP16.
Complete D4B-AC01..AC24.
Execute D4B-F01..F32.
Run tight blast-radius regression.
Verify CCE engine immutability.
Reconcile XM8 interim drift.
Produce D4B-D01..D16.
Append the milestone to the session log.
Update Working State additively.
Return GREEN / AMBER / RED.
Request CONTINUE / HOLD / RETURN / STOP.
STOP before D5.

No silent progression is authorised.

## 18. Final Authority Determinations

D-1: D4b CCE integration and three-mode execution are COMMISSIONED.

D-2: The CCE engine SHALL remain behaviourally unchanged.

D-3: CCE ranking, Equal-Voice agreement and institutional adjudication remain distinct.

D-4: CCE-Only and Both-mode execution SHALL be explicitly authored.

D-5: Member-level participation and veto remain authoritative.

D-6: Ranking ties and model conflicts SHALL produce explicit non-convergence.

D-7: No implicit Arbiter, Chairman or conflict-resolution fallback is authorised.

D-8: Valid non-convergence SHALL remain a successful collective execution result.

D-9: D4B-IMP01..IMP16, D4B-AC01..AC24 and D4B-F01..F32 are mandatory.

D-10: Tight blast-radius regression applies.

D-11: XM8 re-freeze remains reserved for D7.

D-12: D5 commencement requires separate Authority approval.

D-13: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE D4b CCE INTEGRATION AND THREE-MODE COLLECTIVE DECISION IMPLEMENTATION

D4b: AUTHORISED
CCE engine: UNCHANGED, ADAPTER-ONLY INTEGRATION
Decision modes: CCE-Only / Equal-Voice / Both
Non-convergence: VALID COLLECTIVE OUTCOME
Veto: MEMBER-LEVEL GOVERNED AUTHORITY
Regression: TIGHT BLAST RADIUS
XM8: 399 MEMBERS, LOCKED
D5: NOT RELEASED
Remote push: NOT AUTHORISED

End of Authority Commission.

---

## Implementation guidance (Authority commentary, recorded with the commission)

The highest-risk D4b boundary is the translation of CCE's ranked candidates into collective decisions.

Zed must demonstrate that:

Ranking evidence does not silently confer decision authority.
Multiple output documents do not multiply member participation.
The engine's dissent ratio does not silently become a binding veto.
A conflict between CCE and Equal-Voice remains unresolved unless an authorised resolution rule applies.
The calling Scena can inspect the complete result, including legitimate non-convergence.

The D4b checkpoint should receive focused Authority scrutiny before D5 introduces multi-round deliberation and institutional arbitration.

---

*Executor recording note: recorded verbatim from the Authority transmittal of 2026-12-19, including the implementation-guidance commentary, immediately after the D4a acceptance commits `eb9fdd9f` / `c6b9f76a` / `762755c0` and the D4a Authority Checkpoint Disposition record (zero XM8-manifest delta verified; XM8 remains 399 members, SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, LOCKED).*

# AUTHORITY-CHORAIS-MVP-ER-01-WS7-M4-ON_ERROR-TRANSITION-RECONCILIATION-AND-ACCEPTANCE-COMMISSION-01

Deterministic Error Routing, Authored-Order Precedence, AD-5 Graph Compatibility, Ambiguity Resolution and Transition Evidence

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-7, Governance, Provenance and Execution Evidence
Milestone: W7-M4, ON_ERROR Transition Reconciliation
Classification: Conditional behavioural implementation commission with architectural compatibility gates
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## Governing instruments

- AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01
- WS-7 W7-M3 Authority Checkpoint Disposition.
- Applicable XM8, M7, FCQR, standing-pause, governance and replay instruments.

## Accepted predecessor evidence

- WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-REPORT-01.md
- WS7-PRE-IMPLEMENTATION-EVIDENCE-REPORT-01.md
- WS7-M3-IMPLEMENTATION-REPORT-01.md

M3 established digest-protected ErrorTerminationRecord evidence while retaining the existing stage-router selection semantics.

## 1. Purpose

The Authority commissions W7-M4 to reconcile the accepted ON_ERROR transition architecture.

The milestone SHALL:

- Verify stage-level and graph-level routing contracts.
- Complete the AD-5 compatibility assessment.
- Establish deterministic authored-order precedence.
- Establish explicit priority handling.
- Establish a fail-closed ambiguity rule.
- Preserve governance refusal precedence.
- Remove dormant transition-attribute branches where authorised.
- Preserve transition identity and provenance.
- Preserve termination semantics.
- Preserve journal and replay integrity.
- Preserve legacy routing compatibility.
- Produce the WS-LE ON_ERROR prerequisite contract.

W7-M4 SHALL NOT implement Chord's future on error statement.

That remains unified WS-LE scope.

## 2. Two-Gate Execution Model

### M4-GATE-A: AD-5 Architectural Compatibility

Classification: Mandatory pre-edit compatibility gate.

Zed SHALL:

- Inventory both routing engines.
- Execute the AD-5 compatibility fixtures.
- Compare their observable semantics.
- Determine whether lossless lowering is possible.
- Identify incompatible behaviours.
- Produce a certified-surface impact assessment.
- Return the compatibility verdict.

#### Permitted outcomes

- A. LOSSLESS — Every required graph-routing semantic has an equivalent canonical-stage representation.
- B. CONDITIONALLY LOSSLESS — Equivalent behaviour is possible only with explicitly identified, bounded additions to the canonical transition contract.
- C. NOT LOSSLESS — At least one required graph-routing semantic cannot be preserved.

#### Binding rule

A LOSSLESS verdict is necessary but not sufficient to authorise graph-to-stage lowering.

Any graph integration requires a separate Authority release specifying the exact certified surfaces and accepted compatibility contract.

A CONDITIONALLY LOSSLESS or NOT LOSSLESS verdict SHALL return for architectural adjudication.

No graph integration may proceed automatically.

### M4-GATE-B: Stage-Router Implementation

Subject to the pre-edit checks and certified-surface authority, Zed MAY implement:

- Authored-order transition precedence.
- Explicit priority handling where already represented.
- Deterministic ambiguity rejection.
- Dormant-branch removal.
- Additive routing evidence.
- Existing termination compatibility.
- Restrictions

- No graph-to-stage lowering.
- No new routing engine.
- No change to Registry resolution.
- No retry expansion.
- No recovery implementation.
- No governance bypass.
- No new Chord grammar.

M4-GATE-B SHALL stop at the milestone-end Authority checkpoint.

## 3. AD-5 Compatibility Contract

The Authority confirms two existing routing domains.

### Stage-level

DefaultTransitionRouter

Operates over accepted stage transitions and returns a canonical NextStep.

### Graph-level

ErrorRouter

Operates over ErrorRouteIR within the assembly-node execution domain.

The D0 assessment established that the graph router is executable, rather than merely declared.

### Mandatory comparison

Zed SHALL examine:

- Error matching.
- Route ordering.
- Priority.
- Wildcard behaviour.
- Multiple matching routes.
- Fan-out.
- fail_fast.
- Target identity.
- Source identity.
- Governance precedence.
- Trace events.
- Termination.
- Replay.
- Error identity.
- Unmatched errors.
- Invalid targets.

No equivalence may be inferred merely because both engines use the term ON_ERROR.

## 4. AD-5 Executable Compatibility Matrix

### AD5-C01..C20

The following twenty fixtures are mandatory.

Each SHALL exercise both routing representations where supported and compare their actual observable behaviour.

| Fixture | Scenario | Required evidence |
|---|---|---|
| AD5-C01 | One matching error route | Same selected target |
| AD5-C02 | No matching error route | Equivalent explicit failure/termination |
| AD5-C03 | Two routes, distinct error predicates | Correct predicate-specific selection |
| AD5-C04 | Two matching routes | Ordering and multiplicity comparison |
| AD5-C05 | Wildcard any route | Wildcard matching preserved |
| AD5-C06 | Specific route plus wildcard | Precedence and fallback semantics |
| AD5-C07 | Multiple graph matches | Fan-out cardinality preserved |
| AD5-C08 | Graph fail_fast = true | Immediate termination semantics preserved |
| AD5-C09 | Graph fail_fast = false | Continuation semantics preserved |
| AD5-C10 | Unknown target node/stage | Explicit target-validation failure |
| AD5-C11 | Stage identity versus node identity | Lossless identity translation |
| AD5-C12 | Error identity translation | Canonical and original codes preserved |
| AD5-C13 | Governance refusal | No handler or routing bypass |
| AD5-C14 | Explicit route priority | Deterministic priority interpretation |
| AD5-C15 | Authored-order reversal | Observable ordering comparison |
| AD5-C16 | Duplicate route identity | Explicit conflict/ambiguity handling |
| AD5-C17 | Trace-event production | Event identity and ordering preserved |
| AD5-C18 | Journalled transition evidence | Equivalent attributable selection |
| AD5-C19 | Recorded replay | Same routing outcome, zero provider calls |
| AD5-C20 | Legacy graph and stage fixtures | Existing behaviour preserved |

### Fixture requirements

Each fixture SHALL record:

- Stage-router input.
- Graph-router input.
- Authored source order.
- Explicit priority, if present.
- Matched predicates.
- Selected target or targets.
- Execution cardinality.
- fail_fast disposition.
- Governance result.
- Trace events.
- Termination kind and reason.
- Journal identity.
- Replay result.
- Compatibility verdict.

### Acceptance classification

Each fixture SHALL be classified:

- EQUIVALENT
- EQUIVALENT WITH EXPLICIT ADAPTER CONTRACT
- INCOMPATIBLE
- NOT APPLICABLE, with justification.

A fixture that demonstrates an incompatibility may PASS as an architectural assessment fixture, provided the incompatibility is correctly identified and no prohibited integration occurs.

AD5-C01..C20 require 20/20 evidenced assessments, not 20 claims of equivalence.

## 5. AD-5 Compatibility Decision Matrix

The Executor SHALL return:

| Dimension | Stage-level contract | Graph-level contract | Lossless? | Required action |
|---|---|---|---|---|
| Matching | Exact/predicate-based | ErrorRouteIR matching | TBD | Reconcile |
| Ordering | Transition selection | Graph route selection | TBD | Reconcile |
| Priority | Accepted stage representation | Graph representation | TBD | Assess |
| Wildcard | Stage predicate support | any | TBD | Assess |
| Fan-out | Canonical NextStep | Multiple graph targets | TBD | Assess |
| fail_fast | Stage termination | Graph-specific behaviour | TBD | Assess |
| Identity | Stage ID | Node ID | TBD | Translate |
| Trace | Stage transition events | Graph events | TBD | Map |
| Replay | Recorded stage evidence | Graph evidence | TBD | Map |
| Governance | Existing refusal precedence | Graph admission | TBD | Preserve |

### Critical condition

If the canonical NextStep contract cannot represent graph fan-out without changing its meaning, Zed SHALL NOT approximate fan-out as first-match selection.

Likewise, graph fail_fast SHALL NOT be silently converted into ordinary stage termination unless the effects are demonstrably equivalent.

## 6. Authored-Order Precedence

The Authority ratifies authored-order precedence as the target stage-router contract.

### Required ordering

1. Governance refusal precedence.
2. Explicit priority, where already supported.
3. Authored source order.
4. Explicit ambiguity failure where ordering cannot determine an authorised choice.

### No incidental lexicographic selection

Target-stage names SHALL NOT determine which error handler wins.

### Compatibility requirement

Before implementation, Zed SHALL demonstrate:

- Existing transition ordering.
- Proposed ordering.
- Every changed selection.
- Any previously accepted authored Scena affected.
- Any changed trace event.
- Any changed termination outcome.

No compatibility change may be hidden by test re-pinning.

## 7. Ambiguity Rule

The Authority establishes the following preferred contract:

Multiple matching error transitions at the same effective priority SHALL be rejected unless the accepted authored-order contract explicitly establishes a unique winner.

### Required treatment

- Duplicate transition IDs: explicit validation failure.
- Conflicting same-priority routes: explicit ambiguity classification.
- Unknown priority: explicit validation failure.
- Unmatched error: existing termination behaviour.
- Governance refusal: terminal precedence.

### Compatibility safeguard

Zed SHALL not introduce a new canonical error code solely to express ambiguity.

The implementation SHALL reuse an accepted classification or return for Authority approval.

## 8. Dormant ON_ERROR Branch Removal

The accepted AD-7 determination covers dormant attribute access in:

- chorais/runtime/transition_router.py
- The corresponding run_chord.py execution path.

### Authorised treatment

Zed MAY remove a branch only after proving:

- The referenced attribute is absent from the executable transition contract.
- The branch is unreachable for accepted inputs.
- Its removal changes no accepted selection.
- Governance precedence remains unchanged.
- Trace and termination outputs remain compatible.
- Targeted regression passes.

### Certified-surface condition

The exact run_chord.py path and digest SHALL be verified before editing.

If it is outside the certified M4 schedule, Zed SHALL return for an additional narrow Authority grant.

No broad dead-code cleanup is authorised.

## 9. Routing Evidence and Replay

W7-M4 SHALL reuse the accepted M3 ErrorTerminationRecord.

### Required evidence

Where a route is selected, preserve:

- Original error identity.
- Canonical error identity.
- Source stage.
- Selected transition identity.
- Destination.
- Effective priority.
- Authored order.
- Selection reason.
- Governance disposition.
- Termination or continuation result.

### Replay

Recorded reconstruction SHALL:

- Verify the journal digest.
- Preserve the selected transition.
- Preserve termination.
- Preserve governance evidence.
- Make zero provider/tool calls.
- Make zero Registry/CSP rediscovery calls.

Full replay-harness integration remains reserved to W7-M6.

No replay-harness modification is authorised by M4.

## 10. Certified-Surface Schedule

### 10.1 Primary M4 surfaces

| Surface | Permitted purpose |
|---|---|
| chorais/runtime/transition_router.py | Stage routing precedence, ambiguity and dead-branch correction |
| chorais/runtime/state_transition.py | Transition identity/ordering carriage where required |
| chorais/runtime/accepted_output_journal.py | Additive routing evidence only |
| chorais/runtime/stage_executor.py | Existing transition evidence integration only |
| chorais/runtime/errors.py | Existing error classification compatibility |

### Conditional surfaces

- Authoritative run_chord.py path.
- Graph ErrorRouter implementation.
- ErrorRouteIR lowering.
- Relevant IR/validator surfaces.

Conditional surfaces are assessment-only unless separately authorised.

### Required pre-edit inventory

For every proposed modification:

- Exact path.
- Current SHA-256.
- XM8 membership.
- M7 pin status.
- Frozen-contract status.
- Intended edit.
- Authority basis.
- Targeted tests.
- Expected drift.

No blanket permission is granted beyond the identified M4 purposes.

## 11. Pre-Implementation Checklist

### W7-M4-IMP01..IMP18

| Gate | Requirement |
|---|---|
| IMP01 | M3 acceptance recorded |
| IMP02 | Current HEAD and working tree attributed |
| IMP03 | XM8 manifest verified |
| IMP04 | M1–M3 drift reconciled |
| IMP05 | Eight M7 version pins verified |
| IMP06 | Stage router baseline captured |
| IMP07 | Graph router baseline captured |
| IMP08 | AD5-C01..C20 fixture specification complete |
| IMP09 | Graph/stage identity mapping assessed |
| IMP10 | Wildcard and fan-out compatibility assessed |
| IMP11 | fail_fast compatibility assessed |
| IMP12 | Authored-order compatibility matrix prepared |
| IMP13 | Ambiguity rule specified |
| IMP14 | Governance precedence baselined |
| IMP15 | Dormant-branch reachability established |
| IMP16 | Certified-surface digests verified |
| IMP17 | Targeted regression baseline recorded |
| IMP18 | No excluded surface requires modification |

W7-M4-IMP01..IMP18 SHALL PASS before stage-router behavioural edits.

## 12. M4 Acceptance Gates

### W7-M4-AC01..AC24

| Gate | Required result |
|---|---|
| AC01 | AD-5 matrix complete |
| AC02 | Stage/graph routing domains correctly identified |
| AC03 | Graph compatibility verdict evidence-backed |
| AC04 | No unauthorised graph lowering |
| AC05 | Authored-order precedence deterministic |
| AC06 | Explicit priority honoured |
| AC07 | Multiple-match ambiguity handled explicitly |
| AC08 | Duplicate transition IDs rejected |
| AC09 | Governance refusal precedence preserved |
| AC10 | Existing unmatched-error termination preserved |
| AC11 | Unknown target fails explicitly |
| AC12 | Dormant branch removal compatible |
| AC13 | Original error identity preserved |
| AC14 | Canonical error identity preserved |
| AC15 | Transition identity attributable |
| AC16 | Routing evidence digest reproducible |
| AC17 | Recorded reconstruction preserves selection |
| AC18 | Zero provider/tool calls during reconstruction |
| AC19 | Zero Registry/CSP rediscovery |
| AC20 | Legacy stage-router compatibility |
| AC21 | Legacy graph-router compatibility |
| AC22 | No retry or recovery change |
| AC23 | Governance and EMR compatibility |
| AC24 | Targeted regression and XM8 drift attribution pass |

W7-M4-AC01..AC24 require 24/24 PASS.

AC03 may PASS by demonstrating that lossless lowering is not possible, provided graph integration remains prohibited and the incompatibility is returned for Authority determination.

## 13. Executable Stage-Router Acceptance Fixtures

### W7-M4-F01..F28

#### A. Ordering and priority

| Fixture | Scenario | Expected result |
|---|---|---|
| F01 | One matching error transition | Correct target |
| F02 | Two non-overlapping predicates | Correct predicate match |
| F03 | Two matching routes, different authored order | Authored-order result |
| F04 | Explicit priorities | Higher priority selected |
| F05 | Same-priority overlapping routes | Explicit ambiguity |
| F06 | Duplicate transition IDs | Validation failure |
| F07 | Unknown priority | Typed validation failure |
| F08 | Lexicographic target-name reversal | No incidental lexical preference |

#### B. Governance and failure

| Fixture | Scenario | Expected result |
|---|---|---|
| F09 | Governance refusal with handler present | No handler selected |
| F10 | Critical governance error | Terminal refusal |
| F11 | No matching error route | Existing termination |
| F12 | Unknown target stage | Explicit failure |
| F13 | Valid collective DEADLOCK | Not routed as execution error |
| F14 | Valid MODEL_CONFLICT | Not routed as execution error |
| F15 | Dormant attribute branch reachability | Proven unreachable |
| F16 | Branch removed | Existing route behaviour unchanged |
| F17 | Legacy single-route Scena | Byte-compatible |
| F18 | Legacy graph route | Behaviour unchanged |
| F19 | Graph wildcard any | Existing graph behaviour preserved |
| F20 | Graph fan-out | Existing graph cardinality preserved |
| F21 | Graph fail_fast | Existing graph termination preserved |
| F22 | Selected route evidence | Correct transition identity |
| F23 | Authored-order evidence | Source order attributable |
| F24 | Priority evidence | Effective priority attributable |
| F25 | Journalled transition | Digest-valid |
| F26 | Recorded reconstruction | Same selected route |
| F27 | Provider/Registry spies | Zero calls |
| F28 | Legacy WS6-D/W7-M3 regression | No functional regression |

#### C. Dormant branch and compatibility

#### D. Evidence and replay

All twenty-eight fixtures SHALL contain executable assertions.

## 14. Mandatory Negative Paths

### W7-M4-NEG01..NEG12

| Gate | Required rejection |
|---|---|
| NEG01 | Duplicate transition identity |
| NEG02 | Ambiguous same-priority matches |
| NEG03 | Unsupported priority |
| NEG04 | Unknown destination |
| NEG05 | Invalid error predicate |
| NEG06 | Governance refusal offered to handler |
| NEG07 | Graph wildcard loss |
| NEG08 | Graph fan-out collapse |
| NEG09 | fail_fast semantic loss |
| NEG10 | Tampered transition evidence |
| NEG11 | Cross-execution replay identity mismatch |
| NEG12 | Retry or recovery behaviour introduced |

Each negative path SHALL verify the expected error classification or explicit incompatibility finding.

## 15. Regression Policy

W7-M4 is a normal behavioural milestone.

### Mandatory targeted populations

- Stage transition router.
- Graph ErrorRouter.
- ErrorRouteIR validation.
- W7-M3 error termination.
- W7-M2 taxonomy.
- W7-M1 governance evidence.
- WS-3 binding.
- WS-4 coordination.
- WS5-A/B/C execution.
- WS6-C/D collective execution.
- EMR journal/replay.
- Governance refusal.
- Chord sanity.
- XM8 lockdown and M7 pins.

### Full suite

Do not run the complete unit suite solely because M4 completes.

The next mandatory full suite remains W7-M7, unless an authorised parser-regeneration cycle occurs.

### Preservation

The existing fourteen attributed XM8 discrepancies remain outstanding.

New M4 drift SHALL be recorded separately.

No manifest re-freeze or M7 re-pin is authorised.

## 16. Risk and Rollback

### W7-M4-R01..R12

| Risk | Required control |
|---|---|
| R01 | Graph fan-out lost: AD5-C07 |
| R02 | Wildcard semantics lost: AD5-C05/C06 |
| R03 | fail_fast weakened: AD5-C08/C09 |
| R04 | Identity mapping ambiguous: AD5-C11 |
| R05 | Governance bypass: F09/F10 |
| R06 | Authored-order compatibility break: F03/F08 |
| R07 | Ambiguous routing silently selected: F05 |
| R08 | Dormant-branch removal changes behaviour: F15/F16 |
| R09 | Journal/replay mismatch: F25/F26 |
| R10 | Retry/recovery scope creep: NEG12 |
| R11 | XM8 drift: interim ledger |
| R12 | Frozen-contract change: stop-and-return |

### Rollback procedure

If M4 changes cannot be safely remediated:

1. Stop execution.
2. Preserve failing evidence.
3. Preserve the source diff.
4. Restore only authorised M4 implementation surfaces to their verified M3 digests.
5. Preserve additive governance records.
6. Recompute protected digests.
7. Run M3 and legacy routing regression.
8. Return for Authority.

No destructive reset or historical rewrite is authorised.

## 17. Required Deliverables

- W7-M4-D01: Opening and Certified-Surface Compliance.
- W7-M4-D02: Stage-Router Baseline.
- W7-M4-D03: Graph-Router Baseline.
- W7-M4-D04: AD-5 Compatibility Matrix.
- W7-M4-D05: Authored-Order Precedence Contract.
- W7-M4-D06: Priority and Ambiguity Contract.
- W7-M4-D07: Governance and Refusal Conformance.
- W7-M4-D08: Dormant-Branch Reachability and Removal.
- W7-M4-D09: Routing Evidence and Replay.
- W7-M4-D10: W7-M4-AC01..AC24 Matrix.
- W7-M4-D11: AD5-C01..C20 Fixture Evidence.
- W7-M4-D12: W7-M4-F01..F28 Fixture Evidence.
- W7-M4-D13: W7-M4-NEG01..NEG12 Evidence.
- W7-M4-D14: Targeted Regression and XM8 Drift.
- W7-M4-D15: Risk, Rollback and Residual Qualifications.
- W7-M4-D16: Final Milestone Recommendation.

## 18. Mandatory Authority Return

At M4 completion, Zed SHALL:

- Complete W7-M4-IMP01..IMP18.
- Complete AD5-C01..C20.
- Complete W7-M4-AC01..AC24.
- Execute W7-M4-F01..F28.
- Execute W7-M4-NEG01..NEG12.
- Produce W7-M4-D01..D16.
- Run tight blast-radius regression.
- Reconcile XM8/M7 drift.
- Preserve all standing pauses.
- Record the milestone additively.
- Return GREEN / AMBER / RED.
- Request CONTINUE / HOLD / RETURN / STOP.
- STOP before W7-M5.

No silent progression is authorised.

## 19. Stop Conditions

Zed SHALL stop if:

- Graph-to-stage lowering is attempted without separate Authority.
- Wildcard or fan-out semantics would be lost.
- fail_fast semantics would change.
- Governance refusal can be bypassed.
- Authored-order precedence creates an unadjudicated compatibility break.
- A second routing engine becomes necessary.
- A frozen public contract must change incompatibly.
- An excluded certified surface requires modification.
- Replay integrity is weakened.
- Retry or recovery behaviour changes.
- An unexplained XM8 discrepancy appears.
- Historical evidence would require rewriting.

Return the smallest corrective Authority decision input.

## 20. Recording Direction

Zed SHALL:

- Record this commission verbatim.
- Verify the starting baseline.
- Complete M4-GATE-A.
- Implement only the authorised M4-GATE-B scope.
- Execute the mandatory fixtures.
- Run targeted regression.
- Maintain the interim drift ledger.
- Produce W7-M4-D01..D16.
- Append the milestone to the session log.
- Update Working State additively.
- Preserve FCQR statuses.
- Preserve all thirteen standing pauses.
- Make no remote push.
- STOP before M5.

No new .fugue/work/ population or historical rewriting is authorised.

## 21. Final Authority Determinations

- D-1: W7-M4 ON_ERROR reconciliation is COMMISSIONED.
- D-2: M4-GATE-A AD-5 compatibility assessment is MANDATORY.
- D-3: Graph-to-stage lowering remains SEPARATELY AUTHORISED.
- D-4: Authored-order precedence is the accepted target.
- D-5: Multiple-match ambiguity SHALL fail explicitly under the ratified contract.
- D-6: Governance refusal precedence SHALL remain unchanged.
- D-7: Dormant-branch removal is narrowly authorised subject to reachability and certified-surface evidence.
- D-8: W7-M4-IMP01..IMP18, AC01..AC24, AD5-C01..C20, F01..F28 and NEG01..NEG12 are mandatory.
- D-9: Tight blast-radius regression applies.
- D-10: XM8 re-freeze remains separately authorised.
- D-11: W7-M5 commencement requires separate Authority approval.
- D-12: All thirteen standing pauses remain binding.
- D-13: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE W7-M4 STAGE-ROUTER RECONCILIATION WITH MANDATORY AD-5 COMPATIBILITY GATE

W7-M4: AUTHORISED
AD-5: COMPATIBILITY ASSESSMENT MANDATORY
Graph integration: NOT AUTHORISED
Stage routing: BOUNDED CORRECTION
Regression: TARGETED
XM8: 405 MEMBERS, LOCKED
W7-M5: NOT RELEASED
Remote push: NOT AUTHORISED

End of Authority Commission.

## Drafting rationale

The commission deliberately separates proving architectural compatibility from changing routing behaviour.

The twenty AD-5 fixtures establish whether graph routing can be lowered without losing its accepted semantics. The twenty-eight stage-router fixtures then test authored-order precedence, ambiguity handling, governance integrity and replay.

This prevents W7-M4 from treating two independently functioning routing systems as interchangeable merely because they both implement error transitions.

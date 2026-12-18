# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-CANDIDATE-SELECTION-PROCESS-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01

WS6-D Candidate Selection Process: Deterministic Selection, Registry Stewardship, PPRST Resolution and Replayable Evidence

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-D
Milestone: D3, Candidate Selection Process
Classification: Bounded behavioural implementation commission and mandatory milestone acceptance
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing authority
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02
WS6-D D0 Three-Mode Collective Decision Design and Acceptance Addendum.
WS6-C Final Design Acceptance and Candidate Selection Process Boundary.
WS6-D D2 Final Authority Acceptance and D3 Progression.
Applicable Registry, Candidate Set, governance, EMR and preservation contracts.
Accepted implementation evidence
WS6D-D2-COMM02-COMPLETION-RETURN-D01-D18-01.md
WS6D-D2-COMM02-L5-INDEXING-INTEGRATION-REPORT-01.md

The accepted D2 foundation includes predicate-filtered uses, versioned policy carriage, immutable lexical bindings, typed expressions, conditional execution and literal ordinal indexing.

## 1. Purpose

The Authority commissions D3 to implement the accepted Candidate Selection Process (CSP) architecture.

D3 SHALL establish:

Candidate discovery through existing authorised interfaces.
Predicate-filtered candidate eligibility.
Explicit referenced selection-policy resolution.
Deterministic policy application.
Singular selected-object binding.
Explicit zero-candidate and ambiguity outcomes.
Candidate Set and selection provenance.
Stable PPRST logical member identity.
Replayable resolution evidence.
Existing Registry and WS6-C compatibility.

D3 SHALL NOT introduce Registry-owned selection or general Registry modification.

## 2. Binding Architectural Separation

The Authority confirms four distinct responsibilities.

| Operation | Responsibility |
| --- | --- |
| Registry stewardship | Registered objects, identities and policy definitions |
| Candidate discovery | Produce candidate objects and discovery evidence |
| Predicate filtering | Determine candidate eligibility |
| Candidate Selection Process | Apply an authorised policy and produce a selected binding |

Governance controls the admissibility of each operation.

Mandatory invariant

The Candidate Selection Process SHALL consume an eligible Candidate Set and apply an explicitly referenced, versioned selection policy.

It SHALL produce one attributable selected identity or an explicit non-success result.

It SHALL NOT silently choose the first candidate, invent a policy, reinterpret filtering as ranking or bypass governance.

The existing Registry remains a custodian and policy steward.

## 3. D3 Implementation Scope

### 3.1 Authorised capabilities

Zed MAY implement:

Consumer-side CSP evaluation.
Selection-policy reference validation.
Deterministic candidate ordering.
Candidate identity and eligibility preservation.
Explicit ambiguity handling.
PPRST selected-binding integration.
Resolution-event provenance.
Candidate-set integrity evidence.
Selection-result integrity evidence.
Historical replay from recorded selection.
Fail-closed unsupported-policy handling.

### 3.2 Excluded capabilities

D3 SHALL NOT implement:

Registry API changes.
Registry-owned selection.
Unauthorised policy-definition creation.
Inline ad-hoc ranking strategies.
Random candidate selection.
CCE consensus ranking.
Equal-Voice agreement changes.
Institutional Arbiter adjudication.
Chairman authority.
Mesh rediscovery or execution rebinding.
Dynamic membership.
Durable restart infrastructure.
General provider-selection redesign.

These remain separately governed.

## 4. Candidate Selection Contract

### 4.1 Input

The CSP SHALL consume a validated resolution request containing:

| Field | Requirement |
| --- | --- |
| resolution_symbol | Authored symbol or alias |
| resolver_identity | Authorised resolver name and version |
| object_type | Registered object category |
| query | Authored resolution query |
| predicates | Accepted typed filtering contract |
| candidate_set | Eligible candidate objects |
| selection_policy | Referenced policy identity and version |
| governance_context | Applicable admission and eligibility evidence |
| execution_scope | Programme, stage and execution identity |

These are logical contract fields. Zed SHALL reuse existing accepted representations wherever possible.

No new frozen public schema is authorised merely by this table.

### 4.2 Output

The CSP SHALL produce one of:

SELECTED

Exactly one eligible Registry object is selected under the authorised policy.

NO_CANDIDATE

No eligible candidate remains.

AMBIGUOUS

The authorised policy cannot distinguish multiple eligible candidates.

POLICY_UNAVAILABLE

The referenced policy cannot be resolved or validated.

POLICY_INVALID

The policy is incompatible with the request or candidate population.

REFUSED

Governance prohibits selection.

These are proposed typed classifications. Zed SHALL reconcile them with the existing frozen error and result contracts before introducing new runtime codes.

Mandatory distinction

A failed resolution SHALL NOT be represented as a successfully selected member.

## 5. Selection-Policy Requirements

### 5.1 Registry stewardship

A selection policy SHALL be identified by an explicit reference.

The reference SHALL preserve:

Policy identity.
Policy version.
Applicable object types.
Ordering semantics.
Tie behaviour.
Determinism requirements.
Provenance.

No request may embed an arbitrary executable ranking algorithm.

### 5.2 Deterministic evaluation

Given the same:

Eligible Candidate Set.
Policy identity and version.
Policy parameters.
Governance context.

the selection result SHALL be reproducible.

Candidate discovery order SHALL NOT silently determine the winner.

Tie handling

Where multiple candidates remain equally ranked:

Apply only an explicitly authorised tie rule.
Otherwise return AMBIGUOUS.
Do not silently choose the first candidate.
Do not introduce random selection.

### 5.3 One-candidate behaviour

An exact-reference request with one eligible candidate SHALL remain compatible with the accepted WS6-C resolution contract.

Where an authored selection policy is required, it SHALL still be validated.

A one-candidate result SHALL NOT bypass governance.

## 6. Predicate and Ranking Separation

The accepted D2 uses implementation SHALL remain authoritative for predicate filtering.

Required sequence

Validate the resolution request.
Resolve the applicable Registry object population.
Apply authorised predicates.
Record the eligible Candidate Set.
Resolve the referenced selection policy.
Apply the policy.
Validate the selected identity.
Establish the PPRST binding.
Record resolution evidence.

Invariants

Filtering may exclude candidates.
Ranking may order candidates.
Selection may choose an eligible candidate.
Governance may refuse the operation.
Ranking SHALL NOT silently filter candidates.
Policy carriage SHALL NOT itself imply policy execution.

## 7. PPRST Integration

D3 SHALL preserve the accepted Effective IR Persistent Predicate-Ready Resolution Symbol Table.

Required identity separation

Authored symbol

The name used in Chord.

Logical member identity

The stable member-instance identity established under Strategy A.

Selected Registry-object identity

The object selected by CSP.

Physical execution binding

The actual execution resource, where applicable.

Mandatory requirements

The authored alias remains authoritative for WS-3 references.
The logical member ID remains stable within its accepted identity scope.
Candidate selection does not re-key the logical member.
The selected Registry object is separately attributable.
No canonical-name fallback bypasses an alias.
Historical replay uses the recorded selected identity.
No second PPRST or binding resolver is introduced.

## 8. Resolution Evidence Contract

Every exercised CSP operation SHALL preserve:

Resolution-event identity.
Authored symbol.
Resolver identity and version.
Query specification.
Predicate specification.
Candidate Set identity.
Candidate membership and ordering.
Candidate-set integrity digest.
Governance eligibility and exclusions.
Selection-policy identity and version.
Applied policy parameters.
Selected candidate identity, if any.
Selection-result digest.
Explicit non-success classification.
Logical member identity.
Applicable execution identity.

Integrity

Evidence SHALL use the accepted canonical serialisation and digest conventions.

No candidate may disappear from the recorded selection evidence merely because it was not selected.

## 9. Historical Replay

D3 SHALL preserve the established distinction between historical replay and new resolution.

Historical replay

SHALL:

Use recorded Candidate Set and selected-binding evidence.
Verify integrity.
Preserve logical identity.
Reconstruct the accepted selection.
Make zero Registry rediscovery calls.
Make zero provider calls.
Reject missing or tampered records.

Future recovery

A new candidate search following failure or disconnection is a separate resolution event.

It is not historical replay.

D3 does not authorise mesh recovery, replacement execution or physical rebinding.

## 10. Certified-Surface Controls

Before implementation, Zed SHALL reconcile the proposed D3 changes against the accepted certified-surface schedule.

Candidate integration surfaces

Existing D2 uses resolution implementation.
Existing Candidate Set contracts.
Effective IR/PPRST carriage.
Existing Registry-consumer interfaces.
Resolution provenance.
Existing journal and replay integration.
Targeted tests and fixtures.

For each proposed modification, record:

Exact repository path.
Current SHA-256.
XM8 membership.
Frozen-contract status.
Intended change.
Authority basis.
Required tests.

Restricted surfaces

The following SHALL NOT be modified without separate Authority:

Registry implementations and APIs.
cognition/consensus/engine.py.
Provider transports.
Chord grammar and generated parser, except under separately applicable language authority.
WS-4 coordinator.
Unrelated EMR record contracts.
Distributed runtime and mesh machinery.

An excluded surface requirement triggers a stop-and-return.

## 11. Pre-Implementation Checklist

D3-IMP01..D3-IMP16

| Gate | Required result |
| --- | --- |
| IMP01 | D2 closure recorded |
| IMP02 | D2 local completion commit reconciled |
| IMP03 | Repository HEAD and working tree attributed |
| IMP04 | XM8 manifest and membership verified |
| IMP05 | Thirteen existing XM8 discrepancies reconciled |
| IMP06 | Exact D3 certified surfaces identified |
| IMP07 | Existing Candidate Set contract inventoried |
| IMP08 | Referenced policy contract verified |
| IMP09 | D2 filtering semantics preserved |
| IMP10 | PPRST identity contract preserved |
| IMP11 | Governance admission boundary confirmed |
| IMP12 | Selection and non-success classifications specified |
| IMP13 | Resolution evidence schema specified |
| IMP14 | Replay integration boundary confirmed |
| IMP15 | Targeted regression baseline established |
| IMP16 | No excluded surface requires modification |

D3-IMP01..IMP16 SHALL PASS before behavioural implementation.

If an existing policy contract cannot support the proposed operation, Zed SHALL return the smallest Authority decision input rather than inventing a policy.

## 12. D3 Acceptance Test Matrix

The Authority establishes D3-AC01..D3-AC20.

| Gate | Mandatory acceptance |
| --- | --- |
| AC01 | One eligible candidate resolves correctly |
| AC02 | Multiple eligible candidates form an attributable Candidate Set |
| AC03 | Zero eligible candidates fail explicitly |
| AC04 | Deterministic policy selects the correct candidate |
| AC05 | Candidate input-order permutation does not change selection |
| AC06 | Missing policy fails explicitly |
| AC07 | Invalid policy version fails explicitly |
| AC08 | Unsupported policy/object-type combination fails |
| AC09 | Ambiguous ranking produces explicit non-success |
| AC10 | No implicit first-match selection occurs |
| AC11 | Predicate filtering and ranking remain separate |
| AC12 | Governance-refused candidates cannot be selected |
| AC13 | PPRST logical identity remains stable |
| AC14 | Selected Registry-object identity is attributable |
| AC15 | Candidate-set digest is reproducible |
| AC16 | Selection-result digest is reproducible |
| AC17 | Historical replay makes zero Registry discovery calls |
| AC18 | Missing or tampered selection evidence fails closed |
| AC19 | Legacy exact-reference resolution remains compatible |
| AC20 | Targeted regression and XM8 attribution pass |

All twenty gates SHALL be evidenced individually.

## 13. Mandatory Acceptance Fixtures

D3-F01..D3-F24

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F01 | Exact reference, one eligible object | SELECTED |
| F02 | Multiple candidates, valid policy | Deterministic selection |
| F03 | Empty Candidate Set | NO_CANDIDATE |
| F04 | Predicate excludes one candidate | Remaining eligible candidate selected |
| F05 | Predicate excludes all candidates | NO_CANDIDATE |
| F06 | Candidate input order reversed | Same selected identity |
| F07 | Equivalent Registry-object spellings | Canonical identity preserved |
| F08 | Missing policy | POLICY_UNAVAILABLE |
| F09 | Unknown policy version | Explicit failure |
| F10 | Unsupported policy type | POLICY_INVALID |
| F11 | Two equally ranked candidates | AMBIGUOUS |
| F12 | Ambiguous candidates without policy | No implicit first-match |
| F13 | Governance-refused candidate | Excluded |
| F14 | All candidates refused | REFUSED or explicit governed non-success |
| F15 | Multiple outputs from one member | No unintended extra participation |
| F16 | PPRST alias-to-binding resolution | Stable logical member ID |
| F17 | Selected object changes under a new authorised resolution | New event, same logical member |
| F18 | Candidate Set digest | Deterministic |
| F19 | Selection-result digest | Deterministic |
| F20 | Recorded selection replay | Zero rediscovery |
| F21 | Tampered selection evidence | Integrity failure |
| F22 | Missing selection evidence | Explicit failure |
| F23 | Legacy exact-reference uses | Unchanged |
| F24 | End-to-end authored filtered uses with policy | Correct binding and provenance |

Evidence classification

Each fixture SHALL identify whether it exercises:

Authoritative authored Chord execution.
Effective IR integration.
Runtime resolution.
Component-level CSP evaluation.
Recorded replay.
Static contract inspection.

A component-only test SHALL NOT substitute for a mandatory authored end-to-end requirement.

D3-F01..F24 SHALL be individually evidenced.

## 14. Regression Policy

D3 is a normal behavioural milestone.

The Executor SHALL run:

D3 CSP unit tests.
D2-L2 predicate-filtering tests.
Effective IR/PPRST tests.
Registry-consumer compatibility tests.
Governance/refusal tests.
Resolution provenance tests.
Replay integrity tests.
Relevant WS6-C regression.
Relevant WS-3 binding tests.
Targeted XM8 lockdown checks.

Full unit suite

A complete unit-suite run is not required solely because D3 completes.

It remains scheduled for D7 against the final WS6-D behavioural baseline.

If D3 unexpectedly requires grammar or parser regeneration, the existing mandatory parser-regeneration full-suite rule applies.

Existing XM8 discrepancies

The thirteen D2-attributed lockdown subfailures remain recorded failures.

Any new D3 drift SHALL be separately attributed.

No XM8 manifest modification is authorised.

## 15. D3 Milestone Report

At completion, Zed SHALL produce:

WS6D-D3-CANDIDATE-SELECTION-PROCESS-IMPLEMENTATION-REPORT-01.md

The report SHALL contain:

Implementation summary.
Exact changed-surface inventory.
D3-IMP01..IMP16 results.
D3-AC01..AC20 results.
D3-F01..F24 fixture matrix.
Policy identity and version evidence.
Candidate Set and selection digests.
Governance/refusal evidence.
PPRST identity compatibility.
Replay and tamper evidence.
Targeted regression counts.
XM8 interim drift reconciliation.
Remaining concerns and qualifications.
Recommendation for D4a.

Milestone classification

Zed SHALL return:

GREEN
AMBER
RED

Together with:

CONTINUE
HOLD
RETURN
STOP

## 16. Mandatory Stop Conditions

Zed SHALL stop if:

Registry modification becomes necessary.
A policy cannot be resolved under the accepted contract.
Selection requires an unapproved algorithm.
Candidate ranking silently changes eligibility.
Selection depends on unrecorded candidate ordering.
An ambiguous candidate is selected silently.
Governance-refused candidates become eligible.
PPRST logical identity changes unexpectedly.
Replay requires Registry rediscovery.
A second binding resolver becomes necessary.
CCE ranking becomes coupled to CSP without authority.
A frozen public contract requires modification.
An excluded certified surface must change.
Unexplained XM8 drift appears.
Historical evidence would require rewriting.

The Executor SHALL return the smallest corrective Authority request.

## 17. Required Deliverables

WS6D-D3-D01: Opening and Certified-Surface Compliance.

WS6D-D3-D02: Candidate Selection Contract.

WS6D-D3-D03: Policy Resolution and Versioning.

WS6D-D3-D04: Predicate/Ranking Separation.

WS6D-D3-D05: PPRST Selected-Binding Integration.

WS6D-D3-D06: Candidate Set and Selection Evidence.

WS6D-D3-D07: Governance and Refusal Conformance.

WS6D-D3-D08: Replay and Integrity Conformance.

WS6D-D3-D09: D3-AC01..AC20 Acceptance Matrix.

WS6D-D3-D10: D3-F01..F24 Fixture Evidence.

WS6D-D3-D11: Targeted Regression and XM8 Drift.

WS6D-D3-D12: Final Milestone Recommendation.

## 18. Execution and Recording Direction

Zed SHALL:

Record this commission verbatim.
Complete D3-IMP01..IMP16.
Implement the authorised CSP behaviour.
Execute the mandatory fixtures.
Run tight blast-radius regression.
Maintain the XM8 interim ledger.
Produce WS6D-D3-D01..D12.
Append the milestone to the session log.
Update Working State additively.
Preserve D2 closure and its qualifications.
Preserve the Registry and CCE engine.
Preserve all standing pauses outside existing narrow exceptions.
Return the D3 checkpoint package.
STOP before D4a.

No remote push, manifest re-freeze or historical rewriting is authorised.

## 19. Final Authority Determinations

D-1: D3 Candidate Selection Process implementation is COMMISSIONED.

D-2: Consumer-side deterministic selection remains the binding architecture.

D-3: Registry stewardship and CSP execution remain separate.

D-4: Predicate filtering and candidate ranking SHALL remain distinct.

D-5: Referenced, versioned selection policies are mandatory.

D-6: Silent first-match and random selection are prohibited.

D-7: PPRST stable logical identity SHALL be preserved.

D-8: Resolution-event provenance and integrity are mandatory.

D-9: Historical replay SHALL NOT rediscover Registry candidates.

D-10: D3-IMP01..IMP16, D3-AC01..AC20 and D3-F01..F24 are mandatory.

D-11: Tight blast-radius regression applies.

D-12: XM8 re-freeze remains Authority-reserved for D7.

D-13: D4a commencement requires separate Authority approval.

D-14: WS6-D and WS-6 closure remain Authority-reserved.

D-15: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE WS6-D D3 CANDIDATE SELECTION PROCESS IMPLEMENTATION WITH MANDATORY ACCEPTANCE

D3: AUTHORISED
Selection: Consumer-side, deterministic, policy-referenced
Registry: Unchanged
PPRST: Stable identity preserved
Replay: No rediscovery
Regression: Targeted, tight blast radius
XM8: 399 members, locked
D4a: Not authorised
Remote push: Not authorised

End of Authority Commission.

---

## Implementation guidance (Authority commentary, recorded with the commission)

The most important D3 acceptance distinction is selection determinism versus selection-policy existence.

A referenced policy must be valid and applicable, but that alone does not prove deterministic selection. Zed must demonstrate that candidate ordering, eligibility and policy application produce the same selected identity and evidence under equivalent inputs.

I would also require Zed to preserve the existing exact-reference resolution pathway as the compatibility baseline. D3 should extend the accepted resolution architecture, not replace it.

The next Authority checkpoint should examine the candidate-selection evidence and any new frozen-contract implications before allowing D4a weighted agreement and veto implementation.

---

*Executor recording note: recorded verbatim from the Authority transmittal of 2026-12-18, including the implementation-guidance commentary, immediately after the D2-L5 completion commit `53984efd` (zero XM8-manifest delta verified).*

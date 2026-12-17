# AUTHORITY-CHORAIS-MVP-ER-01-WS6C-FINAL-DESIGN-ACCEPTANCE-CANDIDATE-SELECTION-BOUNDARY-AND-IMPLEMENTATION-PROGRESSION-01

Final WS6-C Design Acceptance, Candidate Selection Process Determination, Design Closure and Implementation Progression

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-C, Governed Collective Agreement
Classification: Final architectural design acceptance, boundary adjudication, design closure and implementation progression
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-TWO-PHASE-SCOPE-RATIFICATION-AND-ARBITER-ASSESSMENT-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-SCOPE-ALIGNMENT-ALIAS-BINDING-AND-WS6C-DESIGN-READINESS-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6C-SCOPED-DESIGN-AND-MEMBER-IDENTITY-REGISTRY-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6C-PERSISTENT-PREDICATE-READY-SYMBOL-TABLE-AND-RESOLUTION-DESIGN-ADDENDUM-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6C-REGISTRY-SELECTION-OWNERSHIP-AND-BOUNDARY-CONFIRMATION-ADDENDUM-02
Authoritative evidence
WS6C-SCOPED-DESIGN-EVIDENCE-01.md, WS6C-DES-D01..D25 and DES-C01..C37.
WS6C-SCOPED-DESIGN-EVIDENCE-02.md, Registry boundary verification and REQ-REG-SEL-01 adjudication return.
Preservation baseline

Manifest: tests/fixtures/mvp/lockdown_manifest.json

SHA-256:

7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081

Membership: 399
Status: X.M.8 LOCKED

1. Purpose

The Authority considers the completed WS6-C scoped design and the formal Executor objection to Addendum-02's Registry-selection ownership requirement.

This instrument:

Accepts the consolidated WS6-C design evidence.
Adjudicates REQ-REG-SEL-01.
Supersedes the Registry-owned selection requirement.
Establishes the Candidate Selection Process as the correct architectural abstraction.
Ratifies the WS6-C alias and symbol-table design.
Confirms the stable identity and replay contracts.
Resolves outstanding design-level decisions.
Allocates future predicate and selection extensions to WS6-D.
Closes the WS6-C design phase.
Establishes the conditions for WS6-C behavioural implementation.

Design closure does not constitute WS6-C implementation or phase closure.

2. Final Design Acceptance

The Authority ACCEPTS THE WS6-C SCOPED DESIGN AS PASS WITH RECORDED CONDITIONS.

The accepted evidence populations are:

Population	Disposition
WS6C-DES-D01..D25	25/25 ACCEPTED
DES-C01..C32	32/32 PASS
DES-C33..C37	5/5 ACCEPTED SUBJECT TO §3 RECONCILIATION
REG-C01..C08	VERIFIED
REQ-REG-SEL-01	ADJUDICATED IN §3
XM8	399 MEMBERS, ZERO DRIFT

The Authority accepts the Executor's read-only design process and preservation posture.

WS6-C DESIGN: ACCEPTED.

3. REQ-REG-SEL-01: Formal Authority Adjudication
3.1 Finding

The Authority accepts the Executor's objection to the previous determination:

Singular selection from a resolved candidate set is Registry-owned.

The evidence establishes that:

The existing general Registry interface does not provide multi-candidate resolution.
General persona/cluster selection is performed by consumers.
Effective IR currently applies file-first/Registry-fallback precedence.
The Lattice precursor separates Registry stewardship from consumer-side ranking and selection.
Implementing general Registry-owned selection would require additional Registry capabilities not authorised by the previous addendum.

These findings are recorded in the submitted evidence, including the ADR-0128 and ADR-0126 precursor analysis.

Determination

REQ-REG-SEL-01: EXECUTOR OBJECTION UPHELD.

Addendum-02 D-1: SUPERSEDED.

The previous requirement SHALL remain preserved in the historical record, with this disposition recorded as its authoritative successor.

No historical instrument shall be rewritten.

3.2 Architectural terminology amendment

The Authority adopts the term:

Candidate Selection Process (CSP)

CSP replaces "Registry-owned selection" wherever that phrase denotes the proposed future multi-candidate selection responsibility.

This is a terminology and responsibility-boundary correction.

It does not create a new executable subsystem.

Definition

Candidate Selection Process is the authorised operation that consumes an eligible Candidate Set, applies an explicitly referenced selection policy and produces an attributable selected binding or an explicit non-success result.

CSP SHALL NOT redefine candidate discovery, candidate-set membership or governance admission.

3.3 Responsibility boundary

The Authority establishes:

Registry

Custody of registered objects.
Canonical object identities.
Registry-stewarded selection-policy definitions.
Available resolution metadata.

Candidate discovery

Produces candidate sets through the applicable authorised discovery contract.
Preserves discovery and filtering evidence.

Candidate Selection Process

Consumes the eligible Candidate Set.
Applies an explicitly referenced selection policy.
Produces a selected identity or explicit non-success.
Preserves selection evidence.

Effective IR

Carries authored symbols and resolution contracts.
Consumes the selected identity.
Establishes stable logical member identity.
Preserves resolution evidence.

Runtime

Executes the resolved member.
Enforces governance.
Preserves typed outputs and decision evidence.

EMR

Records accepted identity and output evidence.
Replays historical outcomes without rediscovery.
Ownership rule

CSP SHALL execute at an explicitly authorised consumer or resolution boundary.

The Registry SHALL NOT be assumed to own CSP execution merely because it stewards objects or policy definitions.

No second competing candidate-selection process may be introduced.

3.4 Evidence requirements

When CSP is exercised, its evidence contract SHALL include:

Candidate Set identity.
Candidate membership and ordering.
Candidate-set integrity digest.
Applicable governance/filter evidence.
Referenced selection-policy identity and version.
Selected candidate identity.
Selection-result integrity digest.
Resolution event identity.
Explicit non-success classification where applicable.

No silent first-match or implicit fallback is permitted.

WS6-C limitation

WS6-C uses exact authored-reference resolution.

Its executable member-resolution contract contains one authored candidate.

Consequently:

No general multi-candidate CSP execution is required or authorised for WS6-C.

The reserved selection-policy field remains dormant.

4. Future uses Extension: WS6-D Scope

The Authority confirms that the future extension of the Chord uses construct belongs to WS6-D architectural design.

The intended capabilities include:

Predicate-filtered discovery.
Multi-object candidate sets.
Registry-stewarded selection-policy references.
Request-scoped selection parameters.
Explicit CSP execution.
Repeatable candidate discovery.
Resolution-event provenance.
Governed re-resolution.
Future recovery and rebinding interfaces.
Architectural distinction

The future uses extension SHALL distinguish:

Filter predicates: Determine candidate eligibility or membership.

Selection policy: Determines which eligible candidate is selected.

Governance: Determines whether discovery, selection and execution are authorised.

These are distinct operations.

Prohibited shortcut

No inline ad-hoc ranking strategy, silent random selection or implicit first-match behaviour is authorised.

The exact future language syntax remains subject to WS6-D design.

5. Effective IR Symbol-Table Ratification

The Authority ACCEPTS THE PERSISTENT, PREDICATE-READY RESOLUTION SYMBOL TABLE DESIGN.

The accepted design consists of:

Immutable per-stage Effective IR resolution contracts.
Authored symbol identity.
Resolver identity and version.
Canonical exact-reference query.
Reserved predicate specification.
Candidate cardinality.
Reserved selection-policy reference.
Stable logical member identity.
Selected Registry-object identity.
Separately attributable execution binding.
Append-only resolution evidence.
Future recovery fields.
Current implementation boundary

WS6-C SHALL implement only the approved exact-reference subset.

The following remain dormant:

Multi-candidate discovery.
Predicate evaluation.
Dynamic selection-policy execution.
Rediscovery.
Physical execution rebinding.
Mesh recovery.

Unsupported non-empty predicates SHALL fail explicitly.

6. Stable Member Identity

The Authority RATIFIES STRATEGY A.

The logical member ID SHALL be derived deterministically from:

programme_scope
stage_identity
authored_symbol


The derivation SHALL use the approved canonical serialisation and digest convention.

Stability

The logical member identity SHALL remain independent of:

Member ordering.
Selected Registry object.
Persona version.
Provider identity.
Physical executor.
Network location.

An authored alias rename, stage rename or programme-scope change establishes a new logical member identity.

Historical replay SHALL use recorded identities.

No random or positional-only persistent identity is authorised for aliased members.

7. Authored Alias and Binding Contract

The Authority accepts:

Stage-scoped member aliases.
Case-sensitive alias identity.
Duplicate-alias rejection.
Alias/canonical-name collision rejection.
Multiple instances of the same canonical persona under distinct aliases.
Existing unaliased compatibility.
No silent canonical-name fallback.
Authoritative reference
${stages.Deliberate.members.Rev.outputs.0.statement}

Indexed addressing
Zero-based.
Deterministically ordered.
Typed.
Fail-closed on invalid index or missing output.
Resolved through the existing WS-3 binding resolver.
Compatibility determination

The additive alias-keyed output view is accepted.

Existing unaliased member result shapes SHALL remain unchanged.

Aliased member outputs SHALL expose an ordered document sequence.

The two shapes SHALL be explicitly distinguished in tests and contract documentation.

8. R-28 Multiple-Output Materialisation

The Authority ACCEPTS OPTION R AS THE IMPLEMENTATION DESIGN.

The implementation contract SHALL provide:

Authored output cardinality enforcement.
Multiple materialised output documents.
Per-document strict parsing.
Per-document CIET validation.
Typed value preservation.
Stable output ordering.
Alias/member-ID attribution.
Indexed downstream binding.
Explicit invalid-output failure.
Existing single-output compatibility.
Output identity
(member_id, output_index)


No additional output-schema identity dimension is required beyond the existing schema identity.

R-28 remains OPEN until implementation acceptance.

9. EMR Identity and Replay

The Authority ACCEPTS THE PROPOSED EMR IDENTITY EXTENSION IN PRINCIPLE.

Identity dimensions

Add:

member_id
output_index

Preserve canonical persona identity.

Record authored alias and resolution-event references as provenance rather than unnecessarily expanding identity keys.

Integrity requirements

Preserve:

Canonical-JSON SHA-256 integrity.
Idempotent same-identity/same-digest writes.
Explicit conflict on same-identity/different-digest.
Deep-copy isolation.
Execution-scope isolation.
Governance revalidation before reuse.
Historical compatibility

Legacy records SHALL retain their accepted interpretation.

No silent reinterpretation or migration is permitted.

Replay boundary

Historical replay SHALL NOT:

Rediscover Registry objects.
Reevaluate predicates.
Select a replacement candidate.
Reinvoke providers.

Durable restart after process termination is not established by the existing in-memory journal and is not claimed by this acceptance.

10. Non-Privileged Agreement

The Authority confirms the WS6-C procedure scope:

first_non_empty
unanimous_agreement
majority_agreement

Agreement SHALL operate over an explicitly authored typed decision field.

The contract SHALL preserve:

Deterministic eligible-member identification.
Structural typed equality.
Explicit abstention.
Genuine dissent attribution.
Majority threshold strictly greater than one-half.
Unanimity across eligible non-abstaining participants.
Explicit non-success on insufficient agreement.
No silent fallback to first_non_empty.
Governance boundary

No Chairman, privileged Arbiter, institutional veto or consensus-engine wiring is authorised.

O-R10 activation authority remains reserved for the implementation commission.

11. Final Design Decision Register
Decision	Final design determination
N-A1	Member-alias grammar extension APPROVED AS DESIGN; implementation separately authorised
N-A2	Breaking key-space re-keying NOT REQUIRED; additive alias-keyed view accepted
N-A3	Stage-member multi-instance policy ACCEPTED; chorus assembly restriction preserved
N-A4	Duplicate alias and alias/canonical collision FAIL CLOSED
N-A5	EMR identity extension APPROVED IN PRINCIPLE
N-A6	Registry-owned selection SUPERSEDED BY CSP; future execution allocated to WS6-D design
D2	O-R10 activation authority RESERVED
D4	Certified-surface permissions RESERVED
D5	Narrow pause #1 exception RESERVED

The design commission's original conditions are discharged at the architectural level, except for the permissions explicitly reserved above.

12. Design Closure

The Authority determines:

The WS6-C scoped design, including the PPRST extension and the Candidate Selection Process boundary, is accepted as architecturally sufficient to proceed towards implementation.

The Executor's REQ-REG-SEL-01 objection is upheld and the conflicting Registry-owned selection requirement is superseded.

The WS6-C design phase is hereby FORMALLY CLOSED WITH RECORDED CONDITIONS.

Closure does not authorise
Behavioural implementation.
Grammar/parser modification.
Registry modification.
EMR modification.
Consensus-engine wiring.
XM8 manifest modification.
WS6-D activation.
Remote push.
13. WS6-C Implementation Progression

The next Authority commission SHALL address:

O-R10-compliant activation authority.
Narrow pause #1 exception.
Pause #2 continuing-use clarification.
Certified-surface permissions.
Grammar/parser extension authority.
EMR identity-contract modification authority.
R-28 materialisation implementation.
Alias-keyed binding implementation.
Collective provenance and replay.
Deterministic and live acceptance gates.
XM8 interim drift and eventual re-freeze.
Full-unit regression policy.
Implementation sequencing

The accepted design recommends:

Alias grammar, AST and IR.
Alias validation.
Effective IR symbol table.
Runtime alias-keyed results and indexed binding.
R-28 multiple-output materialisation.
EMR identity and replay.
Non-privileged agreement procedures.
Live conformance.
Regression and preservation.

No implementation step may begin until separately authorised.

14. Recording Direction

Zed SHALL:

Record this instrument verbatim.
Record REQ-REG-SEL-01 as upheld.
Record Addendum-02 D-1 as superseded.
Record CSP as the authoritative terminology.
Preserve both original evidence records.
Record the accepted N-A1..N-A6 determinations.
Mark WS6-C scoped design formally CLOSED.
Preserve WS6-C implementation as NOT STARTED.
Preserve WS6-D as committed but unopened.
Append the design-closure milestone to the session log.
Update Working State additively.
Preserve the accepted XM8 baseline.
Make no remote push.
Await the WS6-C implementation commission.

No historical record may be retrospectively rewritten.

15. Final Authority Determination

D-1: WS6C-DES-D01..D25 ACCEPTED.

D-2: DES-C01..D37 ACCEPTED WITH RECONCILIATION.

D-3: REQ-REG-SEL-01 UPHELD.

D-4: Addendum-02 Registry-owned selection requirement SUPERSEDED.

D-5: Candidate Selection Process RATIFIED AS THE CORRECT ARCHITECTURAL ABSTRACTION.

D-6: Effective IR PPRST design ACCEPTED.

D-7: Stable member-ID Strategy A ACCEPTED.

D-8: Alias-indexed WS-3 binding ACCEPTED.

D-9: R-28 Option R ACCEPTED AS DESIGN.

D-10: EMR identity extension APPROVED IN PRINCIPLE.

D-11: WS6-C non-privileged agreement scope CONFIRMED.

D-12: Future predicate-filtered uses and CSP execution ALLOCATED TO WS6-D DESIGN.

D-13: WS6-C scoped design FORMALLY CLOSED.

D-14: WS6-C behavioural implementation NOT YET AUTHORISED.

D-15: WS6-D remains COMMITTED BUT UNOPENED.

D-16: O-R10 and all thirteen standing pauses remain BINDING.

D-17: XM8 remains LOCKED AT 399 MEMBERS.

D-18: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT AND CLOSE WS6-C SCOPED DESIGN; RATIFY CANDIDATE SELECTION PROCESS BOUNDARY; AUTHORISE PROGRESSION TO IMPLEMENTATION COMMISSION

WS6-C design: CLOSED
WS6-C implementation: AWAITING SEPARATE AUTHORITY
Registry: Custodian and policy steward
Candidate Selection Process: Future authorised consumer-side operation
PPRST: ACCEPTED
R-28: Option R accepted as design
EMR: Identity extension approved in principle
WS6-D: Committed successor, not opened
XM8: 399 members, locked
Remote push: Not authorised

End of Authority Disposition.

AUTHORITY-CHORAIS-MVP-ER-01-WS6C-FINAL-DESIGN-ACCEPTANCE-CANDIDATE-SELECTION-BOUNDARY-AND-IMPLEMENTATION-PROGRESSION-01

---

Filing note: recorded verbatim by the Executor (Zed) per §14 within a recording-only additive cycle, 2026-12-17. Repository HEAD at recording: 6217047b1753cb224bf1e887cace9e41903f4dbe (unchanged, no commits). XM8 manifest independently recomputed at recording: 7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081, membership 399, locked, X.M.8 — exact match. Recording is additive; no historical record rewritten; Addendum-02 D-1 preserved in its original record with this instrument recorded as its authoritative successor; no remote push.

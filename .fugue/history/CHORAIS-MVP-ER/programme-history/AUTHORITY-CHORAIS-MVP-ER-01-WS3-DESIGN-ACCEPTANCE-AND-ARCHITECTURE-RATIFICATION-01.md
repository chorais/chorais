# AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01

Recorded verbatim from the Authority instrument of 14 December 2026. Append-only programme-history record; no alteration to prior accepted evidence.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01
Authority Disposition: WS-3 Design Acceptance, Unified Binding Architecture and Implementation Commissioning Direction

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-3, Data Flow, Interpolation and Memory
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
Classification: Design acceptance and architectural ratification
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: NONE

1. Purpose

The Authority considers the completed WS-3 design package:

WS3-DESIGN-PACKAGE-CONSOLIDATED-DIGEST-01.md

Including:

D1: Binding and Data-Flow Architecture Audit.
D2: User-Facing Value and Scope Model.
D3: Binding Design Options and Decision Matrix.
D4: C-8a Reference Resolution Contract.
D5: C-8b Participant and Join-Result Contract.
D6: Interpolator Consumption Design.
D7: Memory and Persistence Integration Design.
D8: System Probe Sufficiency Assessment.
D9: User-Facing Chord Examples.
D10: End-to-End Acceptance Specification.
D11: Risk, Dependency and Authority Register.
D12: Interim XM8 Preservation Ledger.
D13: Implementation Sequence.
D14: Executive Architecture Recommendation.

The Authority determines:

Design acceptance.
The canonical binding architecture.
User-facing value and scope semantics.
Reference resolution and failure behaviour.
Join-result accessibility.
Interpolator consumption.
Memory and persistence boundaries.
System Probe extension requirements.
Implementation sequencing.
Preservation and governance obligations.

This disposition does not authorise implementation.

2. Design Acceptance

The Authority ACCEPTS D1–D14 WITH CONDITIONS.

The accepted design finding is:

Chorais already contains substantial binding, result-handling and memory-consumption machinery, but the Chord execution pathway does not consistently produce the binding information required to consume those capabilities.

The Authority therefore determines that WS-3 SHALL prioritise connecting existing consumers through a canonical binding contract, rather than creating competing data-flow mechanisms.

The accepted architectural approach is:

OPTION C: HYBRID, PHASED REALISATION.

Its implementation sequence SHALL be:

Qualified reference resolution.
Join and participant-result binding.
Interpolator consumption.
Memory and persistence integration.

Declared-binding ergonomics remain a separate future phase.

3. AD-1: Canonical Binding Vocabulary

The Authority RATIFIES the five qualified author-facing roots:

Root	Responsibility
inputs.	Authored and authorised composition inputs
stages.	Outputs of completed stages
joins.	Eligible results and evidence from completed joins
memory.	Values returned by governed memory operations
error.	Applicable attributable error information

These roots constitute the WS-3 binding namespace, not a new registry, memory namespace or execution identity system.

3.1 Binding rules

The following are binding:

R1: One canonical resolution contract.

R2: Qualified references only. No implicit unqualified lookup.

R3: Internal runtime key formats SHALL be mapped to author-facing identities.

R4: Stage-local scratch values SHALL NOT automatically become author-facing bindings.

R5: Binding origin SHALL remain attributable.

R6: Unavailable references SHALL fail explicitly by default.

R7: Accepted types SHALL survive the relevant binding and invocation boundaries.

R8: Governance and provenance SHALL accompany values across execution boundaries.

The Authority prohibits introducing a second resolution mechanism.

4. AD-2: Reference Resolution and EBC-1A Re-disposition

The Authority RATIFIES the C-8a reference-resolution contract.

4.1 Reference semantics

A string containing an authored interpolation marker SHALL be treated as containing a reference requiring resolution.

The existing supported marker forms SHALL be consumed through one canonical binding model.

A reference SHALL NOT silently become a literal argument because its target is unavailable.

4.2 Loud failure

The following conditions require explicit diagnostics:

Unknown binding root.
Unknown reference path.
Unavailable value.
Prohibited value access.
Invalid type conversion.
Failed interpolation.

Failures SHALL occur before the dependent tool or memory operation executes.

4.3 Existing serialisation behaviour

The Authority determines that the previous WS-1 accepted behaviour permitting unresolved references to serialise as literal ${...} text is superseded for WS-3 invocation-binding consumption.

This is a narrowly scoped evolution of EBC-1A.

It does not retrospectively invalidate WS-1 acceptance.

Both identified silent-serialisation surfaces SHALL be treated consistently:

chorais/scena/ast.py
chorais/runtime/hydration.py

No alternative silent fallback is permitted.

4.4 Literal-marker limitation

The Authority recognises that the current language does not provide an accepted escape mechanism for intentionally literal interpolation markers.

AD-3 DETERMINATION: DEFER NEW ESCAPE SYNTAX.

Until separately authorised, unsupported literal-marker intent SHALL receive an explicit diagnostic rather than silently changing reference semantics.

4.5 Optional absence

AD-4 DETERMINATION: DEFER OPTIONAL-ABSENCE SYNTAX.

Missing references remain loud by default.

No implicit null, empty string or fallback value may be introduced.

5. AD-5: Participant Identity and Join-Result Carriage

The Authority RATIFIES the C-8b participant and join-result contract.

5.1 Author-facing identities

Participant results SHALL be addressable through stable, qualified identities.

The binding contract SHALL conceal internal storage-key dialects.

Examples of the intended model include:

joins.<join_id>.winner
joins.<join_id>.selected
joins.<join_id>.participants.<participant_id>


These are accepted design references. Their operational validity must be established by subsequent implementation tests.

5.2 Eligibility

The joins. root SHALL expose only results eligible under the completed join decision.

The following SHALL remain attributable but unavailable as successful result values:

Failed participants.
Refused participants.
Abandoned participants.
Late participants.
Participants excluded by the join decision.

The Executor SHALL derive eligibility from the authoritative join evidence.

It SHALL NOT infer eligibility merely by scanning accumulated runtime outputs.

5.3 Key preservation

Internal stage and tool identities SHALL remain preserved in provenance and diagnostic evidence.

Author-facing references SHALL use the ratified qualified identity model.

No silent identity aliasing is permitted.

6. AD-6: Aggregate-to-Tool Execution Boundary

The Authority RATIFIES ALTERNATIVE 2.

The canonical data-flow pattern SHALL be:

Parallel participants → Join/Aggregate → Result binding → Subsequent tool stage

The aggregate stage SHALL remain responsible for coordination.

The subsequent tool stage SHALL consume the resulting values through the canonical binding contract.

The Authority does not authorise a special aggregate-body invocation mechanism.

This preserves consistent behaviour between Level-I and Level-S coordination.

7. AD-7 and AD-8: Interpolator Consumption

The Authority RATIFIES runtime evaluation of interpolator chains at the point of reference resolution.

7.1 Evaluation order

The accepted order is:

Resolve the qualified reference.
Validate value availability and access.
Apply declared filters from left to right.
Preserve the resulting type according to the accepted contract.
Pass the result to the consuming invocation.
Record binding and transformation provenance.

A failed reference SHALL NOT fall through to a literal-value filter.

7.2 Existing assembly behaviour

Existing accepted assembly-scoped compile-time interpolation behaviour SHALL remain unchanged unless separately authorised.

The Executor SHALL distinguish compile-time and runtime consumption surfaces.

7.3 Filter vocabulary

AD-8 DETERMINATION: NO NEW FILTERS OR FILTER-CHAIN SYNTAX.

WS-3 SHALL consume existing accepted interpolator semantics.

Any new filter requires separate Authority approval.

8. AD-9: Memory and Persistence Architecture

The Authority RATIFIES the binding-form memory-operation approach.

8.1 Execution memory

Execution memory SHALL preserve the existing governed scope model.

The Authority confirms:

Execution memory contains scopes, not namespaces.

No new execution-memory namespace hierarchy is authorised.

8.2 Memory operations

WS-3 SHALL consume existing governed memory mechanisms for:

Read.
Search.
Write.
Delete.

These operations SHALL be exposed through the canonical binding contract.

8.3 Invocation-form memory

The existing : memory invocation form SHALL remain explicitly refused where no accepted operational contract exists.

No synthetic implementation or silent success is permitted.

8.4 Durable memory

The existing MemoryBoundary remains the authoritative execution-to-durable-memory boundary.

Durable writes SHALL pass through applicable admission and governance.

No direct execution-to-store bypass is authorised.

8.5 Memory journal

memory_deltas remains an internal evidence surface.

No author-facing journal binding is authorised.

8.6 Existing memory carriage

The Authority accepts the audit correction that memory {} block carriage has already been realised within the current baseline.

WS-3 SHALL not duplicate that work.

9. AD-10 and AD-11: System Probe Extensions

The Authority accepts D8's finding that the four existing System Probe operations are sufficient for the principal WS-3 data-flow and join-result scenarios.

No general System Probe redesign is authorised.

9.1 AD-10: SP-X2 Value Inspector

Determination: APPROVE FOR SEPARATE BOUNDED COMMISSIONING.

The Authority accepts SP-X2 as a suitable additional conformance instrument for typed-value carriage.

Its purpose SHALL be to report what the independent subprocess actually receives.

It SHALL NOT claim to establish Python-object identity across a serialised process boundary.

Implementation requires a separately scoped amendment or commission defining:

Inputs and outputs.
Type representation.
Validation.
Governance.
Provenance.
Negative-path tests.
Versioning implications.

9.2 AD-11: SP-X3 Writer/Reader

Determination: DEFER FROM MANDATORY WS-3 ACCEPTANCE.

SP-X3 may be separately commissioned to demonstrate cross-execution persistence.

Until then:

MEM-03 SHALL REMAIN CONDITIONAL.

The Executor SHALL not use execution-local memory evidence to claim durable cross-execution persistence.

SP-X1 remains deferred.

SP-X4 remains unapproved.

10. AD-12: Binding-Level Governance

The Authority determines that binding resolution SHALL preserve existing governance boundaries.

10.1 Binding eligibility

A value SHALL be made available to a consuming operation only where:

Its source is valid.
Its scope permits access.
The applicable governance contract permits consumption.
The value is eligible under the relevant execution or join decision.

10.2 No competing governance

WS-3 SHALL reuse existing context-carried policy, admission, refusal and provenance mechanisms.

It SHALL NOT introduce an independent binding-governance authority.

10.3 Required implementation gate

Before WS3-A implementation, Zed SHALL identify the exact existing governance enforcement point through which binding eligibility will be checked.

If no suitable existing enforcement point can satisfy the accepted contract, implementation SHALL stop for a narrow Authority decision.

GOV-1 remains an explicit implementation gate, not a permission to bypass governance.

11. AD-13 Through AD-17: Additional Determinations

Decision	Authority determination
AD-13: args_schema	Retain existing carriage; defer additional consumption pending a separate contract decision
AD-14: Predicate carriage	Defer to a separate language/runtime commission; no WS-3 grammar expansion
AD-15: with semantics	Confirm no repurposing; preserve existing persona-scoping intent
AD-16: Hosted inputs	Authorise the existing hosted-input channel as the source for inputs. bindings, subject to explicit source and scope validation
AD-17: Declared bindings	Reserve for a separate Phase-2 language commission

11.1 Reserved-key integrity

The Authority additionally determines that B-G-1 reserved-key leakage SHALL be corrected before the stages. root becomes operational.

Internal keys such as _policy_state and __last_error__ SHALL NOT become accessible through general author-facing stage bindings.

The correction must preserve internal runtime and governance functionality.

12. Accepted Implementation Sequence

The Authority adopts D13's four-stage sequence.

Stage 1: WS3-A, Reference Resolution

Scope:

Binding producers.
Qualified roots.
Invocation argument resolution.
Loud failure.
Hosted-input carriage.
Binding provenance.
Reserved-key protection.

Acceptance: C8A-01..10 and SP-A1..A4.

Stage 2: WS3-B, Join-Result Binding

Scope:

Join-selected result eligibility.
Participant identity carriage.
Result binding.
Downstream tool-stage consumption.
Failed and late-result exclusion.

Acceptance: C8B-01..12 and SP-B1..B5.

Stage 3: WS3-C, Interpolator Consumption

Scope:

Runtime filter evaluation.
Deterministic chain order.
Type preservation.
Explicit conversion failures.
Provenance.

Acceptance: INT-01..08.

Stage 4: WS3-D, Memory Integration

Scope:

Governed memory bindings.
Existing memory operations.
Memory-result consumption.
Persistence boundary verification.
Memory provenance.

Acceptance: MEM-01..08, with MEM-03 conditional on separate SP-X3 authority.

Each stage SHALL be separately commissioned or explicitly authorised through a bounded implementation instrument.

No stage may silently assume authority from this design ratification.

13. Acceptance and Conformance Requirements

The Authority adopts D10 as the binding acceptance baseline for future WS-3 implementation commissions.

The acceptance populations SHALL be:

Population	Required tests
C8A reference resolution	10
C8B participant and join results	12
INT interpolators	8
MEM memory	8, with MEM-03 conditional
SP-A System Probe	4
SP-B System Probe	5

The previously recorded C8A-01..06 and C8B-01..10 requirements are incorporated and extended, not superseded or weakened.

13.1 Evidence standard

Every claimed runtime-realised capability SHALL be demonstrated through:

Chord source → Parser → AST → IR → EffectiveIR → Materialisation → Runtime consumption → Observable result

Component-only tests are insufficient for R4 or R5 claims.

13.2 Fixture requirements

Every new supported language behaviour SHALL have representative .chord fixtures under the appropriate existing fixture directory.

The Executor SHALL run:

chord-sanity-all


The accepted baseline of 106 fixtures SHALL be verified against the current repository before implementation.

13.3 Regression

Each stage SHALL preserve:

WS-1 System Probe conformance.
WS-4 parallelism and coordination.
Aggregate-strategy conformance.
Existing memory governance.
Parser and lowering tests.
Full unit regression.

No existing acceptance test may be weakened merely to accommodate new implementation.

14. XM8 Preservation

The Authority RATIFIES THE INTERIM XM8 PRESERVATION POSTURE established by the WS-3 transition disposition.

The current authoritative ledger identifies nine authorised drift entries, each separately attributed.

The manifest remains unchanged pending post-WS-3 consolidation.

14.1 Binding rules

The Executor SHALL:

Record original and resulting digests for each authorised pinned modification.
Preserve existing attribution chains.
Recompute digests at every stage gate.
Run XM8 lockdown.
Reconcile every mismatch by exact path and digest.
Treat unexplained drift as a stop condition.
Preserve the existing manifest unchanged.

A known mismatch is not a waiver.

14.2 Final preservation

Following WS3-D, the Executor SHALL prepare a consolidated re-freeze request covering:

Existing authorised drift.
WS-3 implementation changes.
Applicable fixture and fingerprint corrections.
Any separately authorised modifications.

The actual re-freeze requires a separate Authority act.

15. Future Concerns and Ownership

The Authority confirms:

C-8a remains owned by WS3-A until accepted.
C-8b remains owned by WS3-B until accepted.
GOV-1 remains a mandatory binding-governance decision gate.
B-G-1 is a precondition for stages. activation.
Predicate carriage remains separately deferred.
Declared bindings remain a Phase-2 concern.
with remains reserved for its existing persona-scoping purpose.
Memory namespace evolution is not authorised.
Lattice integration remains desirable and outside mandatory WS-3 acceptance.
WS-5 remains the subsequent workstream.

No Future Concern is closed by this disposition.

Existing Fugue routing and ownership SHALL remain authoritative.

16. Implementation Preconditions

The Authority determines that WS3-A implementation may be commissioned only when:

AD-1 and AD-2 are recorded as ratified.
The five-root contract is adopted.
Both silent-serialisation surfaces are included in the implementation scope.
The B-G-1 reserved-key correction is explicitly scoped.
The GOV-1 enforcement point is identified.
The hosted-input source is identified and validated.
The interim XM8 ledger is current.
The permitted implementation surfaces are enumerated.
The applicable standing pauses are reviewed.
The acceptance population is incorporated without weakening.

Failure to satisfy a precondition requires return to the Authority.

17. Explicit Non-Authorisations

This disposition does not authorise:

Production implementation.
Grammar or parser changes.
AST or EffectiveIR schema changes.
New runtime binding engines.
New memory backends.
New memory namespaces.
New predicate semantics.
Repurposing with.
New interpolation syntax.
New System Probe operations.
XM8 manifest modification.
Opening WS-5.
Remote Git push.
Closure of C-8a or C-8b.

18. Required Recording

Zed SHALL:

Record this ratification in programme history.
Preserve D1–D14 unchanged.
Update the WS-3 design state.
Record AD-1..AD-17 dispositions.
Preserve the C-8a/C-8b acceptance requirements.
Record GOV-1 and B-G-1 implementation gates.
Preserve the interim XM8 ledger.
Prepare the WS3-A implementation commission.
Leave WS-5 unopened.

No historical evidence shall be retrospectively rewritten.

19. Final Authority Determination

The Authority determines:

WS-3 DESIGN PACKAGE: ACCEPTED WITH CONDITIONS.

ARCHITECTURE: OPTION C, PHASED HYBRID, RATIFIED.

CANONICAL BINDING MODEL: FIVE QUALIFIED ROOTS.

REFERENCE RESOLUTION: LOUD BY DEFAULT.

C-8a/C-8b CONTRACTS: RATIFIED.

JOIN-RESULT ELIGIBILITY: EVIDENCE-DERIVED.

AGGREGATE EXECUTION: DOWNSTREAM TOOL-STAGE MODEL.

INTERPOLATORS: RUNTIME RESOLUTION, EXISTING FILTER VOCABULARY.

MEMORY: EXISTING GOVERNED BOUNDARIES PRESERVED.

SP-X2: SEPARATE BOUNDED COMMISSIONING APPROVED.

SP-X3: DEFERRED, MEM-03 CONDITIONAL.

XM8 RE-FREEZE: DEFERRED UNTIL WS-3 COMPLETION.

WS3-A: READY FOR SEPARATE IMPLEMENTATION COMMISSION, SUBJECT TO §16.

WS-5: NOT OPENED.

NO IMPLEMENTATION AUTHORITY GRANTED.

Sign-off

Authority: figurativelycthulhu
Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01
Disposition: ACCEPT WITH CONDITIONS
Implementation: SEPARATE COMMISSIONS REQUIRED
Next action: WS3-A REFERENCE RESOLUTION IMPLEMENTATION COMMISSION

End of Authority Disposition.

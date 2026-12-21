# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ACCEPTANCE-MILESTONE-RATIFICATION-AND-WITH-REALISATION-DETERMINATION-01

LE-M0 Acceptance, Revised Language-Evolution Schedule and Unified Iteration/Fan-Out Implementation Direction

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Classification: Authority assessment acceptance and prospective milestone-scope determination
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure and Successor Handover.
WS-LE Workstream Opening and LE-M0 Release.
WS-7 → WS-LE Dependency and Acceptance Gate Map.
LE-M0 Entry, Scope and Iteration-Contract Assessment Commission.
LE-M0 Error-Handling Assessment Addendum.
WS-LE Milestone and Acceptance Checklist.
Applicable FM-M7, FM-M9, XM8, M7, FCQR and standing-pause instruments.

Accepted evidence

WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-REPORT-01.md

The report establishes that with is currently a compile-time persona-scoped invocation construct that fails loudly at materialisation, while for each has no implemented iteration semantics.

## 1. LE-M0 Authority Acceptance

The Authority accepts the completed LE-M0 evidence-only assessment.

| Population | Accepted result |
|---|---|
| LE-M0 entry | 12/12 PASS |
| Parent fixtures F01..F20 | 20/20 evidenced |
| Error-handling fixtures EH-F01..F20 | 20/20 evidenced |
| Parent acceptance AC01..AC24 | 24/24 PASS |
| Error-handling acceptance EH-AC01..AC16 | 16/16 PASS |
| Required deliverables | D01..D16 + EH-D01..D13 |
| Product-source changes | Zero |
| Unexplained XM8 drift | Zero |

Determination: LE-M0 ACCEPTED GREEN.

The Authority acknowledges that assessment PASS means the relevant question has been resolved, not that the assessed feature has been implemented.

## 2. Ratified WS-LE Milestone Allocation

The Authority ratifies the following sequence.

| Milestone | Scope | Authority disposition |
|---|---|---|
| LE-M1 | Computed indexing | FIRST IMPLEMENTATION CANDIDATE |
| LE-M2 | Immutable define publication | SECOND |
| LE-M3 | Bounded for each and persona-scoped with realisation | THIRD, AMENDED |
| LE-M4 | Authored on error using Model A′ | FOURTH |
| LE-M5 | Final language integration, regression and production conformance | FIFTH |

Important distinction

This determination allocates with realisation to LE-M3.

It does not grant immediate implementation authority.

LE-M3 remains subject to its own certified-surface, fixture, regression and acceptance commission.

## 3. with and for each: Binding Architectural Determination

### 3.1 Existing evidence

LE-M0 establishes that:

- with parses.
- with lowers into AST and IR.
- with survives textual round-tripping.
- with currently fails at Scena materialisation.
- The failure is intentional and recorded as REJECTED-LOUD.
- with has no runtime execution machinery.
- with has no current-item binding.
- with has no collection operand.
- with is not an alias for for each.
- The existing > parallel qualifier is the actual parallel-execution mechanism.

These findings remain accepted.

### 3.2 Revised determination

with SHALL be realised alongside for each in LE-M3, but the constructs SHALL retain distinct authored semantics.

The Authority establishes:

| Construct | Intended semantics |
|---|---|
| 'for each' | Bounded iteration over a finite collection of values |
| 'with' | Persona-scoped invocation fan-out over an explicitly identified persona target or authorised set |

Both SHALL reuse:

- Existing governed stage-invocation execution.
- Existing lexical binding infrastructure.
- Existing expression evaluation.
- Existing reference resolution.
- Existing scheduler.
- Existing governance admission.
- Existing error taxonomy.
- Existing journal and replay architecture.

One execution/evidence architecture, two distinct language constructs.

## 4. for each Contract

The accepted LE-M0 iteration design remains binding.

Mandatory properties

- Finite input collection.
- Deterministic source-order execution.
- Explicit iterator variable.
- Immutable current-item binding.
- Optional ordinal/index binding.
- Per-iteration child lexical scope.
- Per-iteration governance admission.
- Per-iteration error attribution.
- Per-iteration journal evidence.
- Replay without reinvocation.
- Explicit empty-collection behaviour.
- Explicit iteration ceiling.
- No implicit retry.
- No implicit parallelism.
- No mutable loop-carried state.

Current-item reference

The intended contract SHALL reuse lexical-first resolution.

Conceptually:

    for each item in ${stages.Search.results} {
        let title = ${item.title}
    }

This remains illustrative until the LE-M3 grammar and binding contract are separately commissioned.

## 5. with Realisation Contract

### 5.1 Existing authored structure

The existing with construct is persona-scoped.

Its grammar supports a target and an invocation-only body.

LE-M3 SHALL preserve that authored intent.

Target forms

The implementation assessment SHALL cover:

- Explicit persona target.
- Existing all/_all normalisation.
- Missing persona.
- Unknown persona.
- Empty authorised persona set.
- Multiple authorised personas.

The target SHALL be validated against the applicable accepted persona context.

An unrecognised persona target SHALL fail explicitly.

### 5.2 Execution semantics

The preferred implementation contract is:

- Resolve the authorised persona target set.
- Establish deterministic target ordering.
- Execute the authored invocation body for each applicable target.
- Preserve the target persona identity.
- Preserve authored invocation ordering.
- Apply governance admission to each invocation.
- Record per-target execution evidence.
- Attribute errors to the originating target and invocation.
- Preserve replay determinism.
- Materialise accepted outputs through existing result contracts.

Default execution mode

Sequential and deterministic.

No implicit parallel fan-out is authorised.

Parallel execution remains subject to the existing explicit > parallel pathway and any applicable separate authority.

## 6. Shared Execution and Evidence Architecture

LE-M3 SHALL assess and implement the minimum common execution contract necessary for both constructs.

Shared requirements

| Dimension | for each | with |
|---|---|---|
| Bounded execution | Collection length and ceiling | Authorised target count and ceiling |
| Execution identity | Iteration ordinal | Persona target and ordinal |
| Binding | Immutable current item | Explicit persona context |
| Ordering | Collection order | Deterministic persona order |
| Governance | Per invocation | Per invocation |
| Error attribution | Item and iteration | Persona and invocation |
| Evidence | Per-iteration records | Per-target records |
| Replay | Recorded semantics | Recorded semantics |

Important limitation

Shared machinery SHALL NOT require identical lexical binding namespaces.

for each binds data values.

with binds an execution target.

The implementation must preserve that distinction.

## 7. with Materialisation and Conformance Graduation

LE-M0 identified the current rejection boundary:

scena.materialisation.unsupported_with_blocks

LE-M3 SHALL be authorised, under its future commission, to replace this rejection only when a complete executable with contract is available.

Required transition

Before implementation

- Existing with fixtures demonstrate parsing/lowering.
- Runtime materialisation rejects with loudly.
- No invocation is silently dropped.

During implementation

- Establish target validation.
- Establish execution ordering.
- Establish governance admission.
- Establish evidence carriage.
- Establish replay behaviour.

After implementation

- Existing rejection fixtures are reconciled.
- Positive production-conformance fixtures are introduced.
- Invalid with forms retain typed negative-path tests.
- Documentation is updated.
- No permanent expected-failure marker remains for supported with syntax.

Preservation rule

The REJECTED-LOUD gate SHALL NOT be removed before the corresponding execution and evidence contracts are implemented and verified.

## 8. Certified-Surface and Preservation Requirements

The LE-M3 implementation commission SHALL identify exact certified surfaces before editing.

Expected candidate surfaces include:

- chorais/scena/ast.py
- Existing Chord IR and EffectiveIR carriage.
- Canonical Scena materialisation.
- Stage-invocation execution.
- Lexical binding infrastructure.
- Accepted-output journalling.
- Replay contracts.
- Relevant conformance fixtures.

These are candidate surfaces, not immediate modification grants.

Mandatory controls

- Verify exact SHA-256 values.
- Verify XM8 membership.
- Verify M7 pin status.
- Preserve existing frozen contracts.
- Identify minimum required changes.
- Attribute every new protected-surface discrepancy.
- Preserve all thirteen standing pauses.
- Avoid XM8 re-freeze.
- Avoid M7 re-pin.
- Avoid FCQR mutation.

The existing with grammar should be reused where possible.

No parser regeneration is required solely because with becomes executable, provided its grammar remains unchanged.

However, for each grammar introduction will require the applicable parser-regeneration and full-regression cycle.

## 9. LE-M3 Acceptance Checklist Amendment

The provisional milestone checklist is amended as follows.

LE-M3-AC01..AC24

| Gate | Required result |
|---|---|
| AC01 | Existing with authored semantics preserved |
| AC02 | for each collection contract implemented |
| AC03 | Finite iteration bounds enforced |
| AC04 | Immutable current-item binding implemented |
| AC05 | Current-item field references resolve correctly |
| AC06 | Optional ordinal binding correctly scoped |
| AC07 | Empty collection behaviour deterministic |
| AC08 | Nested iteration scope isolated |
| AC09 | with persona-target validation implemented |
| AC10 | with all/_all normalisation preserved |
| AC11 | Deterministic persona ordering established |
| AC12 | with invocation body executes through governed runtime |
| AC13 | No implicit parallel execution |
| AC14 | Per-iteration governance admission preserved |
| AC15 | Per-target governance admission preserved |
| AC16 | Canonical error attribution preserved |
| AC17 | Per-iteration evidence journalled |
| AC18 | Per-target evidence journalled |
| AC19 | Recorded replay performs zero reinvocation |
| AC20 | Existing WS-7 contracts preserved |
| AC21 | REJECTED-LOUD fixtures correctly graduated |
| AC22 | Typed negative-path fixtures remain effective |
| AC23 | FM-M9 production conformance demonstrated |
| AC24 | XM8/M7 drift fully attributed |

24/24 PASS required for LE-M3 acceptance.

## 10. LE-M4 Error-Handling Scope Ratification

The Authority accepts the LE-M0 recommendation for Model A′.

The initial LE-M4 scope SHALL focus on making the existing runtime ERROR stage type author-reachable.

This includes:

- Existing ON_ERROR transition compatibility.
- Existing error.* binding.
- Existing error-stage execution.
- Existing governance refusal precedence.
- Existing journal and replay evidence.
- Failed-but-complete termination semantics.

Deferred

- Block-scoped handlers.
- Nested lexical handlers.
- try/catch/finally.
- Automatic restart.
- Recovery/snapshot machinery.
- New lifecycle states.

Pause #12 remains binding.

No implementation is authorised by this determination.

## 11. LE-M1 Progression

The Authority accepts LE-M0's recommendation that computed indexing is the first implementation milestone.

The future LE-M1 commission SHALL:

- Preserve literal ordinal indexing.
- Introduce evaluated index expressions.
- Reuse the existing typed evaluator.
- Reuse the existing WS-3 resolver.
- Reject Boolean, float, string, negative and nil indices.
- Preserve out-of-range failure classifications.
- Reconcile grammar and generated parser artifacts.
- Run the mandatory parser-regeneration full regression.
- Attribute XM8/M7 drift.
- Demonstrate production CLI conformance.
- Stop before LE-M2.

LE-M1 requires a separate implementation commission.

## 12. Recording Direction

Zed SHALL:

- Record this Authority instrument verbatim.
- Mark LE-M0 ACCEPTED GREEN.
- Ratify the revised D15 milestone allocation.
- Update the provisional LE-M3 checklist to include with.
- Record the distinct semantics of with and for each.
- Preserve the existing with REJECTED-LOUD contract until LE-M3 implementation.
- Record the shared execution/evidence architecture requirement.
- Record LE-M4 Model A′ as the preferred initial handler scope.
- Update the session log and active tranche additively.
- Return the acceptance-recording evidence.
- STOP before LE-M1, LE-M2, LE-M3 or LE-M4 implementation.

## 13. Final Authority Determinations

- D-1: LE-M0 is ACCEPTED GREEN.
- D-2: The 40/40 fixtures and 40/40 acceptance assessments are accepted.
- D-3: The revised LE-M1..M5 allocation is ratified.
- D-4: LE-M3 SHALL include both bounded for each and persona-scoped with realisation.
- D-5: with and for each remain distinct language constructs.
- D-6: Both SHALL share the accepted governed execution and evidence architecture.
- D-7: No implicit parallel execution is authorised.
- D-8: Existing with REJECTED-LOUD behaviour remains binding until implementation acceptance.
- D-9: LE-M3-AC01..AC24 are adopted as the provisional implementation acceptance checklist.
- D-10: LE-M4 Model A′ is accepted as the preferred initial authored-handler design.
- D-11: Block-scoped handling and try/catch/finally remain deferred.
- D-12: Pause #12 remains binding.
- D-13: LE-M1 is the next implementation milestone, requiring separate commission.
- D-14: No product-source, parser, runtime or EMR modification is authorised by this acceptance.
- D-15: XM8, M7, FCQR and standing-pause restrictions remain unchanged.
- D-16: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT LE-M0 AND RATIFY LE-M3 BOUNDED ITERATION PLUS PERSONA-SCOPED with REALISATION

LE-M0: ACCEPTED GREEN
LE-M1: NEXT COMMISSION REQUIRED
LE-M2: NOT RELEASED
LE-M3: for each + with SCOPE RATIFIED, IMPLEMENTATION NOT RELEASED
LE-M4: MODEL A′ PREFERRED, NOT RELEASED
LE-M5: NOT RELEASED
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Instrument.

---

Drafting rationale

This determination accepts Zed's LE-M0 findings while making a deliberate programme-level improvement: implement with when the shared iteration and evidence machinery is built for for each, rather than leaving a parsed-but-unexecutable construct for another workstream.

It avoids conflating their semantics:

- for each processes data collections through immutable item bindings.
- with scopes authored invocations to personas.

Both can share execution, governance, journalling and replay infrastructure without creating duplicate schedulers or introducing implicit parallelism.

The decision is recorded now, but implementation remains gated until LE-M3. This preserves the accepted WS-LE sequence and keeps Chorais moving towards MVP and ECOS-F completion without prematurely expanding DX or GOV.

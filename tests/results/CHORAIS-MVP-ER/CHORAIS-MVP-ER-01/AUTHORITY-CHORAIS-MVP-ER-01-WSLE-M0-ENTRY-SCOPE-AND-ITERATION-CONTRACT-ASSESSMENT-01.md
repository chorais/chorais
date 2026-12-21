# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-01
Language Evolution Entry Assessment, Existing with Semantics, Bounded for each, Immutable Publication, Computed Indexing and Error Handling

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE
Milestone: LE-M0
Classification: Evidence-only architectural and implementation-scope assessment
Methodology: FM-M7 and FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

## 1. Purpose

The Authority commissions LE-M0 to establish the exact remaining language-evolution work and its minimum safe implementation sequence.

LE-M0 SHALL:

- Verify WS-7 closure and inherited contracts.
- Reconcile accepted WS6-D D2 language capabilities.
- Investigate existing with semantics.
- Determine overlap between with and proposed for each.
- Establish current-item binding and reference semantics.
- Assess computed indexing.
- Assess immutable define publication.
- Assess bounded iteration.
- Assess on error against WS-7.
- Identify grammar, IR, runtime, journal and replay impacts.
- Propose certified implementation surfaces.
- Return a bounded WS-LE implementation schedule.

LE-M0 SHALL NOT modify language or runtime behaviour.

## 2. Entry Conditions

| Gate | Required evidence |
|---|---|
| ENTRY01 | WS-7 closure instrument recorded |
| ENTRY02 | W7-M7 final acceptance evidence available |
| ENTRY03 | WS6-D D2 accepted implementation baseline verified |
| ENTRY04 | WS-LE designation and tranche-map status verified |
| ENTRY05 | Current HEAD and working tree attributed |
| ENTRY06 | XM8 manifest and membership verified |
| ENTRY07 | Existing nineteen-member drift ledger reconciled |
| ENTRY08 | M7 and DS18 preservation qualifications recorded |
| ENTRY09 | All thirteen standing pauses verified |
| ENTRY10 | Pause #12 applicability identified |
| ENTRY11 | FCQR statuses independently verified |
| ENTRY12 | No unauthorised successor implementation present |

12/12 PASS required before the assessment proceeds.

A missing formal workstream designation or closure record SHALL be reported rather than inferred.

## 3. Mandatory with Investigation
LE-M0-WITH01..WITH16

The Authority directs Zed to inspect the actual grammar, AST, IR, EffectiveIR, lowering and runtime treatment of with.

The investigation SHALL establish whether with currently:

- Binds an execution context.
- Binds a returned value.
- Iterates over a returned collection.
- Applies a transformation to multiple results.
- Supplies arguments to a stage.
- Establishes lexical scope.
- Exposes a current-item variable.
- Exposes an index or ordinal.
- Supports nested processing.
- Preserves source ordering.
- Supports parallel execution.
- Produces per-item evidence.
- Propagates errors per item.
- Supports replay.
- Is reachable through the production CLI.
- Has accepted regression fixtures.

Every question SHALL be answered from implementation evidence, not inferred from the keyword's name.

### Required classification

For each behaviour:

- IMPLEMENTED
- PARTIALLY IMPLEMENTED
- PARSED ONLY
- DOCUMENTED ONLY
- ABSENT
- INCOMPATIBLE WITH CURRENT CONTRACT

## 4. with Versus for each

Zed SHALL determine whether for each represents:

**Option A: Existing iteration syntax under another name**

with already performs the necessary iteration, making for each potentially redundant.

**Option B: A distinct iteration abstraction**

with establishes context or result binding, while for each provides explicit bounded repetition.

**Option C: A lower-level iteration mechanism**

with provides the execution machinery that for each could reuse through desugaring.

**Option D: An unrelated construct**

with has no meaningful iteration semantics, requiring a separate bounded implementation.

### Selection principle

Prefer reusing accepted execution semantics over creating another iteration engine.

However, syntax reuse SHALL NOT silently change the meaning of existing with constructs.

## 5. Current-Item Binding Contract

This is a mandatory LE-M0 determination.

The Authority requires Zed to establish how a returned collection element becomes available inside an iteration body.

```
// Illustrative future syntax
for each item in ${stages.Search.results} {
    let title = ${item.title}

    if ${item.verified} {
        // Process the current item
    }
}
```

This is conceptual syntax, not confirmed valid Chord.

The assessment SHALL establish:

- Whether item already has a binding contract.
- Whether an explicit iterator variable is necessary.
- Whether `${item.field}` is compatible with WS-3.
- Whether current-item references should use a distinct lexical namespace.
- Whether the ordinal is available.
- Whether nested loops shadow or distinguish item bindings.
- Whether values remain immutable.
- Whether an item can be published outside the iteration.
- Whether an absent field fails explicitly.
- Whether an invalid item type fails with a canonical error.
- Whether item provenance survives transformation.
- Whether replay reconstructs the same binding.

### Mandatory design rule

The current item SHALL be an immutable, iteration-local binding.

It SHALL NOT be implemented as mutable global state.

### Reference-resolution question

Zed SHALL compare:

- Existing with item references.
- Existing D2 let lexical bindings.
- Existing WS-3 stage-result references.
- Existing literal ordinal indexing.
- Proposed computed indexing.

The recommendation must identify one coherent resolution contract.

## 6. Returned-Set and Collection Semantics

Zed SHALL investigate the existing representation of multi-result stage outputs.

### Required collection categories

- Lists.
- Arrays.
- Ordered result sets.
- Empty collections.
- Single-item collections.
- Null/missing results.
- Nested collections.
- Provider/tool-returned collections.
- Collective-derived collections.

### Required determinations

- Which collection types exist today?
- Which are iterable?
- Is order guaranteed?
- Can iteration be bounded?
- Can elements be addressed by ordinal?
- Can elements be addressed by computed index?
- Are returned elements typed?
- How is source provenance preserved?
- Can the collection change during iteration?
- What is the accepted failure behaviour?

The assessment SHALL distinguish sequential processing from parallel fan-out.

No implicit parallel execution is authorised.

## 7. Computed Indexing

The accepted D2 language supports literal ordinal indexing.

LE-M0 SHALL assess extending it to evaluated indices.

### Required contract questions

- Integer-only index admissibility.
- Boolean exclusion.
- Negative-index treatment.
- Out-of-range behaviour.
- Missing collection behaviour.
- Nested indexing.
- Evaluation order.
- Determinism.
- WS-3 resolver reuse.
- Interaction with current-item bindings.

### Acceptance principle

Computed indexing SHALL reuse the accepted expression evaluator and reference-resolution architecture.

No second resolver is authorised.

## 8. Immutable define Publication

LE-M0 SHALL establish the distinction between:

- Local immutable let.
- Wider-scope immutable define.
- Stage output publication.
- Iteration-local values.
- Published collection results.

### Mandatory questions

- Which scope receives a published binding?
- Is publication single-assignment?
- Can a value be published from inside a loop?
- What happens if multiple iterations publish the same name?
- What happens under parallel execution?
- How is publication journalled?
- How is replay reconstructed?
- How are conflicting publications rejected?
- Does publication require new IR carriage?
- Does it affect frozen binding contracts?

No mutable publication or loop-overwrite semantics are authorised.

## 9. Bounded for each

LE-M0 SHALL establish the smallest viable bounded iteration contract.

### Required properties

- Finite input collection.
- Deterministic ordering.
- Immutable current-item binding.
- Explicit iteration identity.
- Optional ordinal/index binding.
- Per-iteration lexical scope.
- Per-iteration governance admission.
- Per-iteration error attribution.
- Per-iteration journal evidence.
- Replay without reinvocation.
- Defined empty-collection behaviour.
- Defined termination behaviour.
- Explicit maximum iteration bounds.
- No implicit retries.
- No implicit parallelism.
- No mutable loop-carried state.

### Evidence architecture

Zed SHALL determine whether existing journal/EMR record classes can accommodate:

- Iteration start.
- Current-item identity.
- Ordinal.
- Source collection reference.
- Iteration result.
- Error disposition.
- Termination.
- Publication.
- Replay identity.

The assessment SHALL prefer additive record classes where genuinely necessary.

## 10. on error and WS-7 Compatibility

The deferred on error language construct is explicitly dependent on WS-7 taxonomy and transition contracts. The existing scheduling instrument also identifies standing Pause #12 as a control.

LE-M0 SHALL determine:

- Whether authored on error duplicates existing ON_ERROR.
- Whether it is a lexical handler or stage transition.
- Which errors it may intercept.
- Whether governance refusal is interceptable.
- How canonical error matching works.
- How original diagnostic identity is preserved.
- How handler precedence interacts with W7-M4.
- Whether handlers can terminate iteration.
- Whether handlers can continue to the next item.
- Whether handler execution is journalled.
- Whether replay preserves the selected handler.
- What exact Pause #12 exception would be required.

### Mandatory restriction

No new handler may weaken governance refusal, fabricate error evidence or introduce unauthorised recovery/retry behaviour.

Pause #12 remains binding. No exception is granted by LE-M0.

## 11. Required Analytical Fixtures
LE-M0-F01..F20

| Fixture | Required evidence |
|---|---|
| F01 | Existing with grammar identified |
| F02 | Existing with AST/IR representation |
| F03 | Existing with runtime behaviour |
| F04 | Existing with production reachability |
| F05 | Returned-set representation identified |
| F06 | Current-item reference behaviour established |
| F07 | Empty collection behaviour established |
| F08 | Multiple-item ordering established |
| F09 | Nested-item scope assessed |
| F10 | Existing ordinal indexing verified |
| F11 | Computed indexing gap established |
| F12 | Existing let scope verified |
| F13 | define publication gap established |
| F14 | Existing iteration evidence assessed |
| F15 | Existing replay compatibility assessed |
| F16 | on error/ON_ERROR overlap established |
| F17 | WS-7 error taxonomy compatibility assessed |
| F18 | Governance-refusal precedence assessed |
| F19 | Parser/certified-surface impact assessed |
| F20 | Minimum implementation sequence recommended |

These fixtures may be satisfied through code inspection, existing executable tests and deterministic read-only probes.

A fixture may PASS by demonstrating that a capability is absent.

## 12. LE-M0 Acceptance Criteria
LE-M0-AC01..AC24

| Gate | Mandatory assessment |
|---|---|
| AC01 | WS-7 closure and successor authority verified |
| AC02 | D2 implementation baseline reconciled |
| AC03 | Existing with semantics established |
| AC04 | with production reachability established |
| AC05 | with versus for each overlap resolved |
| AC06 | Current-item binding contract proposed |
| AC07 | Returned-set types and ordering established |
| AC08 | Empty/nested collection behaviour assessed |
| AC09 | Existing lexical binding reused |
| AC10 | Computed indexing scope established |
| AC11 | Immutable define scope established |
| AC12 | Bounded for each contract established |
| AC13 | Per-iteration identity/evidence specified |
| AC14 | Governance admission preserved |
| AC15 | Canonical error taxonomy preserved |
| AC16 | on error/ON_ERROR compatibility assessed |
| AC17 | Pause #12 requirements identified |
| AC18 | Journal/replay compatibility assessed |
| AC19 | Grammar/parser impact identified |
| AC20 | XM8/M7 and standing-pause impact identified |
| AC21 | FM-M9 production-surface requirements identified |
| AC22 | Deferred/excluded features preserved |
| AC23 | Milestone boundaries and dependencies proposed |
| AC24 | Minimum implementation recommendation returned |

24/24 evidenced assessments required.

A PASS indicates that the question has been answered, not necessarily that the capability is implemented.

## 13. Required Deliverables

- LE-M0-D01: Entry and Baseline Verification.
- LE-M0-D02: WS-7 Contract Inheritance Matrix.
- LE-M0-D03: Existing with Grammar/IR/Runtime Assessment.
- LE-M0-D04: Returned-Set and Current-Item Binding Assessment.
- LE-M0-D05: with Versus for each Alternatives.
- LE-M0-D06: Computed Indexing Contract.
- LE-M0-D07: Immutable define Publication Contract.
- LE-M0-D08: Bounded Iteration and Evidence Contract.
- LE-M0-D09: on error/WS-7 Compatibility.
- LE-M0-D10: Governance and Replay Preservation.
- LE-M0-D11: Parser and Certified-Surface Assessment.
- LE-M0-D12: FM-M9 Production-Conformance Requirements.
- LE-M0-D13: LE-M0-F01..F20 Evidence.
- LE-M0-D14: LE-M0-AC01..AC24 Matrix.
- LE-M0-D15: Final Milestone Allocation.
- LE-M0-D16: Implementation Commission Recommendation.

## 14. Scope Restrictions

LE-M0 SHALL NOT authorise:

- Grammar/parser modification.
- AST/IR schema modification.
- Runtime execution changes.
- New iteration machinery.
- New lexical binding implementation.
- New on error handlers.
- EMR schema changes.
- Provider transport changes.
- Governance admission changes.
- Recovery/retry implementation.
- General arithmetic.
- Mutable variables.
- Unbounded loops.
- DX defaults materialisation.
- GOV implementation.
- XM8 re-freeze.
- M7 re-pin.
- FCQR mutation.
- Standing-pause release.
- Remote push.

## 15. LE-M0 Return

Zed SHALL:

- Record the commission verbatim.
- Verify ENTRY01..ENTRY12.
- Trace with across grammar, IR and runtime.
- Execute F01..F20.
- Complete AC01..AC24.
- Produce D01..D16.
- Recommend the minimum milestone sequence.
- Record the assessment additively.
- Return GREEN / AMBER / RED.
- Request IMPLEMENT / HOLD / RETURN / STOP.
- STOP before LE-M1 implementation.

End of Authority Instrument.

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-01

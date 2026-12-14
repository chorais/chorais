# AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01

# Authority Implementation Commission: Interpolator Consumption, Typed Transformation and Chord Data-Flow Fidelity

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-C, Interpolator Consumption and Typed Transformation
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
Predecessors: WS3-A and WS3-B
Classification: Bounded implementation and conformance commission
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: Effective upon formal issue and opening-gate satisfaction

## 1. Purpose

The Authority commissions WS3-C to establish faithful runtime consumption of Chord-authored interpolator and transformation semantics.

WS3-A established canonical reference resolution.

WS3-B established access to eligible stage and join results.

WS3-C SHALL establish that these resolved values can be transformed and consumed through the existing Chord and Chorais execution pathway.

Primary objective

A Chord-authored reference SHALL resolve to its intended value, pass through the declared transformation chain, and reach the consuming tool or provider with the correct resulting value and type.

The implementation must demonstrate actual behavioural consumption, not merely parser acceptance or IR carriage.

## 2. Architectural Direction

WS3-C SHALL consume the existing WS3-A and WS3-B contracts.

The implementation SHALL:

Use the accepted five-root reference vocabulary.
Preserve existing qualified-reference semantics.
Reuse the canonical runtime resolver.
Preserve join-result eligibility.
Apply transformations in declared order.
Preserve type information.
Fail explicitly on unsupported transformations.
Preserve governance and provenance.
Produce replay-compatible evidence.

No competing interpolation engine is authorised.

Language preservation

The Executor SHALL prefer existing Chord interpolation and filter syntax.

Grammar, parser, AST and EffectiveIR changes are excluded unless separately authorised.

## 3. Mandatory Opening Gate

Before behavioural implementation, Zed SHALL:

Verify the accepted WS3-A and WS3-B baselines.
Inspect the existing interpolator and filter contracts.
Inventory every currently declared transformation.
Trace Chord source through AST, IR, EffectiveIR and runtime consumption.
Identify carried-but-unconsumed transformation semantics.
Confirm existing binding and governance boundaries.
Verify System Probe availability.
Record proposed implementation surfaces.
Reconcile the interim XM8 ledger.
Run Chord sanity and relevant regression baselines.
Opening determination

Produce:

WS3-C-OPENING-AND-SCOPE-RECORD-01.md

No behavioural implementation SHALL begin until the opening gate passes.

If an existing interpolator requires a new language contract, Zed SHALL return for Authority determination.

## 4. Interpolator Inventory and Traceability

The Executor SHALL inventory all relevant Chord interpolation constructs and transformation capabilities.

For each, record:

Field	Required evidence
Chord declaration	Actual accepted authoring form
AST	Parsed representation
IR	Preserved transformation declaration
EffectiveIR	Resolved effective configuration
Runtime consumer	Exact execution component
Input type	Accepted input contract
Output type	Produced value
Failure behaviour	Explicit diagnostic
Governance	Applicable admission
Provenance	Source and transformation attribution
Realisation	R1–R5 classification

The inventory SHALL distinguish:

Fully consumed transformations.
Contract-only transformations.
Component-only implementations.
Disconnected runtime implementations.
Unsupported transformations.

No declared transformation may silently disappear.

## 5. Transformation Semantics
### 5.1 Resolution before transformation

References SHALL be resolved through the WS3-A contract before transformation.

An unresolved reference must not be passed to an interpolator as literal text unless the accepted contract explicitly permits that behaviour.

### 5.2 Ordered transformations

Where multiple transformations are declared, the runtime SHALL apply them in authored order.

No implicit reordering is permitted.

### 5.3 Type preservation

The implementation SHALL distinguish:

String values.
Numeric values.
Boolean values.
Structured objects.
Collections.
Explicitly absent values.

A transformation may change a type only where its accepted contract permits that conversion.

### 5.4 Failure behaviour

The runtime SHALL fail explicitly for:

Unknown interpolators.
Invalid input types.
Missing references.
Unsupported transformations.
Invalid transformation arguments.
Prohibited value access.

No silent fallback to the original value is permitted.

## 6. WS3-A and WS3-B Compatibility

The same transformation model SHALL apply to:

Composition inputs

Values resolved through inputs..

Stage outputs

Values resolved through stages..

Join results

Values resolved through joins..

Memory values

The memory. root remains subject to WS3-D implementation and governance.

Error values

The error. root remains subject to its accepted execution context.

WS3-C SHALL NOT independently activate deferred memory or error-access capabilities.

## 7. System Probe End-to-End Conformance

The existing System Probe remains the primary runtime proving instrument.

No plugin modification is authorised.

SP-C1: Input Transformation

A Chord-authored input is resolved, transformed and passed to greet.

PASS: The independent shell subprocess receives the transformed value.

SP-C2: Stage Output Transformation

The output of system_name is transformed and passed to greet.

PASS: The transformed result reaches the second subprocess.

SP-C3: Join-Result Transformation

A selected delayed_echo result is transformed and consumed by greet.

PASS: The consumed value belongs to the eligible join-result population.

SP-C4: Chained Transformations

A value passes through two or more declared transformations.

PASS: Execution follows the authored transformation order.

SP-C5: Invalid Transformation

A declared transformation receives an invalid value.

PASS: Explicit failure occurs before dependent subprocess execution.

## 8. Acceptance Test Matrix
ID	Scenario	Required outcome
INT-01	String transformation	Correct transformed string
INT-02	Structured input	Structure and type preserved where required
INT-03	Chained transformations	Authored order honoured
INT-04	Invalid input type	Explicit failure
INT-05	Missing reference	Explicit failure
INT-06	Transformation failure	Attributable diagnostic
INT-07	Provenance	Transformation lineage preserved
INT-08	Replay	Equivalent transformation decision reproducible
INT-09	Unknown interpolator	Explicit refusal
INT-10	Invalid arguments	Explicit validation failure
INT-11	Literal value	No unintended transformation
INT-12	Stage output	Correct value consumed
INT-13	Join-selected result	Eligibility preserved
INT-14	Governance refusal	No prohibited value consumption
INT-15	Type-changing transformation	Contractual output type honoured
INT-16	Repeated execution	Stable results and evidence
Acceptance Gate WS3-C1

All mandatory transformation tests SHALL pass through the accepted runtime pathway.

Component-only tests are insufficient for runtime-realisation claims.

## 9. Negative-Path Integrity

The Executor SHALL demonstrate:

Unknown transformations fail explicitly.
Missing references do not become empty strings.
Invalid types are not silently coerced.
Failed transformations do not return synthetic success.
Prohibited values are not exposed.
Failed or late participants are not reintroduced through transformation.
Existing tool governance remains authoritative.
Acceptance Gate WS3-C2

No unresolved or prohibited value may reach a consuming provider through an interpolator.

## 10. User-Facing Chord Examples

The Executor SHALL provide complete examples demonstrating:

Input → transformation → tool.
Stage output → transformation → tool.
Join result → transformation → tool.
Chained transformations.
Invalid transformation and diagnostic.

Each example SHALL explain:

The original value.
The reference used.
The transformation applied.
The resulting value and type.
The consuming stage.
The expected execution result.

The examples must be understandable without inspecting Chorais runtime code.

## 11. Chord Fixture Corpus

Add or reuse fixtures under the appropriate established runtime fixture directory.

Every newly realised Chord interpolation capability SHALL have:

A valid .chord fixture.
Relevant negative-path coverage.
Parser and lowering evidence.
Runtime execution evidence.
A reference in the fixture manifest.

Run the accepted sanity command:

scripts/chord-sanity-all

The Executor SHALL verify that the complete corpus is discovered and evaluated.

No fixture may be silently omitted.

Acceptance Gate WS3-C3

The expanded Chord fixture corpus remains green.

## 12. Documentation Designator Matrices

WS3-C SHALL update the existing additive documentation-planning matrices:

docs/examples-matrix.md
docs/walkthrough-matrix.md
docs/tutorials-matrix.md

At minimum, add or update designators for:

Basic interpolation.
Chained transformations.
Typed transformations.
Stage-output transformation.
Join-result transformation.
Transformation failures.

Each designator SHALL include:

Originating WS3-C capability.
Current realisation level.
Chord fixture reference.
Runtime test reference.
Expected outcome.
Negative-path scenario.
Generation readiness.
Future ECOS-J documentation ownership.

No full tutorial generation or docs-examples skill implementation is authorised.

## 13. Governance and Replay

WS3-C SHALL preserve the existing MVP-GOV1-01 binding-governance model.

The Executor SHALL demonstrate:

Governance evaluation before restricted value consumption.
No unauthorised access through transformation chains.
Binding-source attribution.
Transformation identity.
Input and output type evidence.
Consuming-stage attribution.
Replay-compatible transformation ordering.
Acceptance Gate WS3-C4

Governance and provenance remain consistent with WS3-A and WS3-B.

## 14. Interim XM8 Preservation

The consolidated XM8 re-freeze remains deferred until WS-3 completion.

The Executor SHALL:

Preserve the current lockdown manifest.
Record protected-file digests before modification.
Append authorised changes to the interim ledger.
Recompute digests after implementation.
Run XM8 lockdown.
Reconcile every discrepancy by exact path and digest.
Stop on unexplained drift.

No manifest modification is authorised.

## 15. Explicit Exclusions

WS3-C SHALL NOT:

Modify grammar or parser.
Introduce new interpolation syntax.
Introduce a second resolver.
Introduce a new memory architecture.
Implement WS3-D persistence.
Modify System Probe.
Change join strategies.
Change coordinator selection.
Implement persona or cluster execution.
Introduce MCP transport.
Integrate Lattice.
Execute XM8 re-freeze.
Push commits remotely.
## 16. Stop Conditions

The Executor SHALL stop and return to the Authority if:

A grammar or parser change is necessary.
Existing transformation contracts cannot express the required behaviour.
A new resolver becomes necessary.
A protected surface requires unauthorised modification.
Governance cannot be preserved.
Type preservation cannot be established.
Join-result eligibility is weakened.
System Probe requires modification.
Existing WS3-A or WS3-B behaviour regresses.
Unexplained XM8 drift appears.
A standing pause prohibits the proposed work.
## 17. Required Deliverables

D1: Opening Baseline and Interpolator Inventory.

D2: Chord-to-Runtime Transformation Traceability Matrix.

D3: Interpolator Implementation Report.

D4: INT-01..INT-16 Acceptance Matrix.

D5: SP-C1..SP-C5 System Probe Evidence.

D6: Negative-Path and Governance Report.

D7: Provenance and Replay Report.

D8: Chord Fixtures and Sanity Report.

D9: Documentation Designator Matrix Updates.

D10: Regression and Interim XM8 Ledger.

D11: Residual Concerns and WS3-D Dependencies.

D12: Authority Completion Recommendation.

## 18. Acceptance Gates
Gate	Requirement
WS3-C0	Opening baseline and authority verified
WS3-C1	INT-01..INT-16 passing
WS3-C2	Negative-path integrity
WS3-C3	Chord fixture corpus
WS3-C4	Governance and replay
WS3-C5	SP-C1..SP-C5 end-to-end execution
WS3-C6	WS3-A/B compatibility
WS3-C7	Documentation designators updated
WS3-C8	Regression and XM8 reconciliation

All gates are mandatory.

## 19. Completion Determination

The Executor SHALL recommend one of:

PASS
PASS WITH RESIDUAL CONCERNS
RETURN FOR CORRECTION
BLOCKED

The report SHALL identify:

Interpolator runtime-realisation level.
Supported transformation vocabulary.
Unsupported transformations.
Type-carriage limitations.
Governance and replay status.
Fixture-corpus status.
Documentation-matrix status.
Interim XM8 status.
Remaining WS3-D dependencies.

The Executor SHALL NOT self-certify WS3-C closure.

## 20. Final Authority Direction

The Authority commissions WS3-C as the next bounded Chorais implementation stage.

The intended outcome is:

CHORD-AUTHORED TRANSFORMATIONS ARE RUNTIME-CONSUMED.

RESOLVED VALUES REACH PROVIDERS WITH CORRECT TYPES.

TRANSFORMATION CHAINS ARE ORDERED AND ATTRIBUTABLE.

SYSTEM PROBE PROVIDES END-TO-END PROOF.

THE DOCUMENTATION MATRICES ARE UPDATED ADDITIVELY.

XM8 PRESERVATION REMAINS CONTROLLED AND DEFERRED.

WS3-D AND WS-5 REMAIN UNOPENED.

## Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Classification: BOUNDED IMPLEMENTATION
System Probe: EXISTING OPERATIONS ONLY
Documentation matrices: ADDITIVE UPDATES REQUIRED
ECOS-J: FUTURE DOCUMENTATION OWNER, NOT OPENED
XM8: INTERIM LEDGER CONTINUES
WS3-D: NOT OPENED
WS-5: NOT OPENED

End of Commission.

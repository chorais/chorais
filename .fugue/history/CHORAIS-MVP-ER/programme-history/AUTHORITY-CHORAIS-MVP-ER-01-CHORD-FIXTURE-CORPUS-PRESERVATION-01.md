# AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01

Recorded verbatim in programme history by the Executor (Zed) on 2026-12-14, on the Authority's direction that it may be issued alongside the RC-WS4-6 implementation acceptance (which requires its execution to begin only after the preservation gate is satisfied). Provenance: transmitted by the Authority (figurativelycthulhu); recorded byte-faithful below.

---

AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Authority Commission: Chord Language Fixture Consolidation, Sanity Coverage and Runtime Conformance Preservation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Bounded fixture implementation, validation and preservation commission
Status: DRAFT FOR ISSUE
Implementation authority: Limited to fixtures, tests and evidence records
Sequence: Following WS-4 closure; before WS-5 commissioning

1. Purpose

The Authority commissions consolidation of the Chord language fixtures representing all accepted and documented capabilities through WS-4.

The Executor SHALL establish a durable corpus under:

chorais/tests/fixtures/

The corpus SHALL:

Represent the relevant Chord language constructs.
Include capabilities established through WS-1 and WS-4.
Preserve previously accepted fixtures.
Provide representative positive and negative language examples.
Be discoverable by chord-sanity-all.
Exercise parsing and lowering.
Detect accidental language regressions following parser regeneration.
Provide a reusable foundation for subsequent workstreams.

The objective is not to duplicate every runtime test.

It is to ensure that the language constructs relied upon by Chorais remain structurally valid and continuously testable.

2. Scope

The commission SHALL cover the accepted language and runtime-conformance work completed up to and including WS-4.

2.1 WS-1: Execution Fidelity

Fixtures SHALL represent:

Basic Chord compositions.
Scena and stage declarations.
Sequential execution.
Tool invocation.
Provider declarations and references.
Authored invocation arguments.
Plugin capability references.
System Probe operations.
Stage transitions.
Entry-stage selection.
Supported execution configuration.
Governance declarations where language-expressible.
2.2 WS-4: Scheduling and Coordination

Fixtures SHALL represent:

Parallel stage declarations.
Invocation-level parallel blocks.
Fan-out.
Fan-in.
ALL strategy.
FIRST strategy.
ANY strategy.
NAMED joins.
QUORUM strategies.
> wait.
> aggregate.
Timeout continue.
Timeout partial.
Timeout freeze.
Determinism declarations.
Barrier declarations.
Dependency ordering.
Supported scheduling qualifiers.
2.3 RC-WS4-6

The corpus SHALL include the accepted Level-S timeout authoring forms once their language implementation has been accepted.

If RC-WS4-6 remains unaccepted when this commission executes, those fixtures SHALL be prepared separately and excluded from the passing canonical corpus until the relevant grammar and lowering contracts are valid.

3. Fixture Location and Organisation

The Executor SHALL first inspect the existing fixture directory conventions.

The preferred organisation is:

chorais/tests/fixtures/
    runtime/
        execution/
        plugins/
        governance/
        scheduling/
        coordination/
        timeouts/
        provenance/


This is a proposed structure, not permission to reorganise existing fixtures.

Zed SHALL use established runtime fixture directories where they already exist.

New directories may be introduced only where no suitable existing location exists.

Mandatory rules
No unnecessary fixture duplication.
No movement of existing fixtures without justification.
No changes to unrelated golden fixtures.
No arbitrary naming conventions.
No test-only Chord dialect.
No synthetic syntax that the canonical parser cannot accept.

The corpus must contain real Chord source files.

4. Mandatory Fixture Inventory

Before creating files, Zed SHALL inventory:

Existing .chord files.
Existing runtime fixture directories.
Existing grammar and parser fixtures.
Existing WS-1 System Probe examples.
Existing WS-4 concurrency examples.
Existing golden and conformance fixtures.
Existing fixtures consumed by chord-sanity-all.

For every relevant language construct, identify:

Existing fixture.
Required new fixture, if any.
Parser coverage.
AST coverage.
IR coverage.
EffectiveIR coverage.
Current realisation level.
Runtime conformance reference.
Required deliverable

D1: Chord Fixture Coverage Inventory

No new fixture SHALL be created merely to duplicate an existing equivalent example.

5. chord-sanity-all Integration

The Executor SHALL inspect the actual implementation of:

chord-sanity-all

Determine:

Which directories it scans.
Whether scanning is recursive.
Whether files are filtered.
Which parser entry point it uses.
Which lowering stages it executes.
How failures are reported.
Whether unsupported runtime constructs can still pass structural sanity.
Whether malformed fixtures are intentionally excluded.

The Executor SHALL not assume that placing a file under tests/fixtures/ automatically makes it discoverable.

5.1 Required behaviour

Every accepted positive fixture within the designated corpus SHALL be included in the sanity run.

The sanity run SHALL verify, as applicable:

Chord source → Parser → AST → IR → EffectiveIR

The Executor SHALL establish the actual supported depth of chord-sanity-all and document it.

5.2 No silent omissions

The Executor SHALL produce evidence that:

Every intended fixture was discovered.
Every discovered fixture was evaluated.
No fixture was silently skipped.
Failures identify the relevant file.
Parser and lowering failures remain distinguishable.
5.3 Command preservation

The existing chord-sanity-all command SHALL remain authoritative.

No replacement command or parallel sanity implementation is authorised.

If the command does not discover the intended runtime fixtures, Zed SHALL report the gap and propose the smallest correction.

Changes to the command itself require separate Authority clarification.

6. Fixture Classification

The corpus SHALL distinguish three categories.

F-A: Positive Structural Conformance

Valid Chord source that must parse and lower successfully.

These fixtures form the principal chord-sanity-all corpus.

F-B: Negative Language Conformance

Intentionally invalid Chord source used to prove explicit parser or lowering failures.

These SHALL remain in the appropriate negative-test location.

They SHALL NOT be included in an all-positive sanity scan unless the command explicitly supports expected-failure classification.

F-C: Runtime Conformance

Valid Chord source used by runtime tests.

These fixtures may parse and lower successfully while requiring additional runtime configuration, plugins or governance.

They SHALL be structurally valid without requiring runtime execution during the sanity check.

7. Mandatory Coverage Matrix
Family	Required fixture coverage
Basic execution	Valid scena and stage composition
Providers	Declared provider identity and references
Tools	Zero-argument and parameterised invocation
Plugins	Canonical System Probe references
Sequential	Ordered stage execution
Parallel	Level-I and Level-S forms
Strategies	ALL, FIRST, ANY, NAMED, QUORUM
Coordination	Wait, aggregate and dependency declarations
Timeout	Continue, partial and freeze
Governance	Authored restrictions and configuration
Determinism	Existing valid deterministic declarations
Unsupported constructs	Structurally valid examples retained with explicit runtime limitations
Important distinction

A fixture passing chord-sanity-all proves structural language conformance, not runtime realisation.

The acceptance report SHALL link each fixture to its separate runtime test where runtime behaviour is claimed.

8. Parser Regeneration Protection

The commission SHALL preserve the parser-rebuild discipline established for RC-WS4-6.

The canonical rebuild entry point remains:

scripts/rebuild_chord_parser.sh

However, this commission SHALL NOT modify the grammar or regenerate the parser unless separately authorised.

The fixture corpus SHALL provide a regression baseline for subsequent parser rebuilds.

Required preservation

Zed SHALL record:

Current grammar digest.
Current parser baseline.
Current AST baseline.
Fixture corpus inventory.
Sanity results before fixture additions.
Sanity results after fixture additions.

No fixture shall be weakened merely to accommodate a parser regression.

9. Acceptance Tests
FC-01: Fixture Discovery

All intended positive fixtures are discovered by chord-sanity-all.

FC-02: Parse Success

Every positive fixture parses successfully.

FC-03: AST Construction

Every positive fixture produces the expected AST representation.

FC-04: IR Construction

Every positive fixture lowers into IR.

FC-05: EffectiveIR Construction

Every applicable fixture successfully reaches EffectiveIR.

FC-06: Structural Preservation

Important authored fields survive lowering.

FC-07: Strategy Coverage

ALL, FIRST, ANY, NAMED and QUORUM forms are represented.

FC-08: Timeout Coverage

Continue, partial and freeze forms are represented.

FC-09: Sequential Preservation

Existing sequential fixtures remain green.

FC-10: System Probe Coverage

WS-1 plugin invocation fixtures remain structurally valid.

FC-11: Concurrency Coverage

WS-4 parallel and join fixtures remain structurally valid.

FC-12: Negative Fixture Separation

Expected-failure fixtures do not produce false sanity failures.

FC-13: No Silent Skips

The discovered fixture count matches the intended inventory.

FC-14: No Grammar Modification

Grammar, parser and AST implementation remain unchanged.

FC-15: Runtime Evidence Linkage

Every runtime-realised feature has an associated runtime conformance reference.

FC-16: Repeatability

Repeated sanity runs produce equivalent results.

10. Evidence Requirements

The Executor SHALL produce:

Existing fixture inventory.
New fixture inventory.
Fixture-to-language-construct matrix.
Fixture-to-runtime-test matrix.
chord-sanity-all command inspection.
Pre-change sanity result.
Post-change sanity result.
Discovered-file count.
Evaluated-file count.
Per-file parse/lowering results.
Negative-fixture separation evidence.
Grammar/parser/AST unchanged verification.
Regression results.
Final fixture manifest.
11. Acceptance Gates
FC-G1: Corpus Completeness

Every relevant language construct through WS-4 is represented or explicitly dispositioned.

FC-G2: Sanity Discoverability

Every designated positive fixture is discovered.

FC-G3: Structural Fidelity

Every positive fixture parses and lowers correctly.

FC-G4: Runtime Traceability

Runtime-realised capabilities link to executable conformance tests.

FC-G5: Preservation

No unrelated fixture, grammar or parser changes occur.

FC-G6: Repeatability

The sanity command produces stable, attributable results.

FC-G7: Future Rebuild Readiness

The corpus is suitable as a regression baseline for future Chord parser regeneration.

12. Explicit Exclusions

The commission does not authorise:

Grammar changes.
Parser changes.
AST implementation changes.
EffectiveIR redesign.
Runtime execution changes.
New scheduling semantics.
New plugin capabilities.
System Probe modification.
Golden fixture re-baselining.
XM8 manifest modification.
New parser-generation machinery.
WS-5 implementation.
Reopening WS-1 or WS-4.
13. Stop Conditions

The Executor SHALL stop and return to the Authority if:

A required fixture cannot parse under the accepted grammar.
A required lowering path is broken.
chord-sanity-all omits designated fixtures.
The command requires modification.
A fixture requires unsupported syntax.
Existing accepted fixtures fail unexpectedly.
A proposed change touches a pinned or excluded surface.
A fixture can pass only by weakening validation.
Existing language semantics would need reinterpretation.

Every stop condition SHALL include the smallest proposed corrective disposition.

14. Required Deliverables

D1: Existing Fixture and Coverage Inventory.

D2: chord-sanity-all Behaviour Assessment.

D3: Fixture Organisation and Naming Plan.

D4: New and Reused Chord Fixture Corpus.

D5: Language-to-Fixture Traceability Matrix.

D6: Fixture-to-Runtime Evidence Matrix.

D7: Sanity Execution Report.

D8: Regression and Preservation Report.

D9: Future Parser-Rebuild Baseline Record.

D10: Authority Completion Recommendation.

15. Future Workstream Requirement

The Authority establishes the following proposed standing rule for the Chorais MVP tranche:

Every future workstream that introduces, realises or materially changes Chord language semantics SHALL provide corresponding canonical .chord fixtures under the appropriate chorais/tests/fixtures/ location.

The fixture contribution SHALL:

Be structurally valid.
Be discoverable by chord-sanity-all.
Exercise the relevant parser and lowering pathway.
Preserve authored semantic fields.
Link to runtime evidence where runtime realisation is claimed.
Be included in future parser-regeneration regression validation.

This rule SHALL apply to WS-5 and subsequent workstreams once ratified.

16. Completion Determination

The Executor SHALL recommend one of:

PASS: Complete corpus and sanity coverage.
PASS WITH RECORDED LIMITATIONS: All mandatory structural checks pass, with explicit exclusions.
RETURN FOR CORRECTION: Required fixtures or lowering checks fail within authorised scope.
BLOCKED: Additional Authority is required.

The Executor SHALL NOT self-certify completion.

17. Final Authority Direction

The Authority directs Zed to establish the canonical Chord fixture corpus for the completed WS-1 and WS-4 capabilities.

The objective is to make chord-sanity-all a dependable, quick language-regression check before and after parser changes.

The Executor SHALL preserve the distinction between:

Language validity: Chord parses and lowers.
Runtime realisation: Chorais consumes and executes the declared semantics.
End-user realisation: The capability is demonstrated through an intended user-facing entry point.

The fixture corpus supports the first of these directly and provides traceability to the others.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Classification: BOUNDED FIXTURE AND CONFORMANCE COMMISSION
Implementation scope: FIXTURES, TESTS AND EVIDENCE ONLY
Grammar/parser changes: NOT AUTHORISED
WS-5 opening: RESERVED

End of Commission.

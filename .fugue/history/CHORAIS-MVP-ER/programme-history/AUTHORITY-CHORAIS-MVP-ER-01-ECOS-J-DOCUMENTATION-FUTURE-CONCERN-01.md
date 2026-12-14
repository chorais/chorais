# AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01

> Recorded verbatim by the Executor (Zed), 2026-12-14. Status as transmitted: DRAFT FOR ISSUE; the Authority's transmittal of this instrument constitutes formal issue for recording purposes. Addendum DOC-MATRIX-01 recorded separately. No historical evidence has been retrospectively rewritten.

---

AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01
Authority Disposition: Essential Developer Documentation, Tutorials, Examples and Future-Concern Preservation

Authority: figurativelycthulhu
Executor: Zed
Originating programme: Chorais MVP Execution Realisation
Originating tranche: CHORAIS-MVP-ER-01
Proposed destination: ECOS-J, Plugin Formalisation
Classification: Future-concern creation, ownership and deferral disposition
Priority: ESSENTIAL
Status: DRAFT FOR ISSUE
Implementation authority: Documentation planning and future-concern recording only

1. Purpose

The Authority directs the establishment of an essential future concern covering developer-facing documentation for Chord and Chorais.

The concern SHALL encompass:

Language documentation.
Real-world examples.
Tutorials.
Guided walkthroughs.
Developer onboarding.
Plugin development.
Execution and orchestration.
Data flow and interpolation.
Governance and diagnostics.
Testing and troubleshooting.

The intended documentation location is:

docs/examples/tutorials/

The Executor SHALL inspect existing documentation conventions before establishing the final directory structure.

The initial deliverable is a comprehensive documentation instruction and planning corpus, not the completed tutorials themselves.

The documentation instructions shall subsequently be consumed by the appropriate documentation skills as the remaining ECOS capabilities mature.

2. Future Concern Identity

Proposed identifier: ECOS-J-DEVELOPER-DOCUMENTATION-01

Title: Chord and Chorais Developer Documentation, Examples, Tutorials and Walkthroughs

Priority: ESSENTIAL

Proposed owner: ECOS-J, Plugin Formalisation

Status: OPEN, DEFERRED TO ECOS-J COMMISSIONING

The Executor SHALL verify the identifier and destination against Fugue's authoritative future-concern conventions.

If an equivalent concern already exists, it SHALL be extended by reference rather than duplicated.

Ownership boundary

ECOS-J SHALL own the documentation formalisation and acceptance obligation.

Relevant implementation workstreams remain responsible for providing accurate technical evidence and examples.

ECOS-J ownership does not transfer implementation responsibility from those workstreams.

3. Documentation Objective

The documentation must allow an end-user developer to progress from:

A problem they want to solve

through:

Understanding the relevant Chord concepts.
Designing a composition.
Writing the Chord source.
Selecting capabilities.
Configuring providers and plugins.
Executing the composition.
Inspecting outputs.
Understanding governance decisions.
Diagnosing failures.
Extending and testing the implementation.

The developer should not need to understand Chorais's internal Python execution machinery.

4. Mandatory Documentation Families
Family	Required content
Language reference	Chord syntax, declarations, qualifiers and semantics
Getting started	First composition, execution and inspection
Plugin tutorials	Discovery, admission, capability invocation and versioning
System Probe	Four operations and their execution contracts
Parallel execution	Fan-out, ALL, FIRST, ANY, NAMED and QUORUM
Coordination	Wait, aggregate, timeout and failure handling
Data flow	Inputs, stage outputs, qualified references and joins
Interpolators	Filter chains, types and transformation failures
Memory	Scoped execution memory and durable persistence
Governance	Permissions, refusals, provenance and replay
Troubleshooting	Parser errors, unresolved bindings and runtime failures
Testing	Fixtures, chord-sanity-all, conformance and regression

Each family SHALL distinguish realised functionality from planned or deferred capabilities.

5. Tutorial Structure

Every substantive tutorial SHALL follow a consistent developer journey.

T1. Problem scenario

Explain a realistic task and why a Chord composition is appropriate.

T2. Intended outcome

State what the completed example should accomplish.

T3. Prerequisites

Identify the required runtime, plugins, providers and configuration.

T4. Design

Explain the composition's actors, stages, capabilities and data flow.

T5. Implementation

Provide complete Chord source, not disconnected fragments.

T6. Execution

Provide the applicable commands and configuration.

T7. Expected results

Explain successful execution and observable evidence.

T8. Failure cases

Demonstrate realistic mistakes and their diagnostics.

T9. Extension

Show how the developer could extend the composition.

T10. Verification

Provide repeatable tests and expected outcomes.

The tutorial must remain understandable independently of the Authority history.

6. Real-World Scenario Catalogue

The initial instruction corpus SHALL propose tutorials including:

System information collection: Using System Probe.
Personalised greeting workflow: Inputs and tool arguments.
Parallel engineering checks: ALL, ANY and QUORUM.
Release-readiness assessment: Multiple evidence sources and coordinated results.
Data transformation: Interpolators and typed values.
Memory-backed workflow: Persisting and retrieving information.
Governed tool execution: Admission and refusal.
Custom plugin development: Building and registering a capability.
Multi-persona analysis: Cognitive execution, once realised.
Knowledge-enriched orchestration: Lattice integration, once authorised.

These are proposed tutorial scenarios, not claims that every scenario is currently end-user-realised.

7. Documentation Realisation Requirements

Every tutorial SHALL identify its supported realisation level:

R1 DESIGN-REALISED.
R2 CONTRACT-REALISED.
R3 COMPONENT-REALISED.
R4 RUNTIME-REALISED.
R5 END-USER-REALISED.

Only R5 capabilities may be presented as complete end-user walkthroughs without an explicit limitation.

Lower-level capabilities may appear in design explanations or forward-looking documentation, clearly labelled.

A passing Chord parser test SHALL NOT establish runtime or end-user readiness.

8. Documentation Instruction Corpus

The initial work SHALL produce instructions suitable for subsequent documentation-authoring activities.

Each instruction record SHALL include:

Tutorial identifier.
Target audience.
Problem scenario.
Learning objectives.
Required Chord concepts.
Required implementation capabilities.
Relevant .chord fixtures.
Runtime conformance evidence.
Proposed tutorial structure.
Required diagrams or examples.
Expected outputs.
Negative-path scenarios.
Dependencies.
Current realisation level.
Review and acceptance requirements.

This creates a reusable backlog for future documentation production.

9. Fixture and Example Traceability

The documentation SHALL consume the canonical Chord fixture corpus.

For each tutorial:

Identify the relevant .chord fixture.
Preserve accepted syntax.
Verify parsing and lowering.
Link to runtime tests where applicable.
Verify expected results.
Preserve negative-path behaviour.
Identify the supported runtime version.

Where a tutorial requires a new Chord example, the example SHALL be added to the appropriate fixture or documentation corpus and validated.

No tutorial may introduce unsupported syntax merely to improve readability.

10. Documentation Acceptance Criteria

The future ECOS-J commission SHALL require:

DOC-01: All relevant Chord language families inventoried.

DOC-02: Documentation coverage mapped to accepted runtime capabilities.

DOC-03: Each tutorial begins with a real-world problem.

DOC-04: Complete Chord source provided.

DOC-05: Prerequisites and execution instructions verified.

DOC-06: Expected results demonstrated.

DOC-07: Negative-path behaviour documented.

DOC-08: Governance and provenance explained.

DOC-09: Relevant examples pass chord-sanity-all.

DOC-10: Runtime claims supported by execution evidence.

DOC-11: Deferred capabilities labelled accurately.

DOC-12: Developer-facing terminology remains consistent.

DOC-13: Documentation can be maintained as contracts evolve.

DOC-14: Documentation skills can consume the instruction corpus without reconstructing the original Authority discussions.

11. Cross-Programme Future-Concern Reconciliation

The Authority additionally directs Zed to review deferred concerns across the MVP programme.

For every deferred concern, determine:

Whether it already has an authoritative Fugue record.
Whether its owner remains correct.
Whether its proposed commissioning destination is valid.
Whether its priority remains appropriate.
Whether its reconsideration trigger is explicit.
Whether its closure requirements are measurable.
Whether it duplicates another concern.
Whether it affects developer documentation.
Required routing principles
Chorais language evolution remains with its appropriate language owner.
ECOS-J owns plugin formalisation and the documentation concern established here.
WS-3 retains outstanding binding and data-flow concerns.
WS-5 receives relevant persona and cognition dependencies.
ECOS-F retains its established Lattice and Trust Fabric responsibilities.
Existing GOV, DX and RC historical lineages remain unchanged.

The Executor SHALL validate every destination against the authoritative programme records.

No programme is reopened or reassigned merely to record a future concern.

12. Fugue Recording Requirements

The Executor SHALL inspect the authoritative .fugue/future/ conventions before recording.

The new documentation concern SHALL:

Use the established identifier convention.
Record ECOS-J as its proposed commissioning destination.
Preserve the originating Authority act.
Record ESSENTIAL priority.
Identify its reconsideration trigger.
Identify its acceptance requirements.
Link relevant MVP workstreams.
Preserve its deferred status until commissioned.

The MVP residual-concerns register SHALL reference the authoritative Fugue entry.

It SHALL NOT become a competing source of authority.

13. Required Deliverables

D1: Existing Documentation and Example Inventory.

D2: Chord Language Documentation Coverage Matrix.

D3: Developer Tutorial Scenario Catalogue.

D4: Tutorial Instruction Template.

D5: Documentation Skills Handover Specification.

D6: Fixture-to-Documentation Traceability Matrix.

D7: ECOS-J Documentation Future-Concern Record.

D8: Cross-Programme Deferred-Concern Reconciliation.

D9: Fugue Future-Concern Recording Report.

D10: Authority Completion Recommendation.

14. Immediate Acceptance Gates

The current recording commission SHALL be complete when:

Existing documentation locations inspected.
ECOS-J ownership validated.
Equivalent future concerns checked.
Documentation concern recorded at ESSENTIAL priority.
Tutorial instruction structure established.
Relevant Chord capability families mapped.
Existing fixture evidence linked.
Deferred concerns reconciled to their destinations.
No duplicate Fugue records created.
No historical programme ownership changed.
MVP residual register updated by reference.
No implementation or completed tutorial production falsely claimed.
15. Explicit Exclusions

This disposition does not authorise:

Complete tutorial production.
Publication of documentation.
Grammar or parser changes.
Runtime implementation.
Plugin architecture changes.
Opening ECOS-J.
Reopening closed workstreams.
Closing unrelated Future Concerns.
Changing existing programme ownership.
Remote Git push.

The instruction corpus is a preparatory deliverable.

Full documentation creation requires subsequent ECOS-J commissioning.

16. Final Authority Determination

The Authority determines:

DEVELOPER DOCUMENTATION: ESSENTIAL FUTURE CONCERN.

PROPOSED OWNER: ECOS-J PLUGIN FORMALISATION.

INITIAL DELIVERABLE: DOCUMENTATION INSTRUCTION CORPUS.

TARGET: docs/examples/tutorials/.

REAL-WORLD, STEP-BY-STEP WALKTHROUGHS: MANDATORY FUTURE ACCEPTANCE.

ALL DEFERRED CONCERNS: AUTHORITATIVE FUGUE ROUTING REQUIRED.

NO ECOS-J IMPLEMENTATION AUTHORISED.

NO EXISTING PROGRAMME OWNERSHIP SUPERSEDED.

Sign-off

Authority: figurativelycthulhu
Instrument: AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01
Priority: ESSENTIAL
Destination: ECOS-J
Current action: FUTURE-CONCERN RECORDING AND DOCUMENTATION INSTRUCTION PLANNING
Full documentation production: DEFERRED TO ECOS-J COMMISSIONING

End of Authority Disposition.

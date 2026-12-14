# AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 — ADDENDUM DOC-MATRIX-01

> Recorded verbatim by the Executor (Zed), 2026-12-14. Status as transmitted: DRAFT FOR INCORPORATION; the Authority's transmittal constitutes formal issue for recording purposes. Parent instrument recorded at `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01.md`. No historical evidence has been retrospectively rewritten.

---

ADDENDUM DOC-MATRIX-01
Additive Documentation Designator Matrices and Future Documentation-Skill Consumption

Parent instrument: AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01
Authority: figurativelycthulhu
Executor: Zed
Originating programme: Chorais MVP Execution Realisation
Future commissioning destination: ECOS-J, Plugin Formalisation
Classification: Binding documentation-planning and future-concern addendum
Priority: ESSENTIAL
Status: DRAFT FOR INCORPORATION
Implementation authority: Documentation matrices and recording only

1. Purpose

The Authority directs the establishment of three additive documentation-planning matrices:

docs/
├── examples-matrix.md
├── walkthrough-matrix.md
└── tutorials-matrix.md


These files SHALL serve as structured instruction sources for a future docs-examples skill.

The skill does not yet exist.

This addendum does not commission its implementation.

The matrices SHALL provide:

A durable inventory of required developer-facing content.
Structured designators for future content generation.
Traceability to accepted Chord and Chorais capabilities.
Links to executable fixtures and validation evidence.
Realisation-level and readiness information.
Programme and workstream ownership.
Dependencies and generation prerequisites.
Repeatable documentation acceptance requirements.

The matrices SHALL grow additively as programmes, tranches and workstreams deliver new capabilities.

2. Matrix Responsibilities
2.1 docs/examples-matrix.md

Purpose: Catalogue focused, executable examples of individual Chord and Chorais capabilities.

An example should answer:

How do I use this particular capability correctly?

Examples SHALL favour:

Small, complete Chord files.
One principal concept.
Minimal prerequisites.
Observable execution.
Expected results.
Negative-path behaviour where relevant.
Candidate examples
Basic Scena execution.
System Probe greet.
Provider selection.
Authored invocation arguments.
Qualified input references.
Stage-output references.
Join-selected results.
Parallel ALL.
Parallel ANY.
Parallel QUORUM.
Timeout and refusal.
Governed tool invocation.
2.2 docs/walkthrough-matrix.md

Purpose: Catalogue guided, multi-stage demonstrations combining several capabilities.

A walkthrough should answer:

How do I build and understand a complete working composition?

Walkthroughs SHALL include:

A realistic problem.
Design decisions.
Incremental construction.
Multiple Chord stages.
Execution and inspection.
Troubleshooting.
Expected outcomes.
Extensions.
Candidate walkthroughs
Building a governed System Probe composition.
Parallel system checks with QUORUM.
Passing tool outputs between stages.
Collecting and selecting parallel results.
Building a memory-backed workflow.
Building a multi-persona assessment, once realised.
2.3 docs/tutorials-matrix.md

Purpose: Catalogue structured learning journeys for developers.

A tutorial should answer:

How do I learn to design, implement, test and extend this class of Chorais application?

Tutorials SHALL contain:

Learning objectives.
Prerequisites.
Conceptual explanation.
Problem scenario.
Design approach.
Step-by-step implementation.
Execution.
Validation.
Troubleshooting.
Further development.

Tutorials may consume multiple examples and walkthroughs.

3. Designator Identity

Every matrix entry SHALL have a stable identifier.

Proposed conventions
Matrix	Identifier pattern
Examples	DOC-EX-001
Walkthroughs	DOC-WT-001
Tutorials	DOC-TUT-001

The Executor SHALL verify these conventions against existing documentation identifiers before adopting them.

Identifiers SHALL remain stable after assignment.

An existing designator must not be renumbered merely because documentation order changes.

4. Mandatory Designator Fields

Each matrix SHALL contain the following information.

Field	Requirement
ID	Stable designator
Title	Developer-facing content title
Type	Example, walkthrough or tutorial
Scenario	Problem or task addressed
Audience	Intended developer experience level
Learning objective	What the reader should achieve
Capabilities	Chord/Chorais concepts exercised
Origin	Programme, tranche and workstream
Realisation	R1–R5 evidence level
Dependencies	Required capabilities and tools
Fixture references	Relevant .chord files
Runtime evidence	Relevant conformance tests
Expected outcome	Observable successful behaviour
Negative cases	Expected failures and diagnostics
Generation status	Planned, ready, generated, validated or published
Destination	Intended documentation location
Review owner	Responsible future commissioning body
Authority reference	Relevant accepted instrument

These fields SHALL be retained even when some values are initially unknown.

Unknown information must be explicitly marked rather than fabricated.

5. Generation Readiness

Each designator SHALL receive a generation-readiness classification.

Status	Meaning
DESIGNATED	Content need identified
EVIDENCE-PENDING	Required implementation evidence incomplete
READY-FOR-GENERATION	Inputs sufficient for documentation production
GENERATED	Draft content produced
VALIDATED	Technical and instructional checks passed
PUBLISHED	Released through the authorised documentation process

These are documentation workflow labels, not new Fugue programme states.

Mandatory distinction

A designator may be created at R1.

However, it SHALL NOT be classified READY-FOR-GENERATION as an executable end-user tutorial unless its required capabilities have sufficient implementation evidence.

R5 is the preferred level for complete operational walkthroughs.

Lower levels may support clearly labelled conceptual or design-oriented content.

6. Additive Recording Rule

Every future workstream, tranche or programme SHALL consider whether its accepted deliverables require new documentation designators.

The Executor SHALL:

Inspect the existing matrices.
Identify relevant existing entries.
Update existing entries where the same capability is already represented.
Add new entries for genuinely new documentation requirements.
Preserve existing identifiers.
Record the originating commission.
Record the current realisation level.
Link executable evidence.
Preserve deferred content requirements.

No existing designator may be silently removed, replaced or renumbered.

Corrections SHALL be attributable.

7. Future docs-examples Skill Contract

The matrices SHALL be structured so that a future documentation skill can consume them without interpreting Fugue governance history.

The intended future skill SHALL be able to:

Select a designator.
Identify its content type.
Retrieve the relevant capability requirements.
Locate Chord fixtures.
Locate execution evidence.
Determine prerequisites.
Generate the appropriate documentation structure.
Produce complete examples.
Include expected outputs.
Include negative-path guidance.
Validate technical claims.
Report missing evidence.
Return generated documentation for review.
Important restriction

The future skill SHALL NOT infer implementation completion from a designator's existence.

It must consume the recorded realisation level and supporting evidence.

This section specifies a future capability requirement. It does not assert that the skill currently exists.

8. Matrix-Specific Requirements
8.1 Examples Matrix

Every example designator SHALL specify:

One principal language or runtime capability.
Minimal Chord source requirements.
Required provider or plugin.
Expected output.
Relevant conformance test.
Failure example, where useful.
Suitable destination filename.
Acceptance

A generated executable example must pass the applicable Chord sanity and runtime tests.

8.2 Walkthrough Matrix

Every walkthrough designator SHALL specify:

Problem scenario.
Initial state.
Desired final state.
Required examples.
Ordered implementation stages.
Intermediate verification points.
Final execution evidence.
Troubleshooting scenarios.
Suggested extensions.
Acceptance

A generated walkthrough must be reproducible from its stated prerequisites.

8.3 Tutorials Matrix

Every tutorial designator SHALL specify:

Audience.
Prior knowledge.
Learning objectives.
Concept progression.
Required examples and walkthroughs.
Exercises.
Verification questions.
Common mistakes.
Completion criteria.
Suggested next tutorial.
Acceptance

A generated tutorial must demonstrate a coherent learning progression rather than merely concatenate examples.

9. Initial Coverage Population

The Executor SHALL create initial designators covering the accepted Chorais MVP work completed through WS3-B.

WS-1: Execution Foundations
Basic Chord composition.
Canonical plugin execution.
System Probe.
Provider identity and arguments.
Governance refusal.
Provenance and replay.
WS-4: Parallelism and Coordination
Sequential versus parallel execution.
ALL, FIRST and ANY.
QUORUM.
NAMED wait.
Aggregate strategy.
Timeouts.
Empty-scope refusal.
Participant attribution.
WS3-A: Reference Resolution
Composition inputs.
Qualified references.
Stage-output consumption.
Missing-reference diagnostics.
Literal preservation.
Binding governance.
WS3-B: Join Results
Participant-qualified results.
ANY winner.
QUORUM-selected results.
Join-to-tool hand-off.
Failed and late-result exclusion.
Stage identity mapping.
Future placeholders

The matrices SHALL also include clearly marked designators for:

WS3-C interpolators.
WS3-D memory.
WS-5 persona execution.
WS-6 cluster cognition.
MCP integration.
Lattice knowledge and understanding.

These placeholders SHALL remain EVIDENCE-PENDING until their capabilities are accepted.

10. Documentation Destination Rules

The matrices SHALL live at:

docs/examples-matrix.md
docs/walkthrough-matrix.md
docs/tutorials-matrix.md


Generated documentation SHALL use the existing documentation structure where appropriate.

The proposed future tutorial destination remains:

docs/examples/tutorials/

The Executor SHALL not reorganise existing documentation directories under this addendum.

The matrices are catalogues and generation instructions.

They are not themselves generated examples, walkthroughs or tutorials.

11. Validation and Traceability

Every designator SHALL have an evidence chain:

Designator → Capability → Authority acceptance → Chord fixture → Runtime test → Documentation output

Where a link is unavailable, the entry SHALL identify the missing dependency.

Required checks
No designator claims an unsupported capability.
Every executable example references valid Chord syntax.
Runtime claims have test evidence.
Deferred capabilities remain visibly deferred.
Related examples and walkthroughs are cross-referenced.
Tutorial prerequisites are explicit.
Documentation ownership is recorded.
Existing Fugue future-concern identifiers are preserved.
12. Future-Concern Relationship

The three matrices SHALL be recorded as deliverables supporting:

ECOS-J-DEVELOPER-DOCUMENTATION-01

The documentation future concern remains ESSENTIAL.

The matrices SHALL not replace the authoritative .fugue/future/ record.

The Executor SHALL record:

The future-concern identifier.
Its owning programme.
The matrix locations.
The current designator population.
The intended future docs-examples skill dependency.
The reconsideration trigger.
The documentation acceptance requirements.

No ECOS-J implementation authority is granted.

13. Required Deliverables

DM-D1: Existing Documentation and Identifier Inventory.

DM-D2: docs/examples-matrix.md.

DM-D3: docs/walkthrough-matrix.md.

DM-D4: docs/tutorials-matrix.md.

DM-D5: Initial WS-1, WS-4 and WS3-A/B Designator Population.

DM-D6: Future Workstream Placeholder Population.

DM-D7: Matrix Cross-Reference and Dependency Report.

DM-D8: Fugue Future-Concern Alignment Record.

DM-D9: Future docs-examples Skill Consumption Specification.

DM-D10: Authority Completion Recommendation.

14. Acceptance Criteria

DM-AC-01: All three matrix files exist at the specified locations.

DM-AC-02: Existing documentation conventions have been inspected.

DM-AC-03: Stable designator identifiers are established.

DM-AC-04: All mandatory fields are represented.

DM-AC-05: Accepted capabilities through WS3-B are covered.

DM-AC-06: Future capabilities are explicitly marked EVIDENCE-PENDING.

DM-AC-07: Every executable designator links to relevant fixtures and tests.

DM-AC-08: No unsupported R5 claim is made.

DM-AC-09: Examples, walkthroughs and tutorials remain distinct content types.

DM-AC-10: Cross-matrix dependencies are explicit.

DM-AC-11: The matrices are suitable for future skill consumption.

DM-AC-12: No existing documentation is overwritten or reorganised.

DM-AC-13: The ECOS-J future-concern relationship is recorded.

DM-AC-14: Additive updates preserve existing identifiers.

DM-AC-15: No documentation-generation skill is implemented.

DM-AC-16: No full tutorial production is falsely claimed.

15. Standing Contribution Requirement

The Authority establishes the following requirement for subsequent Chorais MVP workstreams:

Every workstream, tranche or programme that introduces, realises or materially changes developer-facing Chord or Chorais capabilities SHALL assess and update the documentation designator matrices as part of its acceptance and closure evidence.

This SHALL apply to:

WS3-C.
WS3-D.
WS-5.
WS-6.
Subsequent ECOS-G/H/I/J work.
Relevant GOV, DX and RC successor concerns where applicable.

The requirement is additive.

It does not transfer implementation ownership or reopen closed programmes.

16. Explicit Exclusions

This addendum does not authorise:

Building the docs-examples skill.
Generating complete tutorials.
Publishing documentation.
Changing Chord grammar.
Modifying runtime behaviour.
Changing System Probe.
Opening ECOS-J.
Reopening closed workstreams.
Modifying XM8.
Closing unrelated future concerns.
Remote Git push.
17. Final Authority Direction

The Authority directs Zed to establish the three documentation matrices as permanent, additive planning instruments.

The matrices SHALL allow documentation requirements to be captured when capabilities are designed or realised, rather than reconstructed later.

Their purpose is to make future documentation production:

Repeatable.
Evidence-backed.
Developer-focused.
Incremental.
Traceable.
Suitable for automation through a future skill.

The intended terminal state is:

DOCUMENTATION DESIGNATOR MATRICES ESTABLISHED.

INITIAL MVP COVERAGE POPULATED.

FUTURE SKILL CONSUMPTION CONTRACT RECORDED.

ECOS-J DOCUMENTATION CONCERN PRESERVED AS ESSENTIAL.

Sign-off

Authority: figurativelycthulhu
Addendum: DOC-MATRIX-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01
Classification: ADDITIVE DOCUMENTATION-PLANNING AUTHORITY
Deliverables: THREE DOCUMENTATION MATRICES
Future skill: docs-examples (NOT YET IMPLEMENTED)
Documentation production: NOT AUTHORISED
ECOS-J ownership: PRESERVED

End of Addendum.

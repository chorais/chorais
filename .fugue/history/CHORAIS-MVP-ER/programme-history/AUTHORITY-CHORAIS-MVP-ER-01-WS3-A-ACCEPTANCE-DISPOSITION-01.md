# AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-ACCEPTANCE-DISPOSITION-01

*Recorded verbatim from Authority transmittal. Historical evidence; not retrospectively rewritten.*

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-ACCEPTANCE-DISPOSITION-01
Authority Disposition: WS3-A Implementation Acceptance, Fixture Completion and Successor Routing

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-A, Binding and Reference Resolution
Classification: Authority implementation acceptance and conditional completion disposition
Status: DRAFT FOR ISSUE

1. Purpose

The Authority considers the completed WS3-A implementation and its D1–D12 evidence package.

The Authority determines:

Implementation acceptance.
C-8a closure eligibility.
Outstanding fixture requirements.
Residual-concern ownership.
Preservation obligations.
Readiness for WS3-B commissioning.

2. Implementation Acceptance

The Authority ACCEPTS WS3-A IMPLEMENTATION WITH RESIDUAL CONCERNS.

The accepted Executor evidence records:

31 WS3-A conformance tests passing.
Four System Probe subprocess-proven scenarios.
10,293 unit tests passing.
12 skipped.
Zero unit-test failures.
106/106 Chord sanity fixtures passing.
Twelve XM8 drift entries individually reconciled.
No unexplained XM8 drift.
No grammar, parser, Chord AST or EffectiveIR changes.

The Authority recognises that WS3-A has established actual runtime reference consumption within its authorised scope.

3. C-8a Determination

The Authority accepts that WS3-A has implemented the required reference-resolution pathway.

The following behaviours are accepted:

Qualified reference resolution.
Explicit failure for unknown or unavailable references.
Existing binding precedence.
Typed value carriage within the accepted contract.
Binding provenance.
Existing governance consumption.
Refusal before dependent execution.
System Probe end-to-end consumption.

C-8a: IMPLEMENTATION ACCEPTED, FINAL CLOSURE CONDITIONAL.

The outstanding condition is completion of the canonical Chord fixture corpus required by §4.

No wider interpolation, join-result or memory realisation is implied.

4. Mandatory Fixture Completion

The Authority directs Zed to correct RC-WS3A-5 before final WS3-A completion.

4.1 Location

Fixtures SHALL be created or reused under the established runtime fixture hierarchy:

tests/fixtures/runtime/

The Executor SHALL inspect existing directories and naming conventions before selecting exact paths.

4.2 Required positive fixtures

At minimum, provide the following semantic coverage.

ID	Fixture purpose	Required authored behaviour
FA-01	Composition input	inputs. reference supplied to a tool
FA-02	Stage output	stages. reference consumed by a later stage
FA-03	System Probe input	Authored value passed to greet
FA-04	Chained execution	system_name output passed to greet
FA-05	Typed reference	Structured or typed argument carriage
FA-06	Literal preservation	Ordinary literal remains unchanged
FA-07	Governance metadata	Existing binding-root governance declaration
FA-08	Error reference	Valid error. reference in its authorised context

Fixtures MAY combine several requirements where doing so improves clarity.

Every fixture SHALL use currently accepted Chord syntax.

4.3 Negative conformance

The Executor SHALL provide or identify tests for:

Unknown reference root.
Missing reference path.
Prohibited binding access.
Missing governance context.
Reserved internal key access.
Reference failure before tool execution.

Runtime-negative examples SHALL NOT be incorrectly marked as parser-negative fixtures.

4.4 Acceptance tests

FA-AC-01: Every positive fixture parses.

FA-AC-02: Every positive fixture lowers successfully.

FA-AC-03: Authored reference paths survive lowering.

FA-AC-04: Every fixture is discovered by chord-sanity-all.

FA-AC-05: No intended fixture is silently skipped.

FA-AC-06: Runtime-negative scenarios have corresponding executable tests.

FA-AC-07: System Probe execution evidence remains linked.

FA-AC-08: No grammar or parser change occurs.

FA-AC-09: Existing fixture corpus remains green.

FA-AC-10: No accepted fixture is rewritten merely to obtain passing tests.

4.5 Mandatory commands

Run:

chord-sanity-all


And verify equivalence with:

.venv/bin/python scripts/chord_sanity tests


If the repository's accepted executable path differs, use the recorded canonical invocation and explain the difference.

4.6 Scope

This corrective activity authorises:

Additive .chord fixtures.
Additive conformance tests.
Fixture manifests.
Evidence records.

It does not authorise production runtime changes.

5. Residual Concerns
RC-WS3A-1: Stage Identity Ergonomics

Status: OPEN.

The current author-facing stages. root exposes plan identifiers such as stage_X.

Destination: WS3-B, with subsequent declared-binding ergonomics considered separately.

Required outcome: A stable, understandable mapping between Chord-authored stage identity and runtime result identity.

RC-WS3A-2: Binding-Root Permission Authoring

Status: OPEN.

The runtime governance mechanism exists, but the authoring contract for binding_root_permissions remains undefined.

Destination: MVP-GOV1-01, under Chorais MVP governance ownership.

Required outcome: An accepted authoring and enforcement contract without creating a competing governance mechanism.

RC-WS3A-5: Missing Chord Fixtures

Status: OPEN, IMMEDIATE CORRECTIVE GATE.

Destination: WS3-A fixture completion.

Closure: FA-AC-01..10 satisfied.

6. XM8 Preservation

The Authority accepts the interim ledger as evidence of authorised drift.

The twelve existing pinned-surface discrepancies remain subject to the post-WS-3 consolidated re-freeze.

The Executor SHALL:

Preserve exact path-and-digest attribution.
Add ledger rows before any newly authorised protected-file modification.
Keep lockdown validation active.
Preserve the manifest unchanged.
Stop on unexplained drift.

This disposition does not authorise re-freeze execution.

7. WS3-A Completion Conditions

WS3-A may be recommended for final completion when:

FA-01..FA-08 are represented by accepted fixtures.
FA-AC-01..10 pass.
RC-WS3A-5 is eligible for closure.
RC-WS3A-1 and RC-WS3A-2 have recorded destinations.
C-8a acceptance evidence remains green.
No unauthorised implementation occurs.

The Executor SHALL return a short fixture-completion report.

8. WS3-B Sequencing

The Authority confirms that WS3-B is the next implementation stage.

Its commissioning SHALL consume the accepted WS3-A binding contract.

WS3-B SHALL NOT introduce another reference resolver or value-identity model.

9. Final Determination

WS3-A IMPLEMENTATION: ACCEPTED WITH RESIDUAL CONCERNS.

C-8a: IMPLEMENTATION ACCEPTED, CLOSURE CONDITIONAL.

RC-WS3A-5: IMMEDIATE FIXTURE GATE.

RC-WS3A-1: ROUTED TO WS3-B.

RC-WS3A-2: ROUTED TO MVP-GOV1-01.

XM8: CONSOLIDATED RE-FREEZE DEFERRED.

WS3-B: SEPARATE COMMISSION REQUIRED.

WS-5: NOT OPENED.

Authority: figurativelycthulhu

End of Authority Disposition.

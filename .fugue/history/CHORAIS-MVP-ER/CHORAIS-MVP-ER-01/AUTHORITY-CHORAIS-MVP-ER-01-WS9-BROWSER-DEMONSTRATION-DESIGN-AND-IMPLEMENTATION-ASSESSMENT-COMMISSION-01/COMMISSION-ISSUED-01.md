# Instrument C: WS-9 Browser Demonstration Design and Assessment Commission

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-DESIGN-AND-IMPLEMENTATION-ASSESSMENT-COMMISSION-01

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9, Browser Demonstration and Integration
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Status: ISSUED
Disposition: AUTHORISE DESIGN, CURRENT-STATE ANALYSIS AND BOUNDED IMPLEMENTATION PROPOSAL / NO PRODUCT IMPLEMENTATION RELEASE

C1. Purpose

Determine the smallest coherent implementation necessary to bring the existing Presence application to a demonstrable Chorais MVP standard.

The assessment shall establish:

What Presence already provides.
Which accepted MVP capabilities are already accessible through Presence.
Which capabilities are implemented in the backend but not exposed.
Which essential demonstration requirements remain missing.
Whether one additive Presence route is sufficient.
The smallest implementation and acceptance-test scope.

The assessment must prefer reuse over new architecture.

No substantial new frontend is presumed necessary.

C2. Governing WS-9 requirement

WS-9 is an essential MVP workstream.

Its purpose is to demonstrate the accepted MVP capabilities through a browser-accessible experience.

The governing programme requires:

Browser-based presentation.
End-to-end execution.
Demonstrable MVP acceptance behaviour.

The earlier assessment identified the existing Presence personas route as implementing the core MVP loop, while noting missing Chord-file execution and live progress visibility.

Those findings must be verified against the current implementation rather than inherited without inspection.

C3. Current Presence capability assessment

Zed shall inspect the existing Presence application and its integration surfaces.

C3-A: Application and route inventory

Identify:

Existing Presence routes.
Existing personas interfaces.
Existing execution entry points.
Current API endpoints.
Existing browser-side state management.
Execution result presentation.
Error presentation.
Authentication and governance boundaries.
Existing tests and demonstration fixtures.

Record what is implemented, partially implemented or absent.

C3-B: Chord execution

Determine whether Presence can currently:

Accept or select an existing Chord file.
Submit it through the accepted execution path.
Resolve declared personas and clusters.
Execute the file without a fake runtime.
Present the resulting execution outcome.

If this is not available, identify the minimum integration required.

Do not introduce a second Chord parser or execution engine.

C3-C: Execution progress

Assess the existing runtime's progress and event capabilities.

Determine whether Presence can expose:

Execution started.
Current stage.
Stage completed.
Stage failed.
Execution completed.
Execution failed.
Governance refusal.

Distinguish existing runtime events from functionality requiring new instrumentation.

Do not assume that live streaming requires WebSockets or another new transport.

Prefer an existing supported transport where sufficient.

C3-D: Governance and evidence

Assess whether the browser can demonstrate:

Admission success.
Governance refusal.
Canonical typed failures.
Persona and cluster attribution.
Execution provenance.
Accepted output.
Replay or recorded-evidence availability where supported.

The browser must not invent execution evidence or substitute a simplified error taxonomy.

C3-E: User experience

Determine whether a minimal demonstration can provide:

A clear execution entry point.
A known-good example.
A visible execution lifecycle.
Readable results.
Understandable failures.
A concise evidence/provenance view.

The objective is demonstrability, not a production-grade authoring environment.

C4. Required design alternatives

Zed shall compare at least three approaches.

Option A: Extend the existing Presence personas route

Reuse the current route and add the minimum missing execution and progress capabilities.

Option B: Add one dedicated MVP demonstration route

Create one additive Presence route using existing components and backend contracts.

Option C: Minimal standalone demonstration surface

Use a separate demonstration entry point only if the existing Presence structure cannot support the required capabilities without disproportionate changes.

Preferred direction

Option B is the initial architectural preference, consistent with the earlier MVP assessment.

However, Zed must select the smallest option supported by current implementation evidence.

A new frontend or execution engine is not authorised by this assessment.

C5. Required implementation proposal

The assessment shall produce a bounded WS-9 implementation commission proposal.

It must identify:

Field	Requirement
Entry route	Exact proposed Presence route
Backend integration	Existing execution API or service
Chord input	File selection or submission mechanism
Progress	Existing event/polling mechanism
Results	Accepted output presentation
Errors	Canonical error and refusal rendering
Provenance	Existing evidence contract
Files	Expected implementation footprint
Tests	Required golden, dark and browser integration tests
Risk	Protected surfaces and regression exposure
Effort	Evidence-based implementation estimate
Exclusions	Functionality deliberately outside WS-9

The previous estimate of approximately 1–2 days is a planning hypothesis, not an accepted delivery commitment.

Zed shall validate it.

C6. WS-9 Design Acceptance Criteria
Gate	Requirement
AC-01	Current Presence application and route inventory verified
AC-02	Existing backend execution capabilities mapped
AC-03	Chord-file execution gap precisely established
AC-04	Progress and lifecycle presentation gap established
AC-05	Governance refusal and canonical error rendering assessed
AC-06	Provenance and execution evidence presentation assessed
AC-07	Existing persona and cluster demonstration capabilities assessed
AC-08	Three implementation approaches compared
AC-09	Minimal recommended design selected with evidence
AC-10	Bounded implementation footprint and dependencies established
AC-11	Golden, dark and browser integration acceptance tests specified
AC-12	Protected surfaces and existing runtime contracts preserved
AC-13	No product implementation or unauthorised frontend expansion
AC-14	Complete design return and Authority STOP

All fourteen gates require evidence.

C7. Proposed WS-9 Implementation Test Matrix

This matrix is a design deliverable. Tests are not required to pass during the assessment.

ID	Type	Required behaviour
G01	Golden	Browser opens the MVP demonstration route
G02	Golden	Known-good Chord file can be selected
G03	Golden	Chord execution uses the accepted backend
G04	Golden	Declared persona executes successfully
G05	Golden	Declared cluster executes successfully
G06	Golden	Completed execution presents accepted output
G07	Golden	Provenance and execution identity are visible
D01	Dark	Invalid Chord file produces a canonical failure
D02	Dark	Missing persona or cluster fails explicitly
D03	Dark	Governance refusal is clearly presented
D04	Dark	Backend execution failure is not disguised as success
D05	Dark	Unsupported capability is not silently simulated
P01	Progress	Execution-start state is visible
P02	Progress	Stage progress is visible
P03	Progress	Completion state is visible
P04	Progress	Failure state is visible
I01	Integration	Real browser-to-backend-to-runtime execution
I02	Integration	No fake execution engine or substituted result
I03	Integration	Governance and provenance survive the browser boundary
I04	Integration	Existing runtime and WS-7 contracts remain unchanged
R01	Regression	Existing Presence personas route remains functional
R02	Regression	Existing Scena and Chord execution tests remain green
R03	Regression	Frozen API and protected-surface checks pass
R04	Regression	No unexplained regression or unauthorised changes

Proposed minimum: 24 cases.

The implementation commission may refine this matrix based on the accepted design findings.

C8. Deliverables
Deliverable	Required content
WS9-D1	Current Presence route, component and API inventory
WS9-D2	Existing MVP capability-to-browser coverage matrix
WS9-D3	Chord execution, progress, governance and evidence gap analysis
WS9-D4	Three-option design comparison
WS9-D5	Recommended architecture and bounded implementation footprint
WS9-D6	Proposed implementation acceptance criteria and test matrix
WS9-D7	Draft implementation commission, marked NOT ISSUED
WS9-D8	Evidence report, preservation verification and Fugue recording
C9. Execution boundaries

Zed may:

Inspect Presence and backend source.
Trace existing execution APIs.
Inspect current frontend components.
Execute bounded existing tests.
Build read-only dependency and route maps.
Produce design documents.
Prepare a draft implementation commission.
Record the assessment under Fugue.

Zed may not:

Implement the new route.
Modify production frontend or backend code.
Add new runtime APIs.
Change Chord grammar.
Introduce new event transports.
Modify governance or replay contracts.
Activate CLE.
Open ECOS-G.
Begin desirable MVP implementation.
Close WS-9 or MVP-ER-01.

C10. Preservation and recording

Preserve:

XM8 LOCKED / 405 members / digest 43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b.
Parser pins 8602cb31, ab94d675, f1bf628f.
Reserved-word pin: 118.
Existing M7 pins.
x140/x141 frozen API contracts.
All thirteen standing pauses, including Pause #12.
FCQR R-31/R-32 standing dispositions.
WS6-C/D semantics.
WS-7 canonical errors, provenance, journal and replay.
WS-4 ParallelCoordinator contracts.
CLE CHORD-LANGUAGE-EXTENSIONS: OPEN / DESIGNED / RATIFIED / NOT STARTED.

Recording requirements:

Record this issued assessment commission verbatim.
Record WS-9 as ESSENTIAL / DESIGN ASSESSMENT RELEASED.
Preserve historical programme records.
Use explicit per-path Git staging.
Preserve pre-existing untracked scratch.
Commit locally only.
Perform no remote push.
Return WS9-D1 through D8.
STOP at Authority review.

Signed: figurativelycthulhu

---

Recorded verbatim by Zed (FM-M7 Fugue-Fast) on 2026-12-22. Recording commit to follow; local commit only, no remote push.

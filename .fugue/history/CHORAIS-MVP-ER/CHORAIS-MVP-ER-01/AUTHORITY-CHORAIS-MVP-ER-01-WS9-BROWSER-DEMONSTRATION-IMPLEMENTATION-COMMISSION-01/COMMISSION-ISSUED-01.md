# Instrument C: WS-9 Bounded Implementation Commission

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9, Browser Demonstration and Integration
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Status: ISSUED
Disposition: AUTHORISE BOUNDED WS-9 IMPLEMENTATION / NO FURTHER ROUTINE RELEASE REQUIRED / STOP AT MILESTONE RETURN

## C1. Authority release

The Authority hereby authorises WS-9 implementation under the accepted Option B architecture.

Zed may proceed directly from entry verification through implementation and testing without another routine Authority ruling.

The governing instruments are:

WS-9 Design Assessment Final Acceptance.
WS-9 Browser Testing and Evidence Direction.
WS-9 Presence–Sutarti Integration Boundary Addendum.
This implementation commission.

The previous WS9-D7 draft remains historical design evidence and is superseded as an implementation-authority source by this issued commission.

## C2. Entry conditions

Before product edits, verify:

Current HEAD and branch.
Design acceptance recording.
WS9-D1 through D8.
Existing Presence route and API contracts.
Sutarti execution and permission mappings.
Chorais execution entry points.
Protected-surface membership.
Pre-existing scratch.
Baseline test populations.

If a material conflict exists, STOP.

Otherwise proceed.

## C3. Implementation scope

### C3-A: Presence demonstration route

Implement:

presence/src/routes/demo/+page.svelte

The route shall provide:

Known-good Chord fixture selection.
Execution submission.
Persona/cluster demonstration.
Execution-level progress.
Completed output.
Post-hoc stage timeline.
Canonical error and governance refusal presentation.
Execution identity and provenance links.

Reuse existing Presence authentication, CSRF, API and live-client facilities.

### C3-B: Sutarti adaptations

Implement A-1 and A-2 exactly as authorised in Instrument A.

Both must be additive and governed.

### C3-C: Chorais core

No Chorais core changes are authorised.

The existing Chord bootstrap and cognitive execution paths remain authoritative.

### C3-D: Browser test enablement

Implement the bounded Playwright enablement authorised by Instrument B.

No general frontend test-framework redesign is authorised.

## C4. Execution sequence

| Stage | Activity | Checkpoint |
| --- | --- | --- |
| WS9-M1 | Sutarti A-1/A-2 and backend tests | Record backend acceptance evidence |
| WS9-M2 | Presence /demo route and components | Verify bounded footprint |
| WS9-M3 | Live progress, result, refusal and provenance rendering | Execute browser tests |
| WS9-M4 | Regression, preservation and milestone return | STOP at Authority review |

These are internal implementation stages, not independently released workstreams.

## C5. Acceptance criteria

All seven criteria from WS9-D6 remain binding:

| Gate | Requirement |
| --- | --- |
| AC-WS9-1 | Known-good Chord fixture executes end to end and renders RuntimeResult |
| AC-WS9-2 | Cluster execution renders accepted results and attribution |
| AC-WS9-3 | Governance refusal and canonical typed failures are demonstrable |
| AC-WS9-4 | Execution-level live progress uses existing transport |
| AC-WS9-5 | Execution evidence and provenance are presented truthfully |
| AC-WS9-6 | Presence/Sutarti/Chorais boundaries and protected surfaces preserved |
| AC-WS9-7 | Required regression and browser tests pass |

The refined 24-case WS9-D6 matrix is mandatory:

G01–G07.
D01–D05.
P01–P04.
I01–I04.
R01–R04.

The six addendum test specifications, ADD-AC-01-TEST through ADD-AC-06-TEST, are also mandatory.

Instrument B's BT-01 through BT-12 browser tests supplement these requirements.

## C6. Explicit exclusions

This commission does not authorise:

Live stage-level streaming.
New event transports.
Accepted-output journal HTTP endpoints.
Replay HTTP endpoints.
File uploads or arbitrary Chord paths.
New Chord fixtures.
New grammar or parser behaviour.
New governance or error taxonomy.
A second execution engine.
An alternative admission pathway.
A separate Sutarti feature workstream.
CLE activation.
ECOS activation.
WS-8/WS-10/WS-11 implementation.
WS-9 closure.
MVP programme closure.

## C7. Protected-surface preservation

Preserve:

XM8 LOCKED, 405 members, digest 43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b.
Parser pins 8602cb31, ab94d675, f1bf628f.
Reserved-word pin 118.
Existing M7 pins.
x140/x141 frozen API contracts.
All thirteen standing pauses, including Pause #12.
FCQR R-31/R-32 standing dispositions.
WS6-C/D accepted semantics.
WS-7 canonical errors, attribution, journal and replay.
WS-4 ParallelCoordinator.
Existing /personas implementation.

No protected-surface mutation is authorised by implication.

## C8. Required deliverables

| Deliverable | Content |
| --- | --- |
| WS9-IMPL-D1 | Entry baseline and implementation impact ledger |
| WS9-IMPL-D2 | Sutarti A-1/A-2 implementation and backend evidence |
| WS9-IMPL-D3 | Presence route and component implementation evidence |
| WS9-IMPL-D4 | Browser test results and demonstration evidence |
| WS9-IMPL-D5 | Complete 24-case and addendum test-matrix disposition |
| WS9-IMPL-D6 | Regression and protected-surface ledger |
| WS9-IMPL-D7 | AC-WS9-1..7 acceptance report and outstanding qualifications |
| WS9-IMPL-D8 | Fugue recording, commits, scratch preservation and STOP evidence |

## C9. STOP conditions

Zed must STOP if:

A protected surface requires unauthorised modification.
Sutarti A-1/A-2 cannot remain additive.
Existing admission or CSRF protections would be weakened.
A new runtime engine or transport becomes necessary.
A material regression cannot be attributed.
The implementation requires functionality explicitly excluded in §C6.
Browser acceptance cannot be executed because of unresolved runner or environment constraints.
The real execution path cannot be demonstrated without substituting a fake engine.

Routine implementation decisions within the authorised scope do not require additional Authority approval.

## C10. Recording and return

Zed shall:

Record Instruments A, B and C verbatim.
Record WS-9 as IMPLEMENTATION RELEASED / IN EXECUTION.
Preserve previous drafts and assessment evidence.
Execute WS9-M1 through M4.
Produce WS9-IMPL-D1 through D8.
Record all acceptance and test dispositions.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at Authority review.

## Final Authority Disposition

WS-9 DESIGN: ACCEPTED GREEN.

OPTION B: RATIFIED.

SUTARTI A-1/A-2: AUTHORISED.

BROWSER TEST ENABLEMENT: AUTHORISED AND REQUIRED.

WS-9 IMPLEMENTATION: ISSUED / RELEASED.

WS-9 CLOSURE: RESERVED.

MVP-ER-01 CLOSURE: RESERVED.

Zed may now implement the final essential MVP demonstration workstream without another routine Authority release decision.

Signed: figurativelycthulhu

# Instrument A: WS-9 Design Assessment Acceptance

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS9-DESIGN-ASSESSMENT-FINAL-ACCEPTANCE-01

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9, Browser Demonstration and Integration
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Status: ISSUED
Disposition: GREEN / ACCEPT DESIGN / RATIFY OPTION B / AUTHORISE BOUNDED IMPLEMENTATION

## A1. Assessment acceptance

The Authority accepts the completed design assessment and binding Presence–Sutarti integration addendum.

Acceptance covers:

WS9-D1 through D8.
AC-01 through AC-14: 14/14 GREEN.
ADD-AC-01 through ADD-AC-06: 6/6 GREEN.
The verified Presence → Sutarti → Chorais execution path.
The identified Chord-file execution and presentation gaps.
The existing execution-level live-event transport.
The existing post-hoc stage trace.
The canonical-error and governance-refusal carriage findings.
The existing provenance and evidence endpoints.
The protected-surface preservation evidence.

Design assessment: ACCEPTED GREEN.

## A2. Architectural determination

The Authority RATIFIES OPTION B:

One additive dedicated Presence MVP demonstration route.

The accepted architecture is:

Presence /demo → Sutarti API → Chorais Core → Sutarti → Presence

The existing /personas route remains unchanged.

No standalone frontend, second execution engine or alternative admission pathway is authorised.

## A3. Sutarti adaptation determination

The Authority explicitly authorises the following two bounded adaptations under the WS-9 implementation commission.

### A-1: Fixture discovery

An additive, read-only, permission-mapped endpoint enumerating approved demonstration Chord fixtures.

Requirements:

Server-side allow-list.
No arbitrary client-supplied filesystem paths.
Existing path validation preserved.
No file upload.
No change to execution admission.

### A-2: Canonical-error carriage

An additive canonical_error field on Chord execution failures, projected from existing typed_error_payload where available.

Requirements:

Existing status and error fields preserved.
No new error taxonomy.
No invented canonical fields.
Non-typed exceptions retain the existing string fallback.
Governance refusal remains distinguishable from ordinary failure when supported by the existing evidence.

Both adaptations are authorised as part of WS-9, not as an independent Sutarti feature-development programme.

## A4. Effort and scope

The accepted planning estimate is approximately 2–3 days, not a delivery guarantee.

The expected footprint is:

Approximately six additive Presence files.
One navigation addition.
Two bounded Sutarti adaptations.
Approximately three new test files.
Zero Chorais core modifications.
Zero new fixtures.

Any necessary expansion beyond this footprint must be justified against the issued commission's STOP conditions.

## A5. Programme preservation

WS-9 remains ESSENTIAL.

Its implementation is the outstanding essential MVP requirement.

The following remain unchanged:

WS-1 through WS-7 and WS-LE: CLOSED.
WS-8, WS-10 and WS-11: Deferred or separately routed.
CLE: OPEN / DESIGNED / RATIFIED / NOT STARTED.
ECOS-F:17: Paused pending MVP disposition.
ECOS-G: Not opened.
MVP-ER-01: OPEN.

Signed: figurativelycthulhu

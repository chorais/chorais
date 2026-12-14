# AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01

Recorded verbatim from the Authority instrument of 14 December 2026. Append-only programme-history record; no alteration to prior accepted evidence.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01
Authority Disposition: XM8 Preservation Deferral, Blocker Resolution and WS-3 Transition

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Authority disposition, bounded corrective authorisation and workstream transition
Status: DRAFT FOR AUTHORITY ISSUE
Date: 14 December 2026

1. Purpose

The Authority considers the completed:

AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01

Including D1–D7 and the recommendations concerning:

Validation-layer fixture discrepancies.
Golden artefact fingerprint drift.
The suspended six-entry XM8 re-freeze.
The intended transition to WS-3.

The Authority determines that XM8 re-freeze execution should be intentionally deferred until the completion of WS-3, while retaining full digest accountability and existing preservation protections.

This disposition does not close RC-FCP-1A or open WS-3 implementation.

2. Evidence Acceptance

The Authority ACCEPTS D1–D7 of the XM8 Blocker Evidence Commission.

The Authority accepts the following findings:

E-1: Validation-layer discrepancy

The discrepancy originates from the previously authorised re-authoring of the golden error fixtures.

The underlying parser, IR and runtime validation mechanisms do not require correction.

E-2: Historical fixture integrity

The historical fixtures, their companion expectations and their original validation behaviour formed a consistent earlier baseline.

E-3: Fingerprint drift

The three identified golden fingerprints are stale relative to independently validated current artefacts.

E-4: Preservation separation

The outstanding preservation population contains separately attributable changes arising from:

Aggregate-strategy realisation and C-7a.
Fixture re-authoring.
Companion expectation correction.
Earlier authorised fingerprint-producing changes.

These populations SHALL remain independently traceable.

3. Validation-Layer Correction

The Authority ADOPTS D3 OPTION C: ADDITIVE SPLIT.

The following bounded corrective work is authorised.

C1: IR companion re-baseline

Update the relevant IR-error companion JSON to reflect the verified current IR-layer failure.

C2: Validation companion re-baseline

Update the relevant validation-error companion JSON to reflect its verified current validation-layer contract.

C3: Preserve Scena validation coverage

Add:

tests/golden/errors/scena_validation_error.chord

Using the historically verified reserved-name fixture, subject to its exact accepted source evidence.

C4: Dark-pipeline test alignment

Repoint the applicable dark-pipeline case to the new Scena validation fixture.

An additional IR-layer dark case MAY be added where it uses existing test infrastructure and does not require production changes.

3.1 Mandatory constraints

The correction SHALL NOT:

Change parser behaviour.
Change IR lowering.
Change Scena validation.
Remap exceptions.
Weaken negative-path assertions.
Remove historical fixture evidence.
Reclassify a failure solely to make tests pass.

3.2 Acceptance

The Executor SHALL demonstrate:

IR fixtures fail at the IR layer.
Validation fixtures fail at the intended validation layer.
Scena validation remains independently tested.
Dark-pipeline tests pass.
Chord sanity remains green.
Existing golden tests remain green.
No unrelated fixture changes occur.

4. Golden Fingerprint Correction

The Authority ACCEPTS D5: RE-PIN JUSTIFIED.

The Executor MAY correct the three identified stale fingerprint values in:

tests/fixtures/mvp/golden_artifact_fingerprints.json

The correction SHALL:

Use the independently validated artefact values.
Preserve the original fingerprint evidence.
Preserve historical attribution.
Modify only the three authorised entries.
Preserve the existing JSON schema.
Introduce no unrelated fingerprint changes.

This authorises the fingerprint-value correction, not an XM8 lockdown-manifest re-freeze.

5. XM8 Deferral Determination
5.1 Decision

The Authority DEFERS CONSOLIDATED XM8 RE-FREEZE EXECUTION UNTIL WS-3 COMPLETION.

The previously prepared six-entry preservation act remains suspended.

The proposed P2 preservation population is retained as a planning and evidence baseline, not as permission to modify the lockdown manifest.

No XM8 manifest modification is authorised by this disposition.

5.2 Reason

WS-3 is expected to involve additional Chord-to-runtime data-flow and binding changes.

Repeatedly re-pinning the same protected surfaces between adjacent workstreams would introduce unnecessary preservation events without establishing a meaningful stable implementation boundary.

The Authority therefore determines that one consolidated preservation event after WS-3 is preferable.

5.3 Deferral is not a waiver

The Authority explicitly determines:

XM8 preservation obligations remain binding throughout WS-3. Only the timing of the consolidated re-freeze is deferred.

The Executor SHALL NOT:

Disable lockdown tests.
Remove protected entries.
Weaken digest assertions.
Silently update manifest hashes.
Treat new drift as authorised merely because a re-freeze is deferred.
Claim a fully green lockdown while attributable drift remains.

6. Interim XM8 Integrity Controls

Before WS-3 implementation begins, Zed SHALL establish an interim preservation ledger.

Each affected protected surface must record:

Field	Requirement
File	Exact repository path
Frozen baseline	Original manifest digest
Current digest	Independently recomputed
Origin	Authorising commission or act
Change	Precise modification
Status	Authorised drift or unexplained drift
Evidence	Tests and implementation records
Destination	Consolidated post-WS-3 re-freeze

6.1 Authorised drift

A digest mismatch MAY be classified as AUTHORISED, PENDING CONSOLIDATED RE-FREEZE only where an existing Authority instrument explicitly permits the underlying modification.

This classification is an evidence label, not a new canonical XM8 state.

6.2 Unexpected drift

Any mismatch lacking an authoritative source SHALL remain a blocking integrity failure.

The Executor SHALL stop and return to the Authority.

6.3 Validation requirements

At each WS-3 implementation gate:

Run the XM8 lockdown suite.
Recompute affected digests.
Compare failures with the interim ledger.
Confirm no unexplained failures.
Record the current drift population.
Preserve the original manifest unchanged.

The number of expected failing XM8 subtests must never be used as a substitute for exact path-and-digest reconciliation.

7. WS-3 Transition

The Authority confirms the existing sequencing determination:

WS-3: Data Flow, Interpolation and Memory

followed by:

WS-5: Persona and Cognitive Execution

WS-3 is the next implementation priority.

7.1 Mandatory WS-3 concerns

WS-3 SHALL consume:

C-8a: Invocation Reference Resolution
Explicit binding environment.
Literal/reference distinction.
Resolution precedence.
Missing-reference behaviour.
Type preservation.
Provenance and replay.

C-8b: Participant Result Accessibility
Stage-qualified results.
Join-selected results.
Participant attribution.
Result eligibility.
Late-result exclusion.
Downstream consumption.
Governance.

The existing WS3-C8A-01..06 and WS3-C8B-01..10 acceptance requirements remain mandatory.

7.2 Additional WS-3 design question

WS-3 SHALL determine the appropriate contract for:

Aggregate result → subsequent tool-stage execution.

The Authority prefers reusing the canonical downstream tool-stage pathway over introducing a special aggregate-body execution mechanism, unless evidence demonstrates a compelling architectural reason otherwise.

7.3 Commissioning authority

This disposition authorises preparation and issue of the separate WS-3 commission.

It does not independently grant WS-3 code-modification authority.

The WS-3 commission SHALL explicitly incorporate the interim XM8 preservation controls established herein.

8. RC-FCP-1 Disposition
8.1 RC-FCP-1A

The Authority ACCEPTS the aggregate-strategy implementation evidence.

The capability is recognised as:

R4 RUNTIME-REALISED WITH RECORDED LIMITATIONS.

Its technical implementation is accepted.

Its final preservation and concern-closure recording SHALL be reconciled with the consolidated post-WS-3 preservation event.

This distinction SHALL not be represented as implementation failure.

8.2 RC-FCP-1B

REMAINS OPEN, DEFERRED.

Named-subset relaxed joins remain outside the accepted aggregate-strategy implementation scope.

Existing D3 §4 NAMED semantics remain unchanged.

No new implementation authority is granted.

8.3 Other concerns

The following remain preserved:

C-7b.
C-8a.
C-8b.
Tree-sitter aggregate-strategy alignment.
Level-S participant work.
Aggregate-body invocation.
RC-I11-1.
RC-P4-1.

Existing FCQR and programme ownership remain unchanged unless separately determined.

9. Post-WS-3 Consolidated Preservation

Following completion of WS-3 implementation and validation, the Executor SHALL prepare one consolidated XM8 preservation package.

It SHALL include:

Outstanding aggregate-strategy modifications.
C-7a correction.
D-REQ-1 fixture changes.
Authorised companion JSON corrections.
Authorised fingerprint changes.
New WS-3 modifications to protected surfaces.
Any additional independently authorised changes.

Every population must retain its original attribution.

9.1 Mandatory final checks

Before the consolidated re-freeze:

All modified files have verified digests.
Every change has explicit authority.
Chord sanity is green.
Parser and lowering tests are green.
WS-3 acceptance tests are green.
Aggregate-strategy tests remain green.
Golden and dark-pipeline tests are green.
Full unit regression is green.
No unexplained XM8 drift remains.

9.2 Final re-freeze

The Executor SHALL return the complete preservation package for a separate Authority re-freeze act.

No automatic re-freeze authority is granted.

After the act is executed, the XM8 lockdown suite SHALL be fully green before final WS-3 preservation acceptance.

10. Acceptance Criteria

AC-01: D1–D7 evidence accepted.

AC-02: Option C corrective scope recorded.

AC-03: C1–C4 implemented within the permitted surfaces.

AC-04: IR and Scena validation failures remain independently evidenced.

AC-05: Three fingerprint corrections are independently attributable.

AC-06: No production runtime behaviour changes under this disposition.

AC-07: Original six-entry re-freeze remains suspended.

AC-08: Interim XM8 ledger records every authorised mismatch.

AC-09: No unexplained drift is accepted.

AC-10: Lockdown validation remains active.

AC-11: C-8a/C-8b are mandatory WS-3 requirements.

AC-12: Existing future-concern ownership remains preserved.

AC-13: WS-3 receives no implicit implementation authority.

AC-14: Post-WS-3 consolidated re-freeze remains separately authorised.

AC-15: WS-5 remains unopened.

11. Required Executor Actions

Zed SHALL:

Record this disposition in programme history.
Execute the bounded C1–C4 corrections.
Execute the authorised three-value fingerprint correction.
Run targeted and full regression validation.
Establish the interim XM8 preservation ledger.
Record the suspended six-entry re-freeze status.
Update the tranche sequencing and dependency records.
Preserve all existing future-concern destinations.
Prepare the WS-3 implementation commissioning inputs.
Return a transition-readiness report.

The Executor SHALL NOT:

Modify the XM8 lockdown manifest.
Execute a re-freeze.
Reopen WS-1 or WS-4.
Close RC-FCP-1B.
Open WS-5.
Push commits to a remote.
Modify production code outside a separately issued WS-3 commission.

12. Final Determination

The Authority determines:

XM8 CONSOLIDATED RE-FREEZE: DEFERRED UNTIL WS-3 COMPLETION.

XM8 INTEGRITY DISCIPLINE: RETAINED.

VALIDATION-LAYER CORRECTION: OPTION C AUTHORISED.

GOLDEN FINGERPRINT CORRECTION: AUTHORISED.

RC-FCP-1A: TECHNICAL IMPLEMENTATION ACCEPTED, PRESERVATION CARRIED.

RC-FCP-1B: OPEN, DEFERRED.

NEXT IMPLEMENTATION PRIORITY: WS-3.

WS-5: SUBSEQUENT, NOT OPENED.

WS-3 IMPLEMENTATION: REQUIRES SEPARATE COMMISSION.

Sign-off

Authority: figurativelycthulhu
Disposition: WS-3 TRANSITION APPROVED
XM8: BOUNDED RE-FREEZE DEFERRAL
Corrective work: C1–C4 AND THREE FINGERPRINT VALUES AUTHORISED
Next workstream: WS-3 DATA FLOW, INTERPOLATION AND MEMORY
Additional runtime authority: NONE

End of Authority Disposition

# AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01

**Recorded verbatim from Authority issue.**

AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Authority Decision and Commission: Validation-Layer Reconciliation and Golden Fingerprint Integrity

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Narrow evidence investigation and corrective decision preparation
Status: DRAFT FOR ISSUE
Implementation authority: None

1. Authority Decision

The Authority ACCEPTS the Executor's stop under §4.3 and §8 of:

AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01

The Authority determines:

The six-entry re-freeze remains SUSPENDED.
Its six verified digest entries and attribution chains remain preserved.
The validation-layer discrepancy and golden fingerprint drift require independent investigation.
Neither blocker may be resolved through an assumed fixture correction or automatic re-pin.
The Executor SHALL return two separately evidenced corrective recommendations.

No manifest modification is authorised.

2. Work Unit A: Validation-Layer Discrepancy
Finding

The re-authored validation_error.chord currently produces ChordIRError through run_chord_source, whereas the dark-pipeline test expects ChordScenaValidationError.

The commission SHALL determine whether this represents:

An outdated test expectation.
An incorrectly classified fixture.
A legitimate difference between validation entry points.
A regression in error propagation.
Required investigation

Zed SHALL:

Trace the fixture through parsing, IR construction, validation and runtime ingestion.
Inspect the historical fixture and dark-test expectations.
Identify the authoritative validation-layer contracts.
Compare chord-sanity-all with run_chord_source.
Determine whether separate fixtures are required for distinct failure layers.
Recommend the smallest correction without weakening existing validation.
Acceptance criteria
ID	Requirement
VA-01	Historical fixture intent established
VA-02	Actual failure layer demonstrated
VA-03	Expected failure layer established from authoritative contracts
VA-04	Sanity and runtime entry-point differences explained
VA-05	No incorrect exception accepted merely to make tests pass
VA-06	Proposed correction limited to identified fixtures/tests
VA-07	Parser, IR and runtime semantics preserved
VA-08	Positive and negative controls specified
VA-09	Regression and XM8 implications identified

Required recommendation: TEST RE-BASELINE, FIXTURE CORRECTION, RUNTIME CORRECTION REQUIRED, or NO CHANGE.

Any runtime correction requires separate Authority approval.

3. Work Unit B: Golden Fingerprint Drift
Finding

The existing golden_artifact_fingerprints.json population contains a fingerprint discrepancy predating the current six-entry re-freeze.

Required investigation

Zed SHALL:

Identify every failing fingerprint entry.
Recover its authoritative original value.
Recompute the current artefact fingerprint.
Trace the generating procedure.
Identify the change responsible for the discrepancy.
Determine whether the artefact or fingerprint is incorrect.
Establish whether the discrepancy is related to authorised language evolution.
Recommend the smallest preservation action.
Acceptance criteria
ID	Requirement
GF-01	Every failing fingerprint identified
GF-02	Original and current values recorded
GF-03	Generating procedure verified
GF-04	Historical attribution established
GF-05	Artefact correctness independently validated
GF-06	No automatic fingerprint acceptance
GF-07	Exact proposed modification identified
GF-08	No unrelated fingerprint changes proposed
GF-09	Regression and preservation requirements specified

Required recommendation: RE-PIN JUSTIFIED, ARTEFACT CORRECTION REQUIRED, NO CHANGE, or FURTHER AUTHORITY REQUIRED.

4. L-2 Validation-Boundary Determination

The Authority confirms that structural sanity and runtime ingestion may legitimately validate different layers.

However:

A fixture's declared expected failure must correspond to the actual contract exercised by its consuming test.

The Executor SHALL distinguish:

Parser failure.
IR lowering failure.
IR validation failure.
Scena validation failure.
Runtime admission failure.

A failure at one layer SHALL NOT automatically satisfy a test requiring another.

No validation-layer equivalence or exception remapping is authorised by this commission.

5. Implementation and Preservation Boundaries

The Executor MAY:

Inspect repository history.
Execute non-mutating tests.
Recompute digests.
Compare historical fixtures.
Inspect generation procedures.
Prepare proposed corrections.
Record evidence and Authority decision inputs.

The Executor SHALL NOT:

Modify either golden fixture.
Change dark-test expectations.
Modify parser or validation behaviour.
Re-pin golden fingerprints.
Modify the XM8 manifest.
Resume the six-entry re-freeze.
Reopen WS-1 or WS-4.
Open WS-3 or WS-5.

6. Required Deliverables

D1: Validation-Layer Evidence Report.

D2: Historical Fixture and Test Contract Comparison.

D3: Proposed Validation-Layer Corrective Disposition.

D4: Golden Fingerprint Attribution Report.

D5: Proposed Fingerprint Corrective Disposition.

D6: Combined Regression and Preservation Impact Matrix.

D7: Authority Decision Briefing.

Each deliverable SHALL distinguish verified facts, interpretation and proposed action.

7. Completion Gates

Gate E-1: Validation Integrity

VA-01..VA-09 are satisfied.

Gate E-2: Fingerprint Integrity

GF-01..GF-09 are satisfied.

Gate E-3: Scope Integrity

No implementation or preservation modification has occurred.

Gate E-4: Decision Readiness

Both findings have independently justified corrective recommendations, with exact affected surfaces and acceptance tests.

8. Subsequent Authority Action

Following receipt of D1–D7, the Authority SHALL separately determine:

Whether the dark-pipeline fixture or test requires correction.
Whether the fingerprint population requires re-pinning or artefact correction.
Whether the original six-entry XM8 re-freeze may resume.

Any authorised correction SHALL require:

Before-and-after evidence.
Targeted negative-path validation.
Relevant golden and dark-pipeline regression.
Chord sanity validation.
Full unit regression.
Reconciled digest evidence.
Explicit preservation authority.

9. Final Determination

SIX-ENTRY XM8 RE-FREEZE: SUSPENDED.

VALIDATION-LAYER DISCREPANCY: INVESTIGATION DIRECTED.

GOLDEN FINGERPRINT DRIFT: INVESTIGATION DIRECTED.

L-2 VALIDATION BOUNDARY: PRESERVED.

NO CORRECTIVE IMPLEMENTATION AUTHORISED.

NO MANIFEST MODIFICATION AUTHORISED.

The Executor SHALL return the completed evidence package for Authority adjudication.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Scope: TWO INDEPENDENT PRESERVATION BLOCKERS
Required outcome: EVIDENCE-BACKED CORRECTIVE DECISIONS
Implementation: NOT AUTHORISED

End of Commission.

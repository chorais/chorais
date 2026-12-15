# AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01

> **Recording provenance (2026-12-15).** Recorded verbatim by the Executor (Zed) on issue. Recorded from the Authority instrument as received. No historical evidence rewritten.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01

Authority Commission: WS-3 Final Digest Reconciliation and Consolidated XM8 Re-freeze Request

Authority: figurativelycthulhu
Executor: Zed
Classification: Preservation assessment and re-freeze preparation
Status: DRAFT FOR ISSUE
Manifest modification authority: NONE

1. Purpose

The Authority commissions preparation of the final WS-3 XM8 preservation package.

The package SHALL consume all authorised modifications accumulated during:

Aggregate-strategy realisation.
C-7a correction.
Golden-fixture corrections.
WS3-A binding implementation.
WS3-B join-result implementation.
WS3-C interpolator implementation.
WS3-D memory and output implementation.
H4 CLI alignment.

The existing interim ledger is the starting evidence baseline.

2. Reconciliation Requirements

For every affected pinned file, record:

Field	Requirement
Path	Exact manifest key
Original digest	Current manifest value
Final digest	Recomputed on-disk SHA-256
Change history	All authorised intermediate digests
Authority	Exact implementation instrument
Tests	Supporting conformance evidence
Classification	Authorised drift / unexplained drift
Proposed action	Re-pin / retain / return

Historical intermediate modifications SHALL remain separately attributable even where several changes affect the same file.

3. Manifest Membership

The Executor SHALL verify:

Existing manifest membership.
Proposed new protected files.
Any proposed removal.
Every membership change's authority.
The final expected membership count.

The previously identified scena_validation_error.chord membership proposal SHALL be assessed separately from digest-only re-pins.

No membership change is automatically authorised.

4. Mandatory Validation
Recompute all affected digests.
Verify original manifest values.
Reconcile every lockdown discrepancy.
Confirm no unexplained drift.
Run Chord sanity.
Run WS3-A/B/C/D conformance.
Run H4 CLI parity.
Run integrated System Probe evidence.
Run relevant golden and dark-pipeline tests.
Run the full unit suite.
Verify protected API compatibility.
Record the final proposed manifest diff.

5. Acceptance Gates

XM8-P1: Complete change inventory.

XM8-P2: Exact digest reconciliation.

XM8-P3: No unexplained drift.

XM8-P4: All relevant regression evidence acceptable.

XM8-P5: Membership changes separately justified.

XM8-P6: Proposed manifest diff limited to authorised entries.

XM8-P7: Final re-freeze execution checklist prepared.

6. Required Deliverables

XM8-D1: Consolidated Change Inventory.

XM8-D2: Digest and Attribution Matrix.

XM8-D3: Regression and Lockdown Assessment.

XM8-D4: Membership Change Assessment.

XM8-D5: Proposed Manifest Diff.

XM8-D6: Re-freeze Execution Checklist.

XM8-D7: Draft Authority Re-freeze Act.

XM8-D8: Preservation Readiness Recommendation.

7. Stop Conditions

The Executor SHALL stop and return if:

A digest cannot be reconciled.
A modified file lacks implementation authority.
A proposed membership change lacks justification.
Regression evidence identifies an unresolved new failure.
A seventh or otherwise unaccounted population appears.
The manifest requires unrelated modification.
A frozen API contract has changed without authority.

8. Final Direction

The Executor SHALL return one of:

READY FOR RE-FREEZE
READY WITH CONDITIONS
NOT READY

No XM8 manifest modification is authorised.

Authority: figurativelycthulhu

End of Commission.

# WS6-C Consolidated XM8/XM7 Preservation Authority

AUTHORITY-CHORAIS-MVP-ER-01-WS6C-XM8-XM7-CONSOLIDATED-PRESERVATION-AUTHORITY-01
Consolidated XM8 Re-freeze and XM7 Golden-Fingerprint Correction

Authority: figurativelycthulhu
Executor: Zed
Classification: Narrow preservation execution authority
Status: DRAFT FOR SEQUENTIAL ISSUE AFTER INSTRUMENT 1

1. Purpose

The Authority authorises preservation of the accepted WS6-C behavioural baseline.

This instrument is effective only after Instrument 1 has been recorded and its implementation acceptance established.

It authorises:

Exactly ten XM8 existing-member re-pins.
One XM7 Effective IR golden-fingerprint correction.
No unrelated manifest, membership or golden changes.
Final preservation verification.
Return of closure-readiness evidence.
2. Starting Baseline

XM8 manifest:

tests/fixtures/mvp/lockdown_manifest.json

SHA-256:

7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081

Membership: 399.

Proposed change population

The ten re-pins SHALL be exactly those identified in:

WS6C-XM8-XM7-CONSOLIDATED-PRESERVATION-PROPOSAL-01.md

The Executor SHALL independently recompute every complete resulting digest before editing the manifest.

Abbreviated digests are insufficient for execution.

3. Pre-Preservation Checklist
Gate	Requirement
PRES-C01	Instrument 1 recorded and R-28 closure completed
PRES-C02	Repository HEAD and working-tree state recorded
PRES-C03	Starting XM8 manifest digest verified
PRES-C04	Starting membership verified as 399
PRES-C05	All ten re-pin targets independently identified
PRES-C06	Complete original and resulting digests verified
PRES-C07	Interim M1..M7-FIX ledger fully reconciled
PRES-C08	Zero unexplained drift
PRES-C09	XM7 exact fixture and fingerprint verified
PRES-C10	XM7 causal attribution confirmed
PRES-C11	No unrelated preservation changes required
PRES-C12	Recoverable pre-edit snapshot prepared

PRES-C01..PRES-C12 SHALL PASS BEFORE ANY PRESERVATION EDIT.

4. XM8 Re-freeze Authority

Upon successful preconditions, Zed MAY:

Replace exactly ten existing pinned-file digests.
Preserve all other entries.
Preserve the manifest schema.
Preserve membership at 399.
Record complete before-and-after diffs.
Recompute the resulting manifest SHA-256.
Run XM8 lockdown.
Verify zero unexplained drift.
Reconcile and close the interim ledger.
Restrictions

No new XM8 member is authorised.

Any proposed candidate addition remains reserved for separate Authority consideration.

5. XM7 Golden-Fingerprint Authority

The Authority authorises one narrowly bounded correction.

Affected test

tests/mvp/test_xm7_full_system_validation.py::TestXM7GoldenFixtures::test_mvp_golden_fingerprints_match

Affected fingerprint

The simple fixture's:

effective_ir.fingerprint

Previously reported values

Pinned: 172e202d…

Actual: bf5ae096…

The complete values SHALL be independently recomputed and reconciled with the preservation proposal.

Permitted edit

Replace exactly the outdated fingerprint value with the independently verified current value.

No other golden field, fixture content or test assertion may change.

Mandatory verification
Exact one-field diff.
All other fingerprints unchanged.
XM7 golden validation green.
No unexplained change.
Historical baseline evidence preserved.
6. Preservation Regression

Following the authorised edits, Zed SHALL run:

XM8 lockdown.
XM7 golden validation.
Chord sanity.
Relevant targeted preservation tests.
Manifest integrity checks.

The complete unit suite SHALL NOT be rerun solely for preservation-only edits.

7. Preservation Deliverables

PRES-D01: Pre-Preservation Verification Record.

PRES-D02: Ten-Entry XM8 Re-pin Execution Report.

PRES-D03: XM7 Single-Field Correction Report.

PRES-D04: Final XM8 Manifest and Digest.

PRES-D05: XM8/XM7 Validation Evidence.

PRES-D06: Interim Ledger Closure.

PRES-D07: Final WS6-C Preservation Recommendation.

8. Stop Conditions

Zed SHALL stop if:

Any resulting digest differs from the approved proposal.
The manifest contains an unexpected change.
Membership would differ from 399.
XM7 requires more than one fingerprint correction.
An unexplained regression appears.
Historical evidence would require rewriting.
A protected surface requires behavioural modification.

Return the smallest corrective Authority decision input.

9. Recording Direction

Zed SHALL:

Record this instrument verbatim.
Complete PRES-C01..C12.
Execute the authorised preservation changes.
Run required preservation validation.
Produce PRES-D01..D07.
Record the resulting manifest digest.
Close the interim drift ledger.
Append the preservation milestone.
Update Working State additively.
Preserve all historical evidence.
Make no remote push.
Return for formal WS6-C closure.
10. Final Authority Determination

D-1: Ten XM8 re-pins AUTHORISED.

D-2: XM8 membership REMAINS 399.

D-3: One XM7 fingerprint correction AUTHORISED.

D-4: PRES-C01..C12 MANDATORY.

D-5: PRES-D01..D07 MANDATORY.

D-6: No additional membership or behavioural modification authorised.

D-7: WS6-C closure remains Authority-reserved.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE CONSOLIDATED WS6-C XM8/XM7 PRESERVATION

XM8: TEN RE-PINS
XM7: ONE FINGERPRINT CORRECTION
Membership: 399
Remote push: NOT AUTHORISED

---

*Filed verbatim 2026-12-17 at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6C-XM8-XM7-CONSOLIDATED-PRESERVATION-AUTHORITY-01.md` as the Step-2 consolidated preservation instrument receipt, effective after Instrument 1 (AUTHORITY-CHORAIS-MVP-ER-01-WS6C-IMPLEMENTATION-ACCEPTANCE-AND-R28-CLOSURE-01) was recorded verbatim and its implementation acceptance established (R-28 closure completed via the register and FCQR Stream G addenda, 2026-12-17). Filing-basis verification at recording: repository HEAD `6217047b…` unchanged; XM8 manifest independently recomputed `7d4c4093…` / 399 members / locked — exact match; no commits; no remote push.*

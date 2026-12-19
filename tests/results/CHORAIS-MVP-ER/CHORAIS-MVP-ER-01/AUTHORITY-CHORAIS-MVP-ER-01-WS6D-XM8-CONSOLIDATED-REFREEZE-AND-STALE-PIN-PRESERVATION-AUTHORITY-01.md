# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-XM8-CONSOLIDATED-REFREEZE-AND-STALE-PIN-PRESERVATION-AUTHORITY-01

Consolidated XM8 Re-freeze, Certified-Surface Membership Expansion, M7 Test-Pin Reconciliation and Final Preservation Acceptance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-D
Classification: Narrow preservation execution authority
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## Governing instruments

- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D7-LIVE-CONFORMANCE-REGRESSION-AND-PRESERVATION-ACCEPTANCE-CHECKLIST-01
- WS6-D D7 Authority Checkpoint Disposition.
- All applicable XM8 lockdown, certified-surface and historical-preservation instruments.

## Authoritative evidence

- WS6D-D7-LIVE-CONFORMANCE-AND-FINAL-REGRESSION-REPORT-01.md
- WS6D-D7-XM8-AND-STALE-PIN-CONSOLIDATED-PRESERVATION-PROPOSAL-01.md
- WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md

The D7 evidence records fifteen attributed XM8 discrepancies, four stale M7 pins and six proposed new members, with zero unexplained drift.

## 1. Purpose

The Authority authorises preservation of the accepted WS6-D behavioural baseline.

This instrument grants permission to:

- Re-pin exactly fifteen existing XM8 members.
- Add exactly six approved load-bearing members.
- Correct exactly four stale M7 test-pin values.
- Recompute the resulting XM8 manifest SHA-256.
- Execute XM8 lockdown and targeted preservation validation.
- Reconcile and close the WS6-D interim drift ledger.
- Return final preservation evidence for Authority acceptance.

No behavioural implementation, general baseline migration or unrelated test modification is authorised.

## 2. Starting Preservation Baseline

The Executor SHALL independently verify:

Manifest:

tests/fixtures/mvp/lockdown_manifest.json

Starting SHA-256:

88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922

Membership: 399
Version: X.M.8
Status: LOCKED

The accepted D7 preservation proposal reports:

- 399 members independently recomputed.
- 384 matching their existing pins.
- 15 attributed discrepancies.
- Zero missing members.
- Zero unexplained drift.

### Repository anchor

The Executor's final D7 hash-record commit is:

b06ff398

Zed SHALL verify the complete commit identity, parentage and current working-tree state before preservation begins.

The D7 rollback anchor and historical evidence SHALL remain recoverable.

## 3. Authority Decision DEC-1: Fifteen Existing-Member Re-pins

DEC-1: APPROVED.

The Authority authorises replacement of exactly the following existing XM8 digest entries.

The complete old and new SHA-256 values SHALL be taken from §3 of WS6D-D7-XM8-AND-STALE-PIN-CONSOLIDATED-PRESERVATION-PROPOSAL-01.md and independently recomputed before modification.

| ID | Existing XM8 member | Authorised action |
| --- | --- | --- |
| P-01 | chorais/runtime/stage_executor.py | RE-PIN |
| P-02 | chorais/runtime/replay_contract.py | RE-PIN |
| P-03 | chorais/runtime/replay_harness.py | RE-PIN |
| P-04 | chorais/runtime/runtime_classes.py | RE-PIN |
| P-05 | chorais/scena/ast.py | RE-PIN |
| P-06 | chord/emitter/common.py | RE-PIN |
| P-07 | chord/ir/builder.py | RE-PIN |
| P-08 | chord/ir/effective_builder.py | RE-PIN |
| P-09 | chord/ir/types.py | RE-PIN |
| P-10 | chord/ir/validator.py | RE-PIN |
| P-11 | chord/parser/ast.py | RE-PIN |
| P-12 | chord/parser/generated/ChordLexer.py | RE-PIN |
| P-13 | chord/parser/generated/ChordParser.py | RE-PIN |
| P-14 | chord/parser/generated/ChordVisitor.py | RE-PIN |
| P-15 | tests/fixtures/mvp/golden_artifact_fingerprints.json | RE-PIN |

### Conditions

For every re-pin, Zed SHALL:

- Verify the existing manifest entry.
- Recompute the current file digest.
- Match the result against the approved proposal.
- Confirm the relevant authorising milestone.
- Verify the interim ledger attribution.
- Record the complete before-and-after digest.
- Modify only the authorised manifest entry.

No abbreviated digest may be used as a manifest value.

### Golden fixture

P-15 authorises re-pinning the digest of the already accepted golden fixture.

It does not authorise further modification of the golden fixture itself.

## 4. Authority Decision DEC-2: Six New XM8 Members

The Authority considers each candidate individually.

All six are identified as load-bearing and currently absent from the XM8 manifest.

### C-1: Expression Evaluator

File: chorais/runtime/expression_evaluator.py

SHA-256:

abd9c23cf045fb4c083172de249433e3a8a71926f4cc924f9d9f2e34d00b2f41

Determination: APPROVE ADDITION.

Rationale: Typed expression evaluation and numeric/type-safety enforcement are accepted D2 capabilities.

### C-2: Uses Resolution

File: chorais/runtime/uses_resolution.py

SHA-256:

387b563e89ff533df0f97fadb872593fbe0b9ae3dfddf2cb32e123a68dde7a09

Determination: APPROVE ADDITION.

Rationale: Predicate-filtered discovery and resolution are load-bearing WS6-D capabilities.

### C-3: Candidate Selection

File: chorais/runtime/candidate_selection.py

SHA-256:

28228fcafe2ebb705f28c06f4389bd6831a4bc044269a86dd6606f5104f56d81

Determination: APPROVE ADDITION.

Rationale: The Candidate Selection Process is a separately governed execution boundary.

### C-4: CCE Adapter

File: chorais/runtime/cce_adapter.py

SHA-256:

17bb0f12453bb4f78804ea7c039ab04b479041223bd172f71ea9c3e888dcdae3

Determination: APPROVE ADDITION.

Rationale: The adapter is the accepted integration boundary between the unchanged CCE engine and WS6-D collective execution.

### C-5: Accepted Output Journal

File: chorais/runtime/accepted_output_journal.py

SHA-256:

0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b

Determination: APPROVE ADDITION.

Rationale: The journal is load-bearing for collective-outcome integrity and replay.

Its existing M7 test-pin protection SHALL be retained.

### C-6: Institutional Provenance

File: chorais/runtime/institutional_provenance.py

SHA-256:

1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c

Determination: APPROVE ADDITION.

Rationale: Source-of-origin provenance construction, validation and tracing are accepted D6 capabilities.

### 4.1 Membership Determination

All six additions are individually approved.

The resulting XM8 membership SHALL be:

399 + 6 = 405 members.

This is an authorised membership expansion, not a general permission to add new files.

### Continuing restrictions

- No additional members.
- No removal of existing members.
- No manifest-schema modification.
- No unrelated baseline changes.
- No behavioural changes to newly admitted members.

## 5. Authority Decision DEC-3: Four Stale M7 Test-Pin Corrections

DEC-3: APPROVED.

The Authority authorises correction of exactly four digest values in:

tests/unit/test_ws6c_m7_fix_native_format_correction.py

### Affected assertion

TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline

### Authorised values

| ID | Surface | New SHA-256 |
| --- | --- | --- |
| S-1 | stage_executor.py | a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65 |
| S-2 | accepted_output_journal.py | 0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b |
| S-3 | replay_contract.py | 7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17 |
| S-4 | replay_harness.py | 20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578 |

These are the complete resulting digests in the accepted proposal.

### Permitted edit

Zed MAY:

- Replace the four stale _BASELINE_DIGESTS values.
- Add concise attribution comments citing this instrument and the relevant drift-ledger entries.
- Preserve every other assertion and test behaviour.

### Prohibited

- Removing assertions.
- Weakening digest equality.
- Adding broad exemptions.
- Changing test discovery.
- Modifying unrelated fixture expectations.

The correction SHALL be independently verified through the targeted M7 test.

## 6. Authority Decision DEC-4: Consolidated Re-freeze Execution

DEC-4: AUTHORISED SUBJECT TO PRE-EXECUTION VERIFICATION.

The Authority authorises one controlled preservation cycle.

### Execution sequence

1. Verify the starting baseline.
2. Preserve a recoverable pre-edit snapshot.
3. Recompute all fifteen existing-member digests.
4. Recompute all six proposed-member digests.
5. Verify the four stale-pin targets.
6. Reconcile the complete interim drift ledger.
7. Apply the fifteen existing-member re-pins.
8. Add the six approved members.
9. Apply the four stale M7 test-pin corrections.
10. Recompute the final manifest SHA-256.
11. Execute XM8 lockdown.
12. Execute targeted preservation validation.
13. Record the final preservation state.
14. Return for Authority acceptance.

### Atomicity requirement

The preservation cycle SHALL be treated as one controlled change population.

If a precondition fails, Zed SHALL stop before editing.

If a post-edit validation fails, Zed SHALL preserve the failed state and return for Authority adjudication rather than silently expanding the correction scope.

## 7. Authority Decision DEC-5: Retention of M7 Pin Protection

DEC-5: RETAIN.

The existing M7 digest-pin layer SHALL remain active.

The Authority accepts overlapping protection where an M7-pinned surface also becomes an XM8 member.

### Determination

The M7 layer serves a distinct regression purpose.

XM8 membership establishes the broader preservation baseline.

Neither invalidates the other.

No M7 assertion may be removed merely because XM8 now protects the same file.

## 8. Mandatory Pre-Execution Checklist
PRES-C01..PRES-C16

| Gate | Required verification |
| --- | --- |
| C01 | Authority instrument recorded verbatim |
| C02 | Current HEAD and working tree attributed |
| C03 | Starting XM8 SHA-256 exact |
| C04 | Starting membership exactly 399 |
| C05 | Manifest status LOCKED |
| C06 | Fifteen existing-member targets identified |
| C07 | Fifteen complete resulting digests independently verified |
| C08 | Six candidate paths and digests independently verified |
| C09 | Six candidates confirmed absent from existing membership |
| C10 | Four stale M7 pin values verified |
| C11 | Interim drift ledger fully reconciled |
| C12 | Zero unexplained drift |
| C13 | CCE engine unchanged |
| C14 | No unrelated protected-surface change required |
| C15 | Recoverable pre-edit snapshot prepared |
| C16 | Exact proposed manifest and test-pin diffs prepared |

PRES-C01..C16 SHALL PASS BEFORE ANY PRESERVATION EDIT.

## 9. Mandatory Post-Preservation Acceptance
PRES-A01..PRES-A16

| Gate | Required result |
| --- | --- |
| A01 | Exactly fifteen existing entries re-pinned |
| A02 | Exactly six members added |
| A03 | Membership equals 405 |
| A04 | Manifest schema unchanged |
| A05 | Manifest status remains LOCKED |
| A06 | Final manifest SHA-256 independently computed |
| A07 | XM8 lockdown fully green |
| A08 | Four stale M7 pin corrections verified |
| A09 | M7 exempt-surface regression green |
| A10 | Golden-fingerprint validation green |
| A11 | Chord sanity green |
| A12 | Relevant targeted preservation tests green |
| A13 | CCE engine remains byte-identical |
| A14 | Zero unexplained drift |
| A15 | Interim ledger closed additively |
| A16 | Historical evidence preserved unchanged |

PRES-A01..A16: 16/16 PASS REQUIRED.

A failure SHALL remain recorded until corrected under appropriate authority.

## 10. Regression Policy

This is a preservation-only commission.

### Mandatory targeted tests

Zed SHALL run:

- XM8 lockdown.
- M7 exempt-surface regression.
- XM7 golden-fingerprint validation.
- Chord sanity.
- Relevant parser/IR preservation checks.
- Relevant EMR journal and replay checks.
- Manifest integrity validation.

### Full unit suite

The accepted D7 full-unit baseline is:

11,400 passed / 12 skipped / 1 attributed stale-pin failure / 373 subtests.

The complete unit suite SHALL NOT be rerun solely because manifest digests and approved test pins were updated.

If preservation requires a behavioural source change, that change is outside this authority and SHALL trigger a stop-and-return.

## 11. Historical Preservation

Zed SHALL preserve:

- Original XM8 manifest.
- Complete pre-re-freeze SHA-256.
- The fifteen-member drift history.
- The four stale M7 pin attributions.
- The six membership assessments.
- Original D7 live evidence.
- Failed live-batch evidence.
- Accepted D7 regression artifacts.
- All previous Authority dispositions.
- Existing concern statuses.

### Ledger treatment

The interim drift ledger SHALL receive an additive closing entry.

No historical row shall be rewritten or deleted.

The closing entry SHALL record:

- Authority instrument.
- Pre-re-freeze manifest digest.
- Final manifest digest.
- Fifteen re-pins.
- Six additions.
- Four test-pin corrections.
- Final membership.
- Validation results.
- Remaining qualifications.

## 12. Stop Conditions

Zed SHALL stop and return if:

- The starting manifest digest differs.
- Starting membership differs from 399.
- Any approved target is missing.
- Any independently recomputed digest differs from the approved proposal.
- An unapproved manifest entry would change.
- An additional member becomes necessary.
- The manifest schema must change.
- The golden fixture requires another edit.
- An M7 assertion must be weakened.
- A protected source file requires behavioural modification.
- An unexplained regression appears.
- CCE engine integrity changes.
- Historical evidence would require rewriting.
- Preservation validation cannot pass within authorised scope.

The Executor SHALL return the smallest corrective decision input.

## 13. Required Preservation Deliverables

- PRES-D01: Pre-Execution Verification Record.
- PRES-D02: Fifteen-Entry XM8 Re-pin Execution Report.
- PRES-D03: Six-Member XM8 Admission Report.
- PRES-D04: Four-Entry M7 Test-Pin Correction Report.
- PRES-D05: Final XM8 Manifest and SHA-256.
- PRES-D06: XM8 Lockdown and Targeted Regression Evidence.
- PRES-D07: Historical Preservation and Interim Ledger Closure.
- PRES-D08: Final Preservation Acceptance Recommendation.

The Executor SHALL return one consolidated preservation package.

## 14. Recording Direction

Zed SHALL:

- Record this instrument verbatim.
- Complete PRES-C01..C16.
- Execute only the authorised preservation changes.
- Complete PRES-A01..A16.
- Produce PRES-D01..D08.
- Record the final XM8 manifest SHA-256.
- Record membership 405 if all approved additions succeed.
- Close the interim drift ledger additively.
- Append the preservation milestone to the session log.
- Update Working State additively.
- Preserve the D7 behavioural acceptance.
- Preserve all residual qualifications.
- Make no remote push.
- Return for final Authority preservation acceptance.
- STOP before WS6-D or WS-6 closure.

No historical evidence may be retrospectively rewritten.

## 15. Final Authority Determinations

D-1: DEC-1, fifteen existing-member re-pins, APPROVED.

D-2: DEC-2, six new load-bearing members, INDIVIDUALLY APPROVED.

D-3: Resulting XM8 membership SHALL be 405.

D-4: DEC-3, four stale M7 test-pin corrections, APPROVED.

D-5: DEC-4, one consolidated preservation cycle, AUTHORISED.

D-6: DEC-5, existing M7 pin protection, RETAINED.

D-7: PRES-C01..C16 and PRES-A01..A16 are MANDATORY.

D-8: PRES-D01..D08 are MANDATORY.

D-9: No behavioural implementation or unrelated baseline change is authorised.

D-10: Final preservation acceptance remains Authority-reserved.

D-11: WS6-D and WS-6 closure remain Authority-reserved.

D-12: No remote push or publication authority is granted.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE WS6-D CONSOLIDATED XM8 RE-FREEZE, SIX-MEMBER ADMISSION AND FOUR M7 TEST-PIN CORRECTIONS

Existing XM8 re-pins: 15
New XM8 members: 6
Expected membership: 405
M7 test-pin corrections: 4
Manifest schema: Unchanged
Historical evidence: Preserved
Full unit regression: No preservation-only rerun
WS6-D closure: Not authorised
WS-6 closure: Not authorised
Remote push: Not authorised

End of Authority Preservation Instrument.

---

### Drafting rationale

This instrument resolves all five preservation decisions returned by Zed while keeping the permitted edit population closed and independently verifiable.

It authorises 15 re-pins, six additions and four stale-pin corrections, but no behavioural changes. The resulting 405-member manifest becomes the proposed final WS6-D preservation baseline only after Zed demonstrates fully green lockdown and returns the final SHA-256 for Authority acceptance.

Formal WS6-D and WS-6 closure remain separate, subsequent Authority acts.

---

*Recorded verbatim at Executor HEAD `b06ff398` prior to preservation execution (LOCAL ONLY, NO PUSH).*

> **Recording provenance.** Recorded verbatim by Executor Zed on 2026-12-15 upon Authority issue (figurativelycthulhu). No historical record rewritten. This act supersedes the suspended six-entry preservation act reference (supersession note recorded in the interim ledger gate record).

# AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01

Authority Act: Consolidated WS-3 XM8 Preservation and Re-freeze

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-3, Data Flow, Interpolation, Memory and Output
Classification: Bounded preservation and integrity act
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: XM8 manifest reconciliation only

1. Purpose

The Authority considers the completed WS-3 XM8 preservation assessment, including XM8-D1..D8.

The Executor reports:

Eighteen individually attributed digest discrepancies.
Zero unexplained drift.
A prepared manifest diff.
One proposed membership addition.
Passing regression and conformance evidence.
A determination of READY FOR RE-FREEZE.

The Authority determines whether the accepted implementation baseline may be preserved through a consolidated XM8 re-freeze.

2. Authorised Preservation Population

The Authority AUTHORISES the following population.

Population A: Digest reconciliation

Exactly 18 existing manifest entries identified in the accepted XM8-D5 proposed diff.

The Executor SHALL obtain each complete path, original digest and resulting digest from the authoritative XM8-D2/XM8-D5 evidence.

No abbreviated digest in an executive briefing constitutes authority to modify a manifest entry.

Population B: Membership addition

One proposed addition:

tests/golden/errors/scena_validation_error.chord

The Authority authorises this addition only after verifying:

The fixture is the accepted historical Scena-validation example.
Its content matches the recorded source evidence.
Its current digest is independently recomputed.
Its addition is consistent with XM8 membership conventions.
It is not already represented by another manifest entry.
Membership determination

Proposed membership: 397 → 398.

No other membership addition or removal is authorised.

3. Authority and Attribution

The re-freeze SHALL preserve separate attribution for:

Aggregate-strategy implementation.
C-7a correction.
Fixture re-authoring.
Golden companion corrections.
Fingerprint reconciliation.
WS3-A binding realisation.
WS3-B join-result binding.
WS3-C interpolator realisation.
WS3-D memory, persistence and output.
H4 CLI alignment.

Multiple changes affecting the same pinned file SHALL retain their individual digest-chain histories.

Only the final accepted on-disk digest SHALL become the new manifest value.

4. Mandatory Pre-Execution Checklist

Zed SHALL verify:

The re-freeze Authority act is recorded.
XM8-D1..D8 remain authoritative.
The repository HEAD and working-tree state are recorded.
The existing manifest digest is recomputed.
All 18 current file digests match XM8-D5.
All original manifest digests match the accepted baseline.
The membership addition is separately justified.
Every change has an originating Authority instrument.
No unattributed drift exists.
The proposed diff contains exactly the authorised changes.
All thirteen standing pauses remain respected.

Any failed precondition SHALL stop execution.

5. Regression Preconditions

The Executor SHALL run or verify the applicable accepted evidence:

Test population	Required result
Full unit regression	Green
Chord sanity	All designated fixtures pass
WS3-A/B/C/D conformance	Green
H4 CLI parity	Green
Integrated System Probe journey	Green
Golden and dark-pipeline tests	Green
XM8 lockdown before re-freeze	Only ledgered discrepancies
Frozen API compatibility	Preserved

The most recently reported preparation baseline is:

10,541 unit tests passed, 12 skipped, zero failures.
141/141 Chord sanity fixtures passing.
18 attributed XM8 discrepancies.

These are the Executor's preparation results, not substitutes for final pre-execution verification.

6. Execution Authority

Upon satisfaction of §§4–5, Zed MAY:

Preserve a recoverable pre-edit manifest copy.
Apply the exact 18 path-keyed digest replacements.
Add the single authorised fixture membership entry.
Preserve the manifest schema and unrelated entries.
Validate the resulting JSON.
Record the complete manifest diff.
Recompute the final manifest digest.
Execute post-freeze lockdown validation.

No runtime, grammar, parser, fixture or test implementation change is authorised by this act.

7. Post-Execution Acceptance

The Executor SHALL demonstrate:

XM8-AC-01: Exactly 18 existing digest entries changed.

XM8-AC-02: Exactly one authorised membership entry added.

XM8-AC-03: No unrelated manifest changes.

XM8-AC-04: Membership equals 398.

XM8-AC-05: All resulting digests match the accepted on-disk files.

XM8-AC-06: XM8 lockdown passes with zero failures.

XM8-AC-07: Chord sanity remains green.

XM8-AC-08: Relevant regression suites remain green.

XM8-AC-09: The final manifest digest is recorded.

XM8-AC-10: Every modification retains its original Authority attribution.

XM8-AC-11: No standing pause is lifted.

XM8-AC-12: No unexplained drift remains.

8. Required Execution Record

Produce:

WS3-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md

Containing:

Authority reference.
Pre-edit manifest digest.
Original and resulting digests.
Exact manifest diff.
Membership count.
Final manifest digest.
Lockdown results.
Regression evidence.
Deviations.
Preservation completion recommendation.

9. Failure Conditions

Execution SHALL stop if:

An accepted digest differs from the current file.
A nineteenth existing digest requires modification.
A second membership addition becomes necessary.
An unexplained lockdown failure appears.
A regression is introduced.
A protected file lacks modification authority.
The manifest schema requires alteration.
An unrelated file must change.

No automatic re-pin or scope expansion is permitted.

10. Final Determination

XM8 RE-FREEZE: AUTHORISED UPON ISSUE.

SCOPE: 18 DIGEST RE-PINS + ONE MEMBERSHIP ADDITION.

EXPECTED MEMBERSHIP: 398.

UNATTRIBUTED DRIFT: PROHIBITED.

POST-FREEZE LOCKDOWN: MUST BE FULLY GREEN.

WS-3 CLOSURE: NOT GRANTED BY THIS ACT.

Sign-off

Authority: figurativelycthulhu
Disposition: AUTHORISE CONSOLIDATED WS-3 XM8 RE-FREEZE

End of Authority Act.

# AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01

**Recorded verbatim from Authority issue.**

AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01
Authority Act: Consolidated Six-Entry XM8 Re-freeze and Preservation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Bounded preservation and integrity act
Status: DRAFT FOR ISSUE

1. Purpose

The Authority considers two outstanding XM8 preservation populations.

Population A: Aggregate-Strategy Realisation

Four authorised changes arising from RC-FCP-1A and the subsequent C-7a correction.

Population B: Fixture-Corpus Corrective Work

Two previously authorised golden-fixture corrections recorded as D-REQ-1.

The Authority determines that these populations may be reconciled in one execution sitting, provided their separate authority, provenance and digest chains remain distinguishable.

2. Authorised Population
Population A: Four Aggregate-Strategy Entries
ID	Surface	Required resulting digest
A1	chorais/runtime/runtime_loop.py	C-7a D9 final digest, 0b4dacd9c5df…
A2	chord/ir/builder.py	2bf83b4210f453…
A3	chord/parser/ast.py	5dab9f084915…
A4	chord/parser/generated/ChordParser.py	9d5ba6c27bd7…

The original four-surface population and its digest chains are recorded in the aggregate-strategy D14/D15 package.

The C-7a D9 record supplies the superseding A1 digest.

Population B: Two Golden Fixtures
ID	Surface	Required resulting digest
B1	tests/golden/errors/ir_error.chord	89c15117…
B2	tests/golden/errors/validation_error.chord	583ab009…

These changes remain attributed to the fixture-limitations corrective commission, not to aggregate-strategy implementation.

The abbreviated values above are identification aids only. The Executor SHALL use the complete verified digests from the authoritative ledgers.

3. Authority Determination

The Authority AUTHORISES A SIX-ENTRY XM8 RE-FREEZE, subject to the preconditions below.

The permitted change is restricted to the six identified manifest entries.

No other manifest modification is authorised.

4. Mandatory Pre-Execution Checklist
4.1 Authority and attribution
C-7a closure disposition recorded.
Aggregate-strategy implementation authority verified.
Fixture-limitations corrective authority verified.
D-REQ-1 source evidence verified.
Populations A and B remain separately attributed.
No unrelated modification is included.
4.2 Digest verification
All six on-disk SHA-256 digests recomputed.
All six match the authoritative resulting digests.
Original manifest entries match their recorded baseline values.
A1 matches the final C-7a digest, not the earlier aggregate-strategy digest.
No unattributed drift exists.
The current manifest digest is recorded before modification.
4.3 Regression verification
C-7a tests pass.
Aggregate-strategy conformance passes.
Chord sanity passes.
Parser-negative fixtures remain invalid.
IR-negative and validation-negative fixtures produce their expected failures.
Relevant golden tests pass.
Existing unit regression remains green.

Failure of any mandatory precondition stops the re-freeze.

5. Execution Controls

The Executor SHALL:

Preserve a recoverable pre-edit manifest copy.
Modify exactly six path-keyed entries.
Preserve manifest formatting and schema.
Preserve the existing protected-file population.
Record the precise manifest diff.
Record the resulting manifest digest.
Execute lockdown validation.
Record the final preservation outcome.

No file shall be added to or removed from manifest membership.

The expected membership remains 397 entries, subject to pre-execution verification against the authoritative manifest.

6. Post-Execution Acceptance Checklist
Exactly six manifest entries changed.
No unrelated manifest entry changed.
Manifest membership unchanged.
Manifest JSON remains valid.
XM8 lockdown fully green.
Zero unexplained drift.
Chord sanity fully green.
Aggregate-strategy conformance green.
C-7a conformance green.
Relevant golden tests green.
Final manifest digest recorded.
Both attribution populations remain traceable.
No production implementation changed during the re-freeze.
7. Required Execution Record

The Executor SHALL produce:

AGGREGATE-XM8-SIX-ENTRY-REFREEZE-EXECUTION-RECORD-01.md

Containing:

Authority act reference.
Pre-execution manifest digest.
Exact six-entry diff.
Original and resulting file digests.
Manifest membership count.
Final manifest digest.
Lockdown results.
Sanity and regression results.
Attribution to Population A or B.
Deviations, if any.
8. Failure Conditions

The Executor SHALL stop and return to the Authority if:

A digest differs from its accepted ledger.
An unexpected manifest entry is red.
A seventh entry requires modification.
The manifest schema changes.
A fixture requires further re-baselining.
A regression appears without attribution.
The lockdown suite remains red after execution.
Any change exceeds the issued authority.

No silent re-pin or automatic correction is permitted.

9. Preservation Outcome

Upon successful execution and validation:

XM8 SIX-ENTRY PRESERVATION: COMPLETE.

D-REQ-1: PRESERVATION REQUIREMENT SATISFIED.

RC-FCP-1A: PRESERVATION CONDITION SATISFIED.

The act does not itself close RC-FCP-1A or RC-FCP-1B.

Those determinations remain separately reserved.

10. Sign-off

Authority: figurativelycthulhu
Scope: SIX EXISTING XM8 ENTRIES ONLY
Membership changes: NONE
Additional runtime implementation: NONE
Concern closure: RESERVED

End of Authority Act.

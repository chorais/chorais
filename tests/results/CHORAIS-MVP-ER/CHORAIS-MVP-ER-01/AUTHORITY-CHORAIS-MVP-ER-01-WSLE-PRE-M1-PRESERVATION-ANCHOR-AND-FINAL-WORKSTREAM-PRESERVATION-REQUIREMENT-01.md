# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M1-PRESERVATION-ANCHOR-AND-FINAL-WORKSTREAM-PRESERVATION-REQUIREMENT-01

Pre-Implementation Preservation Commit, Certified Baseline, Rollback Anchor and Mandatory Pre-Closure Preservation Checkpoint

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: Pre-LE-M1 preservation
Classification: Preservation-only commit authority and future closure prerequisite
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure and Successor Handover.
WS-LE Workstream Opening and LE-M0 Release.
LE-M0 Acceptance, Milestone Ratification and with Realisation Determination.
LE-M1 Computed Indexing Implementation and Parser Regeneration Commission.
WS-7 → WS-LE Dependency and Acceptance Gate Map.
Applicable XM8, M7, FCQR, standing-pause and FM-M9 instruments.

## 1. Purpose

The Authority commissions Zed to establish a preservation anchor immediately before LE-M1 behavioural implementation.

The preservation SHALL:

- Identify the exact accepted pre-M1 repository state.
- Verify the current XM8 manifest and membership.
- Reconcile all previously attributed protected-surface drift.
- Verify M7 pins and known preservation qualifications.
- Verify the accepted WS-7 closure state.
- Verify LE-M0 acceptance and milestone allocation.
- Verify the LE-M1 commission is recorded.
- Preserve the current source, grammar, parser, IR and runtime state.
- Establish a local rollback anchor.
- Record the preservation evidence additively.
- Require a separate final preservation commission before WS-LE closure.

No behavioural implementation is authorised by this preservation instrument.

## 2. Starting Baseline

The Executor SHALL verify the actual current HEAD and working-tree state.

The previously reported LE-M0 acceptance-recording commits are:

- a14f43d9: Authority acceptance and recording evidence.
- 339625e1: Additive governance and tranche appends.

These SHALL be treated as historical references, not substitutes for live HEAD verification.

Required checks

- Repository branch.
- Full HEAD SHA.
- Tracked working-tree cleanliness.
- Untracked-file inventory.
- Current source digests.
- Grammar and parser digests.
- Certified-surface inventory.
- Current drift ledger.

Untracked scratch SHALL remain excluded.

No scratch file may be silently incorporated into the preservation commit.

## 3. XM8 Preservation

Accepted manifest

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

Current accepted drift ledger

Nineteen attributed members, zero unexplained.

The preservation SHALL verify:

- Manifest SHA-256.
- Manifest membership.
- All 405 member digests.
- All nineteen attributed discrepancies.
- No additional unexplained drift.
- No manifest modification.
- No re-freeze.
- No M7 re-pin.

Important distinction

The preservation anchor records the current accepted source state.

It does not redefine the XM8 frozen baseline.

A preservation commit SHALL NOT be represented as an XM8 re-freeze.

## 4. Grammar and Parser Preservation

LE-M1 is expected to modify the Chord grammar and generated parser.

Before implementation, Zed SHALL preserve:

- spec/chord.ebnf
- scripts/generate_chord_g4_from_spec.py
- chord/grammar/Chord.g4
- Generated parser artifacts.
- Handwritten parser AST.
- Relevant IR builder/validator/type surfaces.
- EffectiveIR construction.
- Current grammar epoch.
- Current parser-generation version.

Mandatory evidence

Record:

- Full SHA-256 per surface.
- Generated-artifact inventory.
- Grammar reconciliation status.
- Generator version.
- Parser version.
- Current grammar epoch.
- Relevant locked-surface pins.
- Existing literal-indexing test baseline.

No regeneration is authorised during preservation.

## 5. Certified Runtime Preservation

The preservation SHALL record current digests for:

- chorais/runtime/stage_executor.py
- chorais/runtime/expression_evaluator.py
- WS-3 reference-resolution surfaces.
- chorais/runtime/accepted_output_journal.py
- chorais/runtime/replay_contract.py
- chorais/runtime/replay_harness.py
- chord/bootstrap/run_chord.py
- chorais/runtime/context_builder.py

The previously accepted digests include:

| Surface | Previously reported digest |
|---|---|
| run_chord.py | 55aba185… |
| context_builder.py | ca172512… |
| replay_contract.py | 4ed52378… |
| replay_harness.py | 0a38fbc4… |

All values SHALL be recomputed independently.

No source modification is authorised.

## 6. Pre-M1 Preservation Acceptance

PRE-M1-AC01..AC16

| Gate | Required result |
|---|---|
| AC01 | Current HEAD and branch verified |
| AC02 | Tracked tree clean |
| AC03 | Untracked scratch excluded |
| AC04 | WS-7 closure record verified |
| AC05 | LE-M0 acceptance record verified |
| AC06 | LE-M1 commission recorded |
| AC07 | XM8 manifest SHA verified |
| AC08 | XM8 membership verified |
| AC09 | Nineteen attributed drift members reconciled |
| AC10 | Zero unexplained protected drift |
| AC11 | M7 pins preserved |
| AC12 | Grammar/parser baseline recorded |
| AC13 | Certified runtime digests recorded |
| AC14 | FCQR and thirteen standing pauses preserved |
| AC15 | Preservation commit created locally |
| AC16 | Rollback anchor and evidence reference recorded |

16/16 PASS required before LE-M1 implementation.

## 7. Preservation Commit Requirements

Zed SHALL create one dedicated local preservation commit.

Commit classification

PRESERVATION: Pre-LE-M1 accepted baseline and rollback anchor

The commit SHALL contain only:

- This Authority instrument.
- Preservation baseline report.
- Certified-surface digest register.
- Grammar/parser baseline register.
- XM8 drift reconciliation.
- Rollback-anchor reference.
- Additive session-log and active-tranche updates.

Restrictions

The preservation commit SHALL NOT contain:

- Product-source changes.
- Grammar/parser changes.
- Generated-artifact changes.
- Test/fixture changes.
- XM8 manifest changes.
- M7 pin changes.
- FCQR mutations.
- Standing-pause changes.
- Scratch files.
- Unrelated documentation modifications.

Rollback anchor

The preservation commit's full SHA SHALL be recorded as the pre-LE-M1 rollback anchor.

Any later rollback must preserve additive governance and historical evidence.

No destructive reset is authorised by this instrument.

## 8. Mandatory Future Preservation Commission

The Authority establishes a binding requirement:

WS-LE SHALL NOT be recommended for closure until a separately commissioned post-implementation preservation reconciliation has been completed after the final mandatory full-unit regression sweep.

This requirement SHALL be incorporated into the WS-LE milestone checklist.

Expected future commission

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01

The commission is RESERVED, NOT YET ISSUED.

Mandatory future scope

It SHALL:

- Verify the final WS-LE implementation baseline.
- Execute or independently reconcile the final mandatory full-unit suite.
- Attribute all remaining test failures.
- Verify grammar/parser regeneration integrity.
- Reconcile all XM8 drift since the pre-M1 anchor.
- Verify M7 pin preservation.
- Verify WS-7 inherited contracts.
- Verify LE-M1 through LE-M4 implementation evidence.
- Verify LE-M3 for each and with acceptance.
- Verify LE-M4 error-handling and Pause #12 compliance.
- Verify FM-M9 production conformance.
- Reconcile FCQR and standing-pause posture.
- Establish final certified-surface digests.
- Produce a final preservation recommendation.
- Return for Authority before WS-LE closure.

Full-suite execution policy

The final workstream preservation checkpoint SHALL follow the accepted suite-once discipline.

If the LE-M5 full-unit sweep already satisfies the final preservation requirement on the same verified source baseline, its evidence MAY be reused.

Do not run a duplicate full suite merely to produce a second preservation report.

A second sweep requires a material source change or identified evidentiary deficiency.

## 9. Preservation Comparison Contract

The final preservation assessment SHALL compare:

Pre-M1 anchor → accepted LE-M1..M4 changes → final LE-M5 baseline.

Required comparison

| Dimension | Pre-M1 | Pre-closure |
|---|---|---|
| Source HEAD | Recorded | Reverified |
| Grammar epoch | Recorded | Reconciled |
| Parser artifacts | Hashed | Regeneration verified |
| XM8 manifest | Locked | Locked |
| XM8 drift | 19 attributed | All attributed |
| M7 pins | Preserved | Preserved |
| WS-7 contracts | Accepted | Regression verified |
| FM-M9 | Binding | Production reconciled |
| FCQR | Recorded | Independently verified |
| Standing pauses | 13 binding | Independently verified |

No XM8 re-freeze is implied by this comparison.

## 10. Required Deliverables

PRE-M1-D01: Opening Baseline and HEAD Verification.

PRE-M1-D02: XM8 Manifest and Drift Reconciliation.

PRE-M1-D03: Grammar/Parser Preservation Register.

PRE-M1-D04: Certified Runtime Digest Register.

PRE-M1-D05: M7/FCQR/Standing-Pause Preservation.

PRE-M1-D06: WS-7 and LE-M0 Acceptance Verification.

PRE-M1-D07: Local Preservation Commit and Rollback Anchor.

PRE-M1-D08: Future Pre-Closure Preservation Requirement Register.

PRE-M1-D09: PRE-M1-AC01..AC16 Matrix.

PRE-M1-D10: Final Preservation Checkpoint Return.

## 11. Stop Conditions

Zed SHALL stop if:

- Current HEAD cannot be attributed.
- The tracked tree contains unexplained modifications.
- An untracked file would be included unintentionally.
- XM8 manifest integrity fails.
- An unexplained protected-surface discrepancy exists.
- M7 pins have changed without authority.
- Grammar/parser artifacts are inconsistent.
- The grammar epoch cannot be verified.
- A required predecessor acceptance record is missing.
- FCQR or standing-pause state differs unexpectedly.
- The preservation commit would include product changes.
- The rollback anchor cannot be recorded unambiguously.

No implementation may begin until the stop condition receives Authority disposition.

## 12. Recording and Return

Zed SHALL:

- Record this preservation instrument verbatim.
- Verify the current accepted baseline.
- Complete PRE-M1-AC01..AC16.
- Produce PRE-M1-D01..D10.
- Create the dedicated local preservation commit.
- Record its full SHA.
- Append the session log and active tranche additively.
- Register the mandatory pre-closure preservation checkpoint.
- Return GREEN / AMBER / RED.
- Request CONTINUE / HOLD / RETURN / STOP.
- STOP before LE-M1 behavioural implementation until the preservation return is accepted.

## 13. Final Authority Determinations

- D-1: One pre-LE-M1 preservation commit is AUTHORISED.
- D-2: The current accepted WS-7 and LE-M0 state SHALL be preserved before grammar/runtime implementation.
- D-3: XM8 remains locked at 405 members.
- D-4: The nineteen previously attributed discrepancies SHALL be reconciled without re-freezing.
- D-5: Grammar, parser, IR and runtime digests SHALL be recorded.
- D-6: M7 pins, FCQR and all thirteen standing pauses SHALL remain unchanged.
- D-7: PRE-M1-AC01..AC16 require 16/16 PASS.
- D-8: The preservation commit SHALL be the pre-M1 rollback anchor.
- D-9: A separate pre-WS-LE-closure preservation commission is MANDATORY.
- D-10: The final preservation commission SHALL follow the final full-unit regression sweep or reuse its valid evidence.
- D-11: No duplicate full-suite run is required without a material reason.
- D-12: No behavioural implementation is authorised by this preservation commission.
- D-13: LE-M1 remains subject to its existing implementation commission and certified-surface gates.
- D-14: No XM8 re-freeze, M7 re-pin, FCQR mutation or standing-pause release is authorised.
- D-15: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE PRE-LE-M1 PRESERVATION ANCHOR AND MANDATE FINAL WS-LE PRESERVATION CHECKPOINT

Pre-M1 preservation: AUTHORISED
Preservation commit: REQUIRED
Rollback anchor: REQUIRED
PRE-M1-AC01..AC16: 16/16 REQUIRED
LE-M1 implementation: HELD UNTIL PRESERVATION ACCEPTANCE
Final WS-LE preservation: MANDATORY, SEPARATE COMMISSION
XM8: 405 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

End of Authority Instrument.

---

Drafting rationale

This instrument creates two deliberate preservation boundaries:

- Before LE-M1: A committed, independently verifiable rollback anchor for the accepted WS-7 and LE-M0 state.
- Before WS-LE closure: A final preservation reconciliation against that anchor, after the completed language implementation and mandatory regression.

The separation matters because LE-M1 will regenerate parser artifacts, while later milestones will alter lexical publication, iteration and handler materialisation.

The preservation commits should document those changes without rewriting the frozen XM8 baseline or weakening historical evidence.

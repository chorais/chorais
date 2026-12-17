# AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01

Recorded VERBATIM on receipt, before any recording, re-freeze or assessment act (per §19). Additive programme-history record. No historical document rewritten. The Authority's EMR-I completion review recommendation ("ACCEPT EMR-I WITH TWO RECORDED QUALIFICATIONS") was delivered immediately preceding this instrument and is incorporated as its Part A determinations.

---

# AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01
Consolidated Authority Disposition and Commission
EMR-I Write-Side Acceptance, XM8 Re-freeze, and EMR-II Read-Side Governance Preparation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Implementation acceptance, bounded preservation act and read-side opening assessment
Status: DRAFT FOR AUTHORITY ISSUE

Incorporated determinations:

AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-AND-XM8-ISSUE-01
AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-OPENING-AND-GOVERNANCE-REVIEW-01

These are two operative sections of one commission, not two independently executable implementation authorities.

Governing commission:

AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01

Evidence:

chorais/tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/EMRI-IMPLEMENTATION-EVIDENCE-01.md

PART A: EMR-I ACCEPTANCE AND PRESERVATION
1. EMR-I Implementation Acceptance

The Authority ACCEPTS EMRI-D1..D12 WITH TWO RECORDED QUALIFICATIONS.

Acceptance population	Determination
EMJ-W01..W12	12/12 PASS, W06 qualified
EMJ-S01..S10	10/10 PASS
E2E-I1..I6	6/6 PASS
Journal suite	24/24 PASS
WS5-A regression	56 passed, 4 subtests
WS-3/4/5B/5C regression	357 passed, 44 subtests
Persona/provenance/NATOS	128 passed
Chord sanity	163/163 PASS
XM8	One authorised discrepancy
Unexplained drift	Zero

The implementation is sufficiently evidenced for write-side acceptance.

The accepted implementation establishes execution-scoped capture of validated persona outputs.

EMR-I: IMPLEMENTATION ACCEPTED, PRESERVATION PENDING EXECUTION OF §5.

2. Qualification Q1: Execution-Instance Scope Anchor
Determination: ACCEPT WITH CONDITIONS

The Authority accepts the journal registry key:

(execution_id, executor-instance)

The logical execution identity remains execution_id.

The two-part registry anchor is accepted because deterministic Scena-derived execution identifiers can recur across distinct executions within one process.

Binding conditions
The executor-instance anchor SHALL remain execution-private.
A strong owner reference SHALL prevent accidental instance-identity reuse while registered.
The journal SHALL enforce its execution-scope guard.
Cross-execution access SHALL remain prohibited.
Identical records SHALL remain idempotent.
Conflicting records SHALL fail explicitly.
release_execution(execution_id) SHALL preserve the accepted cleanup contract.
No frozen execution-identity model SHALL be modified.
EMR-II qualification

The two-part anchor is accepted for EMR-I in-process journalling.

It SHALL NOT automatically become the durable replay identity.

EMR-II must separately establish how an accepted output is selected across execution instances without relying on a process-local object identity.

3. Qualification Q2: Model Attribution
Determination: ACCEPT W06 WITH QUALIFICATION

The Authority accepts the existing behaviour:

model=None

where the canonical authored execution path supplies no model identity.

The journal SHALL NOT fabricate a model identifier.

The limitation remains distinct from:

R-29, stage-level model provenance.
R-30, provider-identity representation.

The accepted journal record SHALL preserve actual model attribution where available.

No additional concern identifier is allocated by this determination.

4. Accepted S-1 Journal Contract

The Authority confirms:

S-1: EXECUTION-SCOPED IN-MEMORY JOURNAL, ACCEPTED.

The accepted implementation includes:

Typed accepted-output storage.
Execution and invocation attribution.
Canonical output digests.
Duplicate and conflict handling.
Deep-copy mutation protection.
Concurrent participant recording.
Explicit execution release.
Failure and refusal exclusion.
Continuing limitations

S-2: Durable file-backed storage remains RESERVED.

S-3: Provider conversation memory remains REJECTED as a journal substrate.

S-1 does not establish durable replay across process restarts.

No checkpointing or recovery capability is accepted.

5. EMR-I XM8 Consolidated Re-freeze
5.1 Authority determination

The Authority AUTHORISES EXACTLY ONE XM8 DIGEST RE-PIN, subject to mandatory pre-execution verification.

Manifest

tests/fixtures/mvp/lockdown_manifest.json

Accepted starting SHA-256:

d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641

Membership: 398.

Authorised replacement

File:

chorais/runtime/stage_executor.py

Original digest:

64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655

Resulting digest:

3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd

No other manifest entry may be modified.

The new chorais/runtime/accepted_output_journal.py requires no manifest membership change under the verified current XM8 contract.

5.2 Pre-execution verification

Before editing the manifest, Zed SHALL:

Verify this commission is formally recorded.
Record repository HEAD and working-tree state.
Recompute the starting manifest digest.
Confirm membership remains 398.
Verify the original manifest pin.
Recompute the complete resulting file digest.
Confirm the resulting digest matches the authorised value.
Verify ledger rows EMRI-1 and EMRI-2.
Confirm no intervening behavioural change.
Confirm no additional pinned-file drift.
Preserve a recoverable pre-edit manifest copy.
Confirm all thirteen standing pauses remain respected.

Every precondition SHALL PASS.

An unexpected discrepancy requires an immediate stop.

5.3 Permitted execution

Upon successful verification, Zed MAY:

Replace the single authorised digest.
Preserve all other manifest entries.
Preserve membership at 398.
Validate the resulting JSON.
Recompute the resulting manifest SHA-256.
Run XM8 lockdown.
Reconcile the interim drift ledger.
Record the execution evidence.

No runtime implementation change is authorised by this section.

6. XM8 Acceptance Gates
Gate	Requirement
XM8-EMRI01	Exactly one digest changed
XM8-EMRI02	Membership remains 398
XM8-EMRI03	No unrelated manifest changes
XM8-EMRI04	Resulting file digest matches
XM8-EMRI05	Lockdown fully green
XM8-EMRI06	No unexplained drift
XM8-EMRI07	Chord sanity green
XM8-EMRI08	Relevant targeted regression green
XM8-EMRI09	Final manifest digest recorded
XM8-EMRI10	EMRI-1 re-pinned and reconciled
XM8-EMRI11	EMRI-2 attribution preserved
XM8-EMRI12	Historical evidence unchanged
Required record

EMRI-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md

The Executor SHALL preserve the complete before/after digest evidence.

EMR-I preservation acceptance remains Authority-reserved until this execution record is returned.

PART B: EMR-II READ-SIDE OPENING
7. EMR-II Opening Determination

The Authority commissions EMR-II READ-SIDE GOVERNANCE PREPARATION.

This authorises:

Read-only architecture assessment.
Existing journal contract inspection.
Replay-surface inventory.
Identity and governance reconciliation.
Storage-lifetime analysis.
Test and fixture planning.
Preparation of a narrow certified-surface request.

No read-side behavioural implementation is authorised.

Sequencing condition

EMR-II opening assessment SHALL begin only after:

EMR-I implementation acceptance is recorded.
The EMR-I re-freeze has been executed and verified.
The resulting preservation record has been returned.

If preservation verification fails, EMR-II remains HELD.

8. EMR-II Purpose

The Authority directs Zed to establish how replay can select accepted outputs from the EMR-I journal without provider regeneration.

The investigation SHALL distinguish:

Same-execution journal reuse.
Replay within the same process.
Replay across distinct execution instances.
Replay after process restart.
Durable recovery under ADR-0162.
Mandatory distinction

S-1 does not provide durable replay after process termination.

EMR-II SHALL identify which replay requirements can be met using S-1 and which require S-2 or another separately authorised storage mechanism.

No durability claim may be inferred from the existence of an in-memory journal.

9. Replay Identity Assessment

Zed SHALL investigate:

The EMR-I full identity tuple.
The accepted two-part registry anchor.
Execution identity reconstruction.
Stage and invocation identity.
Persona name and version.
Input digest.
Schema identity.
Execution-plan compatibility.
Journal lookup semantics.
Required determination

The Executor SHALL recommend a stable replay-selection identity that does not depend solely on a process-local executor-instance address.

The assessment SHALL identify whether the current EMR-I journal can support that identity without modification.

No new frozen identity model is authorised.

10. Governance Revalidation

The Authority confirms ADR-0113 conditions C-1..C-4.

Condition	Requirement
C-1	Deterministic identity-based selection
C-2	Execution-private facility
C-3	No checkpoint or recovery use
C-4	Governance revalidation on replay re-entry

EMR-II SHALL define the exact governance re-entry boundary.

Mandatory rule

A previously accepted output does not automatically confer present execution authority.

The assessment SHALL specify:

Which admission decisions must be re-evaluated.
Which governance context must be supplied.
How a changed policy affects reuse.
How refusal prevents output publication.
How replay provenance records revalidation.

No governance implementation is authorised under this opening review.

11. Missing and Invalid Journal Records

The assessment SHALL specify explicit behaviour for:

Missing accepted-output records.
Corrupted values.
Output-digest mismatch.
Schema mismatch.
Execution-plan mismatch.
Persona-version mismatch.
Governance incompatibility.
Duplicate or conflicting records.
Records belonging to another execution.
Previously failed or refused outputs.
Binding principle

Replay SHALL NOT silently invoke the provider to replace a missing accepted output and present that invocation as replay of the original execution.

Existing deterministic simulation SHALL remain distinguishable from journal-backed replay.

12. Read-Side Certified-Surface Assessment

Zed SHALL inspect the current repository and identify exact modification requirements.

Candidate protected surfaces
chorais/runtime/replay_harness.py
chorais/runtime/replay_contract.py
chorais/runtime/runtime_loop.py
chorais/runtime/runtime_classes.py
Existing journal surface

chorais/runtime/accepted_output_journal.py

Existing identity machinery

chorais/natos/execution_identity.py

These are investigation targets only.

No modification is authorised.

Required assessment

For every proposed change, record:

Exact file and function.
Current SHA-256.
XM8 status.
Frozen API status.
Governing Authority.
Intended behaviour.
Required tests.
Preservation implications.
13. Proposed EMR-II Acceptance Tests

The Executor SHALL assess the feasibility of:

ID	Requirement
EMJ-R01	Accepted record retrieved by identity
EMJ-R02	Recorded typed output reused
EMJ-R03	Provider not reinvoked
EMJ-R04	Missing record fails explicitly
EMJ-R05	Corrupted record fails explicitly
EMJ-R06	Schema mismatch fails explicitly
EMJ-R07	Execution-plan mismatch fails explicitly
EMJ-R08	Governance revalidation enforced
EMJ-R09	Original provenance preserved
EMJ-R10	Replay reuse event attributable
EMJ-R11	Existing simulation distinguished
EMJ-R12	Replay regression compatibility
End-to-end scenarios

The assessment SHALL prepare:

E2E-J1: Accepted output reused.
E2E-J2: Typed structured output preserved.
E2E-J3: Missing record rejected.
E2E-J4: Corrupted record rejected.
E2E-J5: Governance revalidation.
E2E-J6: Existing replay compatibility.

These are proposed future implementation tests, not claims of current conformance.

14. Storage Decision Review

Zed SHALL compare:

S-1: Existing in-memory journal

Suitable for bounded in-process reuse.

S-2: Durable journal

Potentially required for cross-process replay.

S-3: Provider conversation memory

Remains rejected as the accepted-output journal substrate.

The Executor SHALL determine:

Which accepted replay guarantees require durability.
Whether S-1 is sufficient for an initial read-side implementation.
Whether S-2 must precede meaningful EMR-II acceptance.
Whether a durable journal would implicate ADR-0162.
Whether a separate storage commission is required.

No new persistence backend is authorised.

15. EMR-II Opening Acceptance Gates
Gate	Requirement
EMRII-O01	EMR-I acceptance recorded
EMRII-O02	EMR-I preservation verified
EMRII-O03	Current replay architecture inventoried
EMRII-O04	Stable replay identity assessed
EMRII-O05	S-1/S-2 boundary established
EMRII-O06	Governance re-entry contract specified
EMRII-O07	Missing-record failure semantics specified
EMRII-O08	Certified-surface schedule prepared
EMRII-O09	Existing replay tests inventoried
EMRII-O10	ADR-0162 boundary preserved
EMRII-O11	No unauthorised implementation
EMRII-O12	Decision-ready implementation recommendation returned

All twelve gates SHALL be assessed individually.

A completed opening assessment does not constitute read-side implementation acceptance.

16. EMR-II Required Deliverables

EMRII-D1: Opening Baseline and Preservation Verification.

EMRII-D2: Current Replay Architecture and Contract Inventory.

EMRII-D3: Journal Identity and Selection Assessment.

EMRII-D4: Governance Re-entry and Revalidation Contract.

EMRII-D5: Missing, Corrupted and Incompatible Record Semantics.

EMRII-D6: S-1/S-2 Storage and Durability Assessment.

EMRII-D7: Certified-Surface and XM8 Impact Matrix.

EMRII-D8: EMJ-R01..R12 Test Specification.

EMRII-D9: E2E-J1..J6 Evidence Plan.

EMRII-D10: Existing Replay Regression Inventory.

EMRII-D11: ADR-0113/ADR-0162 Compatibility Report.

EMRII-D12: Authority Implementation Recommendation and Draft Commission.

PART C: GOVERNANCE AND RECORDING
17. Continuing Restrictions

The Authority confirms:

WS-5 remains ACCEPTED AND CLOSED.
CHORAIS-MVP-ER-01 remains OPEN AND ACTIVE.
WS-6 and WS-7 remain NOT OPENED.
All thirteen standing pauses remain IN FORCE.
ADR-0113 remains authoritative.
ADR-0162 recovery remains separately governed.
Existing WS-3 binding remains unchanged.
No provider transport or cognition modification is authorised.
No replay implementation is authorised under Part B.
No durable storage backend is authorised.
No automatic XM8 membership change is authorised.
No remote Git push or publication is authorised.
18. Stop Conditions

Zed SHALL stop the affected activity if:

EMR-I preservation verification fails.
An unapproved manifest change is required.
A frozen contract must be modified.
Replay implementation becomes necessary to complete the opening assessment.
Governance revalidation cannot be specified under existing authority.
A stable replay identity requires an unauthorised runtime change.
S-1/S-2 ownership cannot be reconciled.
Replay and recovery become conflated.
Existing accepted evidence would require rewriting.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the work.

The Executor SHALL return the smallest corrective Authority decision.

19. Recording Direction

Zed SHALL:

Record this consolidated instrument verbatim in programme history.
Record EMR-I implementation acceptance and its two qualifications.
Append the acceptance milestone to the tranche session log.
Update active-tranche Working State additively.
Verify and execute the single authorised XM8 re-pin.
Record the resulting manifest digest and execution evidence.
Reconcile interim ledger rows EMRI-1 and EMRI-2.
Return the EMR-I preservation completion record.
Begin EMR-II opening assessment only after the Part B sequencing conditions pass.
Produce EMRII-D1..D12.
Preserve all existing concerns and programme states.
Leave WS-5 closed and WS-6/WS-7 unopened.
Make no remote Git push.

All changes SHALL be additive and attributable.

No new .fugue/work/ population is authorised.

20. Final Authority Determination

D-1: EMRI-D1..D12 are ACCEPTED WITH TWO QUALIFICATIONS.

D-2: The two-part execution-instance anchor is ACCEPTED FOR EMR-I.

D-3: EMJ-W06 model=None is ACCEPTED WITH QUALIFICATION.

D-4: S-1 execution-scoped journalling is IMPLEMENTED AND ACCEPTED.

D-5: Exactly one XM8 digest re-pin is AUTHORISED SUBJECT TO VERIFICATION.

D-6: Manifest membership SHALL remain 398.

D-7: XM8-EMRI01..12 are MANDATORY.

D-8: EMR-I preservation completion remains AUTHORITY-RESERVED pending execution evidence.

D-9: EMR-II opening assessment is COMMISSIONED CONDITIONALLY.

D-10: EMR-II behavioural implementation is NOT AUTHORISED.

D-11: S-2 durable storage remains RESERVED.

D-12: ADR-0162 recovery remains EXCLUDED.

D-13: WS-5 remains CLOSED.

D-14: WS-6 and WS-7 remain UNOPENED.

D-15: All thirteen standing pauses remain IN FORCE.

D-16: No remote Git push or publication is authorised.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT EMR-I, AUTHORISE XM8 PRESERVATION AND COMMISSION EMR-II OPENING REVIEW
EMR-I: ACCEPTED WITH TWO QUALIFICATIONS
XM8: ONE-ENTRY RE-FREEZE AUTHORISED
EMR-II: OPENING ASSESSMENT ONLY, SEQUENCING-GATED
Durable replay: NOT YET AUTHORISED
Recovery: NOT AUTHORISED
WS-5: CLOSED
WS-6 / WS-7: NOT OPENED
Remote push: NOT AUTHORISED

End of Consolidated Authority Commission.

AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01

Execution sequence: Record the instrument, execute and verify the one-entry XM8 re-freeze, return the preservation record, then begin the EMR-II read-side opening assessment. No further Authority issue is required for the read-only EMR-II assessment once those conditions are met; behavioural replay implementation remains separately reserved.

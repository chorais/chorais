# AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01

Authority Commission
Execution-Memory Accepted-Output Journalling, Deterministic Replay Reuse and Governance Preservation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Bounded implementation commission, certified-surface gated
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:

AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-MEMORY-REPLAY-GAP-ASSESSMENT-01
AUTHORITY-CHORAIS-MVP-ER-01-EMR-AND-FUTURE-CONCERN-REVIEW-01

Evidence:

EMR-REPLAY-GAP-ASSESSMENT-EVIDENCE-01.md
AR-EMR-FC-REVIEW-EVIDENCE-01.md

Architecture: Write-first, read-second accepted-output journal.

1. Purpose

The Authority commissions a bounded execution-memory capability enabling Chorais to preserve accepted nondeterministic persona outputs and reuse them during replay.

The intended guarantee is:

Once a persona output has been successfully accepted, replay SHALL retrieve that accepted value through deterministic identity-based selection rather than requiring the LLM to regenerate it.

The commission SHALL establish:

Accepted-output capture.
Stable execution and invocation identity.
Typed-value preservation.
Governed execution-private storage.
Replay lookup.
Explicit missing-record failure.
Schema and execution-plan compatibility.
Governance revalidation.
Generation-versus-reuse provenance.
Compatibility with existing replay tests.

No recovery or checkpointing implementation is authorised.

2. ADR-0113 Interpretation

The Authority adopts the previously verified compatibility determination.

Accepted-output selection is compatible with ADR-0113's deterministic reconstruction doctrine, subject to four binding conditions.

Condition	Requirement
C-1	Deterministic identity-based selection
C-2	Execution-private facility under ADR-0113 P2
C-3	Journal is not a recovery or checkpoint source
C-4	Governance revalidation on replay re-entry

The ADR-0113 P3 prohibition on inheriting private execution-memory state SHALL remain binding.

The journal SHALL provide accepted-output selection, not private-state resumption.

Mandatory restriction

No ADR-0113 amendment is authorised.

If implementation requires a different interpretation, Zed SHALL stop and return to the Authority.

3. Implementation Sequence

The Authority establishes two stages.

EMR-I: Write-side journalling

Capture accepted outputs at the authoritative execution acceptance boundary.

EMR-II: Read-side replay consumption

Select accepted outputs from the journal during replay.

EMR-II SHALL NOT commence until EMR-I acceptance evidence is complete.

This sequencing is mandatory.

4. Certified-Surface Opening Gate

Before modifying code, Zed SHALL verify the exact implementation surfaces.

Candidate protected surfaces
chorais/runtime/stage_executor.py
chorais/runtime/replay_harness.py
chorais/runtime/replay_contract.py
Additional candidate surfaces
natos/execution_identity.py
Existing execution-record and provenance interfaces.

These paths are candidates and must be verified against the current repository.

Required opening evidence
Gate	Requirement
EMR-O01	Current repository HEAD recorded
EMR-O02	Working-tree changes attributed
EMR-O03	Current XM8 manifest verified
EMR-O04	Protected-file digests verified
EMR-O05	Exact functions and modification sites identified
EMR-O06	Existing replay tests inventoried
EMR-O07	Frozen API compatibility assessed
EMR-O08	ADR-0113 conditions reconciled
EMR-O09	ADR-0162 boundary verified
EMR-O10	Narrow certified-surface request returned

Opening rule

EMR-O01..O10 must be completed before behavioural implementation.

Any required protected-surface modification SHALL receive a separate narrow certified-surface determination before editing.

This commission does not independently lift existing certified-surface restrictions.

5. Write-Side Journal Contract

The Executor SHALL establish an accepted-output record at the existing acceptance boundary.

Candidate acceptance locations
stage_executor.py:869
stage_executor.py:1112
stage_executor.py:1260–1266

These locators SHALL be reverified against the current source.

Required semantics
Record only accepted outputs.
Preserve the original typed value.
Preserve the originating execution identity.
Preserve stage and invocation identity.
Preserve authored persona identity and version.
Preserve provider/model attribution where available.
Preserve applicable schema identity.
Preserve governance and validation acceptance.
Record output integrity information.
Prevent failed or refused executions from entering the successful-output journal.

Mandatory restriction

The journal SHALL NOT become a second WS-3 result-binding mechanism.

It records accepted execution evidence; WS-3 remains responsible for downstream binding.

6. Journal Identity

Zed SHALL determine the minimum stable identity needed to retrieve an accepted output unambiguously.

Potential dimensions include:

Execution identifier.
Stage identifier.
Invocation index.
Persona identity and version.
Input digest.
Execution-plan identity.
Schema identity.

The exact identity tuple SHALL be fixed in the opening contract before implementation.

Required properties
Deterministic lookup.
No ambiguous collisions.
No silent overwrite.
Traceable provenance.
Explicit compatibility checks.

No new frozen identity model is authorised without separate Authority.

7. Journal Storage

The Authority requires an execution-private journal facility.

Zed SHALL prefer an existing governed storage mechanism.

The storage design SHALL specify:

Record format.
Storage location.
Execution isolation.
Retention.
Integrity verification.
Access controls.
Error handling.
Cleanup behaviour.

Boundary

The journal is not:

Provider conversation memory.
A checkpoint.
A recovery snapshot.
A replacement for runtime state.
A general-purpose persistence service.

If no existing governed storage mechanism can satisfy the requirements, Zed SHALL return a bounded storage decision.

No new persistence backend is automatically authorised.

8. Read-Side Replay Contract

Replay SHALL:

Identify the original accepted execution.
Locate the corresponding accepted-output record.
Verify record integrity.
Verify schema and execution-plan compatibility.
Apply required governance revalidation.
Return the recorded typed value.
Preserve original provider attribution.
Record that the value was reused.
Avoid provider reinvocation for the accepted output.

Mandatory failure rule

Missing, corrupted or incompatible accepted-output records SHALL fail explicitly.

Replay SHALL NOT silently regenerate a missing value and present it as the original accepted execution.

Any separately authorised simulation mode must remain distinguishable from journal-backed replay.

9. Provenance and Governance

The journal SHALL distinguish:

Original generation.
Accepted output.
Journal write.
Journal read.
Replay reuse.
Governance revalidation.

A replayed output SHALL retain attribution to the original invocation.

The replay event SHALL identify reuse without fabricating a new generation event.

Governance rule

A previously accepted output does not automatically confer present execution authority.

Re-entry SHALL remain subject to the applicable governance contract.

10. Implementation Acceptance Tests
Write-side tests
ID	Requirement
EMJ-W01	Successful persona output journalled
EMJ-W02	Typed JSON-compatible values preserved
EMJ-W03	Execution identity recorded
EMJ-W04	Stage and invocation identity recorded
EMJ-W05	Persona identity/version preserved
EMJ-W06	Provider/model attribution preserved where available
EMJ-W07	Schema identity preserved
EMJ-W08	Governance acceptance recorded
EMJ-W09	Output integrity verified
EMJ-W10	Failed output excluded
EMJ-W11	Governance refusal excluded
EMJ-W12	No second binding resolver introduced
Read-side tests
ID	Requirement
EMJ-R01	Accepted record retrieved by identity
EMJ-R02	Recorded typed output reused
EMJ-R03	No provider reinvocation
EMJ-R04	Missing record fails explicitly
EMJ-R05	Corrupted record fails explicitly
EMJ-R06	Schema mismatch fails explicitly
EMJ-R07	Execution-plan mismatch fails explicitly
EMJ-R08	Governance revalidation enforced
EMJ-R09	Original provenance preserved
EMJ-R10	Replay reuse event attributable
EMJ-R11	Existing deterministic simulation remains distinguishable
EMJ-R12	Existing replay regression remains green

11. End-to-End Acceptance

The Executor SHALL demonstrate:

E2E-J1: Successful output reuse

An accepted persona output is journalled and replayed without invoking the provider again.

E2E-J2: Typed structured output

A structured persona result retains strings, numbers, lists and mappings.

E2E-J3: Missing record

Replay fails explicitly when the expected journal record is absent.

E2E-J4: Corrupted record

An integrity mismatch prevents reuse.

E2E-J5: Governance revalidation

A recorded output does not bypass current admission requirements.

E2E-J6: Existing replay compatibility

The accepted deterministic simulation pathway remains available and separately identified.

12. Regression and XM8 Preservation

The accepted WS-5 manifest remains the baseline.

SHA-256:

d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641

Membership: 398.

During implementation

Run targeted tests for:

Persona execution.
Journal writing.
Journal lookup.
Replay.
Governance.
WS-3 binding.
Provenance.

Integration gates

Run Chord sanity, relevant replay integration and XM8 lockdown.

Final closure review

Run the full unit suite once against the final implementation baseline.

Preservation rule

Every authorised pinned-file change SHALL receive an attributable drift-ledger entry.

No XM8 manifest modification or automatic re-freeze is authorised.

A consolidated re-freeze requires separate Authority.

13. Required Deliverables

EMJ-D1: Opening and Certified-Surface Assessment.

EMJ-D2: ADR-0113 Compatibility and Identity Contract.

EMJ-D3: Write-Side Journal Implementation.

EMJ-D4: Journal Storage and Integrity Evidence.

EMJ-D5: EMJ-W01..W12 Acceptance Matrix.

EMJ-D6: Read-Side Replay Implementation.

EMJ-D7: EMJ-R01..R12 Acceptance Matrix.

EMJ-D8: E2E-J1..J6 Evidence.

EMJ-D9: Governance and Provenance Report.

EMJ-D10: Existing Replay Compatibility Report.

EMJ-D11: Regression and XM8 Preservation Report.

EMJ-D12: Residual Concerns and Authority Completion Recommendation.

14. Stop Conditions

Zed SHALL stop the affected work if:

A protected surface lacks explicit modification authority.
ADR-0113 conditions cannot be satisfied.
Journal storage requires an unauthorised backend.
A frozen identity contract must change.
A second binding resolver becomes necessary.
A failed output could be reused as successful.
Governance revalidation cannot be preserved.
Replay silently regenerates a missing output.
Replay and recovery become conflated.
ADR-0162 implementation becomes necessary.
Unexplained XM8 drift appears.
A standing pause prohibits the work.
Existing replay compatibility cannot be maintained.

The smallest corrective Authority request SHALL be returned.

15. Recording Direction

Zed SHALL:

Record this commission verbatim in programme history.
Append the EMR opening milestone to the tranche session log.
Update active-tranche Working State additively.
Complete EMR-O01..O10.
Return the certified-surface and journal-storage decision inputs.
Implement EMR-I only after the applicable Authority determination.
Complete write-side acceptance.
Implement EMR-II only after EMR-I acceptance.
Complete read-side and end-to-end acceptance.
Preserve all existing concerns.
Maintain the interim XM8 drift ledger.
Return EMJ-D1..D12.
Leave WS-5 closed and WS-6 unopened.
Make no remote push.

16. Final Authority Determination

D-1: Accepted-output journalling is COMMISSIONED WITH OPENING GATES.

D-2: ADR-0113 conditions C-1..C-4 are BINDING.

D-3: Write-first, read-second sequencing is MANDATORY.

D-4: EMR-O01..O10 are MANDATORY BEFORE IMPLEMENTATION.

D-5: Protected-surface changes require SEPARATE CERTIFIED-SURFACE AUTHORITY.

D-6: Journal storage requires an ACCEPTED GOVERNED CONTRACT.

D-7: EMJ-W01..W12 and EMJ-R01..R12 are MANDATORY.

D-8: E2E-J1..J6 are MANDATORY.

D-9: ADR-0162 recovery remains EXCLUDED.

D-10: XM8 re-freeze remains SEPARATELY AUTHORISED.

D-11: WS-5 remains CLOSED.

D-12: WS-6 remains UNOPENED.

D-13: No remote Git push is authorised.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01
Classification: BOUNDED, OPENING-GATED IMPLEMENTATION
Write-side: AUTHORISED ONLY AFTER OPENING DETERMINATION
Read-side: AUTHORISED ONLY AFTER WRITE-SIDE ACCEPTANCE
XM8: SEPARATE RE-FREEZE REQUIRED
Recovery: NOT AUTHORISED
Remote push: NOT AUTHORISED

End of Authority Commission.

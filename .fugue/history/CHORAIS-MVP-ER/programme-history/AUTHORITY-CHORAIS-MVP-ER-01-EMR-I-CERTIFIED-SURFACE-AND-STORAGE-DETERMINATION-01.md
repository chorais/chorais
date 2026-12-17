# AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01

Recorded VERBATIM on receipt, before any recording or implementation act (per §19). Additive programme-history record. No historical document rewritten.

---

# AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01
Authority Disposition and Implementation Direction
Execution-Memory Journal Write-Side, Certified-Surface Exception, Execution-Scoped Storage and Acceptance Gates

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Work unit: EMR-I, Accepted-Output Journal Write-Side
Classification: Opening acceptance, narrow certified-surface determination and bounded behavioural implementation authority
Status: DRAFT FOR AUTHORITY ISSUE

Governing commission:

AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01

Supporting evidence:

tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/EMJ-OPENING-EVIDENCE-01.md

Accepted predecessor: WS-5, ACCEPTED AND CLOSED WITH CARRIED CONCERNS.

1. Purpose

The Authority determines:

Acceptance of EMR-O01..O10.
Adoption of execution-scoped in-memory journal storage.
The permitted certified-surface exception.
The accepted-output write boundary.
The journal identity and integrity requirements.
The implementation and acceptance-test scope.
The conditions governing EMR-II progression.
XM8 preservation obligations.
Continuing ADR-0113 and ADR-0162 restrictions.

This instrument authorises EMR-I only.

It does not authorise read-side replay implementation, durable recovery or checkpointing.

2. EMR Opening Acceptance

The Authority ACCEPTS EMR-O01..O10 AS PASS.

The Executor reports:

Opening requirement	Result
EMR-O01..O10	10/10 PASS
Current HEAD	6217047b…
XM8 manifest	Verified
Manifest membership	398
XM8 lockdown	3 passed, 404 subtests, zero failures
Accepted-output write boundaries	Verified
Existing replay surfaces	Inventoried
ADR-0113 compatibility	Verified
ADR-0162 boundary	Preserved
Behavioural implementation	Not commenced

The accepted opening evidence establishes that the write-side implementation can be isolated from replay and recovery changes.

Determination

EMR OPENING: ACCEPTED.

EMR-I: ELIGIBLE FOR BOUNDED IMPLEMENTATION UNDER THIS DISPOSITION.

3. Storage Determination
Decision S-1: EXECUTION-SCOPED IN-MEMORY JOURNAL

The Authority ADOPTS S-1 as the initial EMR-I storage contract.

The journal SHALL:

Be scoped to one execution identity.
Preserve accepted typed output values.
Associate each output with its originating invocation.
Maintain execution-private access.
Reject conflicting records.
Preserve integrity and acceptance metadata.
Exclude failed and refused outputs.
Remain isolated from provider conversation memory.
Avoid introducing a new durable persistence backend.
Follow an explicitly documented execution-lifetime policy.
3.1 Storage lifetime

The Executor SHALL identify the point at which the journal is created, attached to an execution and released.

A journal SHALL NOT be silently shared between unrelated executions.

3.2 Duplicate records

The implementation SHALL distinguish:

An identical record presented twice.
A conflicting record for the same identity.
A record belonging to another execution.

The handling of identical duplicates SHALL be explicitly specified before implementation.

Conflicting records SHALL fail explicitly.

3.3 Mutable values

The journal SHALL preserve the accepted value independently of subsequent caller mutation.

A downstream stage must not be able to change the authoritative recorded value merely by modifying a retrieved object.

4. Storage Alternatives
S-2: Durable File-Backed Journal

RESERVED, NOT AUTHORISED.

A future commission may investigate durable storage supporting replay across process restarts.

That assessment must address:

Record format.
Storage integrity.
Retention.
Execution isolation.
Access controls.
Recovery boundaries.
Compatibility with ADR-0113.
S-3: Provider Conversation Memory

REJECTED AS THE EXECUTION-OUTPUT JOURNAL SUBSTRATE.

Provider conversation memory SHALL NOT be represented as authoritative accepted-output journalling.

Determination

S-1: ADOPTED.

S-2: SEPARATELY COMMISSIONABLE.

S-3: NOT AN ACCEPTED SUBSTITUTE.

5. Certified-Surface Determination
5.1 Primary ruling

The Authority AUTHORISES A NARROW EMR-I CERTIFIED-SURFACE EXCEPTION.

The exception applies only to accepted-output journal writing and its execution-scoped storage.

It does not lift the general certified-surface restriction.

5.2 Permitted implementation surfaces
Surface	Authorised purpose
chorais/runtime/stage_executor.py	Additive accepted-output journal-write integration
chorais/runtime/accepted_output_journal.py	New execution-scoped journal implementation
Additive tests and fixtures	EMR-I conformance evidence
stage_executor.py

The authorised modification SHALL be restricted to the existing persona acceptance pathway.

The verified candidate locations are:

_execute_persona_stage, around line 869.
_ws5a_materialise_persona_result, around lines 1112 and 1260–1266.

These are source locators, not blanket permission to modify the surrounding functions.

Zed SHALL verify the current source before editing.

accepted_output_journal.py

The new module SHALL implement only the accepted S-1 journal contract.

It SHALL NOT introduce:

A second stage executor.
A second binding resolver.
A durable storage backend.
A replay engine.
A checkpoint facility.
A recovery mechanism.
6. Explicitly Excluded Surfaces

The following are not authorised for behavioural modification:

Surface	Restriction
chorais/runtime/replay_harness.py	EMR-II reserved
chorais/runtime/replay_contract.py	EMR-II reserved
chorais/runtime/runtime_loop.py	No modification
chorais/runtime/runtime_classes.py	No modification
chorais/natos/execution_identity.py	Existing identity machinery may be consumed; no modification
chorais/runtime/persona_executor.py	Existing execution and materialisation preserved
Existing provider adapters	No modification
Existing CIET validation	No modification
Chord grammar/parser	No modification
XM8 manifest	No modification
Stop rule

If EMR-I cannot receive an execution-scoped journal or stable identity without modifying an excluded surface, Zed SHALL stop and return the smallest required Authority amendment.

7. ADR-0113 Compatibility

The Authority confirms the four previously accepted conditions.

Condition	Binding requirement
C-1	Deterministic identity-based selection
C-2	Execution-private facility under ADR-0113 P2
C-3	No checkpoint or recovery use
C-4	Governance revalidation on replay re-entry
P3 interpretation

The Authority confirms that selecting an accepted output from an execution-private record is compatible with deterministic reconstruction.

Such selection does not constitute resumption of private execution-memory state.

Mandatory restriction

The journal SHALL NOT:

Restore private runtime state.
Confer execution authority.
Bypass admission.
Act as a recovery snapshot.
Modify ADR-0113's accepted wording.

ADR-0113 remains authoritative and unchanged.

8. Accepted-Output Write Boundary
8.1 Acceptance requirement

The journal SHALL record an output only after the applicable acceptance requirements have succeeded.

These include:

Governance admission.
Provider execution, where applicable.
Response parsing.
Schema validation.
Materialisation.
Successful execution-result classification.
8.2 Failure exclusion

The following SHALL NOT create successful accepted-output records:

Governance refusal.
Provider failure.
Timeout.
Malformed JSON.
Schema-validation failure.
Materialisation failure.
Unsupported persona execution.
Failed stage completion.
8.3 No premature recording

A raw provider response SHALL NOT become authoritative execution memory merely because the provider returned it.

The journal-write operation SHALL occur only after the accepted result is established.

9. Journal Identity Contract

The Executor SHALL establish an unambiguous identity for each recorded accepted output.

The proposed identity SHALL consume existing execution-identity machinery where possible.

Required dimensions

The implementation SHALL assess:

Execution identity.
Stage identity.
Invocation index.
Persona identity and version.
Applicable schema identity.
Input identity.
Output identity.

Not every dimension is necessarily required as a lookup key.

The Executor SHALL distinguish:

Identity fields.
Integrity fields.
Provenance fields.
Compatibility fields.

Mandatory acceptance

The resulting contract SHALL prevent:

Ambiguous lookup.
Cross-execution collision.
Silent overwrite.
Incorrect persona attribution.
Accidental reuse of an incompatible value.

No new frozen identity contract is authorised.

10. Journal Record and Integrity

The journal SHALL preserve sufficient evidence to demonstrate:

Original accepted typed value.
Stable record identity.
Authored persona identity.
Provider attribution where available.
Applicable schema information.
Acceptance status.
Integrity information.
Original execution provenance.

Integrity requirements

The Executor SHALL specify:

Canonical value representation.
Digest computation.
Type-preserving storage.
Duplicate handling.
Conflict detection.
Mutation isolation.

The journal SHALL not silently coerce a typed structured result into an opaque string.

11. EMR-I Implementation Sequence
Phase I-0: Pre-edit verification

Before changing code:

Verify this instrument is formally recorded.
Record repository HEAD.
Record working-tree state.
Verify the XM8 manifest.
Verify the current stage_executor.py digest.
Confirm the proposed new module does not already exist.
Confirm no intervening certified-surface modification.
Establish the journal identity and duplicate-record contracts.
Prepare the interim XM8 drift-ledger entry.
Confirm all thirteen standing pauses remain binding.

Phase I-1: Journal module

Implement the bounded S-1 journal facility.

Required capabilities:

Execution-scoped storage.
Accepted typed-value preservation.
Identity-based recording.
Duplicate and conflict handling.
Integrity verification.
Execution isolation.
Lifetime and cleanup.

Phase I-2: Acceptance-boundary integration

Connect the journal to the existing accepted persona-result pathway.

The integration SHALL:

Preserve existing stage results.
Preserve existing WS-3 bindings.
Preserve existing governance.
Avoid changes to provider invocation.
Avoid introducing new replay behaviour.

Phase I-3: Conformance

Execute the EMJ-W01..W12 acceptance tests and the additional storage tests.

Phase I-4: Authority return

Return the write-side evidence and an EMR-I acceptance recommendation.

EMR-II SHALL NOT commence automatically.

12. Mandatory Write-Side Acceptance Tests
ID	Required demonstration
EMJ-W01	Successful persona output journalled
EMJ-W02	Typed JSON-compatible values preserved
EMJ-W03	Execution identity recorded
EMJ-W04	Stage and invocation identity recorded
EMJ-W05	Persona identity and version preserved
EMJ-W06	Provider/model attribution preserved where available
EMJ-W07	Schema identity preserved where available
EMJ-W08	Governance acceptance recorded
EMJ-W09	Output integrity verified
EMJ-W10	Failed output excluded
EMJ-W11	Governance refusal excluded
EMJ-W12	No second binding resolver introduced

All twelve SHALL be individually assessed.

A qualified result SHALL preserve its exact limitation.

13. Additional Storage Acceptance Tests
ID	Required demonstration
EMJ-S01	Two executions cannot share records accidentally
EMJ-S02	Stable record identity
EMJ-S03	Identical duplicate behaviour explicitly enforced
EMJ-S04	Conflicting duplicate rejected
EMJ-S05	Stored typed value protected against caller mutation
EMJ-S06	Record integrity check detects corruption
EMJ-S07	Journal lifetime and cleanup verified
EMJ-S08	No durable storage side effect
EMJ-S09	No provider conversation-memory dependency
EMJ-S10	Existing persona execution remains compatible

Acceptance rule

EMJ-W01..W12 and EMJ-S01..S10 are mandatory.

No test may be represented as PASS merely because its intended implementation exists.

14. End-to-End EMR-I Evidence

The Executor SHALL demonstrate:

E2E-I1: Successful structured output

A persona executes, produces a validated structured result and creates an accepted-output journal record.

E2E-I2: Typed-value preservation

The journal preserves strings, numbers, lists and mappings without losing their types.

E2E-I3: Failure exclusion

A failed persona execution produces no successful journal entry.

E2E-I4: Governance refusal

A refused persona produces no accepted-output entry.

E2E-I5: Execution isolation

Two distinct executions cannot retrieve one another's records.

E2E-I6: Existing execution compatibility

The same persona execution remains consumable through the existing WS-3 binding model.

Evidence standard

At least one scenario SHALL exercise actual Chord-authored persona execution through the accepted canonical runtime.

Component-only journal tests are insufficient for complete EMR-I acceptance.

15. Regression Policy

The accepted tiered testing discipline remains binding.

During implementation

Run targeted:

Journal unit tests.
Persona execution tests.
Governance and refusal tests.
Materialisation tests.
WS-3 binding tests.
Existing execution-identity tests.

At integration

Run:

Relevant Chord fixtures.
Chord sanity.
XM8 lockdown.
Existing WS5-A/B/C compatibility tests.

At final EMR closure review

Run the complete unit suite once against the final implementation baseline.

An earlier full run is required only if an unexplained regression, broad shared-contract change or specific Authority condition requires it.

16. XM8 Preservation

The accepted manifest remains:

d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641

Membership: 398.

The Executor SHALL:

Record the original protected-file digest.
Record the exact authorised modification.
Maintain an attributable interim drift ledger.
Recompute the resulting digest.
Run XM8 lockdown at integration gates.
Distinguish authorised drift from unexplained drift.
Stop on unexplained drift.
Prepare a separate consolidated re-freeze request.

New module

Because XM8 protection covers the runtime directory, Zed SHALL verify whether adding accepted_output_journal.py changes manifest membership or only the protected-file population.

No automatic manifest membership expansion is authorised.

Any required membership change SHALL be returned to the Authority.

Re-freeze restriction

No XM8 manifest modification is authorised by this disposition.

17. Required Deliverables

EMRI-D1: Opening and Pre-edit Verification.

EMRI-D2: S-1 Journal Storage Contract.

EMRI-D3: Journal Identity and Record Specification.

EMRI-D4: Certified-Surface Implementation Record.

EMRI-D5: EMJ-W01..W12 Acceptance Matrix.

EMRI-D6: EMJ-S01..S10 Acceptance Matrix.

EMRI-D7: E2E-I1..I6 Execution Evidence.

EMRI-D8: Governance and Failure-Exclusion Report.

EMRI-D9: Existing Persona and WS-3 Compatibility Report.

EMRI-D10: Regression and XM8 Interim Preservation Report.

EMRI-D11: Residual Concerns and EMR-II Dependencies.

EMRI-D12: Authority Completion Recommendation.

18. Stop Conditions

Zed SHALL stop the affected work if:

An excluded certified surface requires modification.
A new frozen identity contract is necessary.
S-1 requires an unauthorised storage backend.
Execution isolation cannot be maintained.
Accepted typed values cannot be preserved.
Failed or refused outputs enter the successful journal.
Governance admission is weakened.
Existing WS-3 binding semantics change.
A second persona engine or resolver becomes necessary.
Replay behaviour changes under EMR-I.
Checkpointing or recovery becomes implicated.
Unexplained XM8 drift appears.
A new manifest member requires unauthorised inclusion.
A standing pause prohibits the proposed modification.
A historical record would require retrospective rewriting.

The Executor SHALL return the smallest corrective Authority request.

19. Recording Direction

Zed SHALL:

Record this disposition verbatim in programme history.
Record EMR opening acceptance.
Record S-1 adoption.
Record the narrow certified-surface exception.
Append the EMR-I implementation milestone to the tranche session log.
Update active-tranche Working State additively.
Establish the interim XM8 drift ledger before protected-file modification.
Implement only the authorised EMR-I surfaces.
Complete EMJ-W01..W12.
Complete EMJ-S01..S10.
Complete E2E-I1..I6.
Produce EMRI-D1..D12.
Preserve all existing concerns.
Return the EMR-I completion package for Authority review.
Leave EMR-II unimplemented.
Leave WS-5 closed and WS-6/WS-7 unopened.
Make no remote Git push.

All records SHALL be additive and attributable.

No new .fugue/work/ population is authorised by default.

20. Final Authority Determination

D-1: EMR-O01..O10 are ACCEPTED AS PASS.

D-2: S-1 execution-scoped in-memory journal storage is ADOPTED.

D-3: S-2 durable file-backed storage remains RESERVED.

D-4: S-3 provider conversation memory is REJECTED AS THE JOURNAL SUBSTRATE.

D-5: A narrow EMR-I certified-surface exception is AUTHORISED.

D-6: stage_executor.py and the new accepted_output_journal.py are the ONLY PERMITTED BEHAVIOURAL IMPLEMENTATION SURFACES.

D-7: ADR-0113 conditions C-1..C-4 remain BINDING.

D-8: EMJ-W01..W12 and EMJ-S01..S10 are MANDATORY.

D-9: E2E-I1..I6 are MANDATORY.

D-10: Existing WS-3 binding, governance and persona execution contracts SHALL remain UNCHANGED.

D-11: EMR-II remains NOT AUTHORISED TO COMMENCE.

D-12: ADR-0162 recovery and checkpointing remain EXCLUDED.

D-13: XM8 manifest modification requires SEPARATE AUTHORITY.

D-14: EMR-I completion and acceptance remain AUTHORITY-RESERVED.

D-15: WS-5 remains CLOSED.

D-16: WS-6 and WS-7 remain UNOPENED.

D-17: All thirteen standing pauses remain IN FORCE.

D-18: No remote Git push or publication is authorised.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT EMR OPENING AND AUTHORISE BOUNDED EMR-I IMPLEMENTATION
Storage: S-1 EXECUTION-SCOPED IN-MEMORY JOURNAL
Certified surfaces: TWO BOUNDED IMPLEMENTATION SURFACES
Write-side: AUTHORISED
Read-side replay: NOT AUTHORISED
Durable recovery: NOT AUTHORISED
XM8 re-freeze: SEPARATE AUTHORITY REQUIRED
WS-5: CLOSED
WS-6 / WS-7: NOT OPENED
Remote push: NOT AUTHORISED

End of Authority Disposition.

AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01

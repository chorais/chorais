# AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01

> **Recording provenance (2026-12-15).** Recorded verbatim by the Executor (Zed) under disposition §15 on issue. Recorded from the Authority instrument as received. No historical evidence rewritten.

---

AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01

Authority Ruling and Ratification Disposition

Execution Suspension, Checkpointing, Rehydration and Failure Recovery

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Candidate: CAND-0162
Ratification target: ADR-0162
Classification: Architectural ratification and future-commissioning disposition
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: NONE

1. Purpose

The Authority considers the completed architectural quality review:

AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01

Including ADR-D1 through ADR-D10.

The Authority determines:

Whether CAND-0162 is architecturally acceptable.

The adopted minimum viable recovery model.

The disposition of D-1 through D-7.

Compatibility with existing architectural decisions.

Future implementation boundaries.

ADR promotion and preservation requirements.

Ownership of the outstanding recovery concern.

The quality review classified CAND-0162 as READY FOR RATIFICATION and identified seven decisions requiring explicit Authority adjudication.

2. Ratification Determination

The Authority RATIFIES CAND-0162 WITH EXPLICIT CONDITIONS.

The accepted architectural direction is:

Chorais execution recovery SHALL initially operate through durable stage-boundary checkpoints, preserving completed execution state, revalidating governance and resuming from the next eligible stage without representing replay as recovery.

The architecture SHALL preserve:

Execution identity.

Completed-stage evidence.

Accumulated outputs.

Join evidence.

Memory references.

Governance reauthorisation.

Side-effect attribution.

Replay and provenance separation.

Ratification does not establish that these capabilities have been implemented.

ADR-0162: ARCHITECTURALLY RATIFIED, IMPLEMENTATION PENDING.

3. D-1: Recovery Model

Determination

OPTION A ADOPTED: STAGE-BOUNDARY CHECKPOINTING.

The minimum viable recovery model SHALL:

Create checkpoints at accepted stage-completion boundaries.

Record completed stages.

Preserve accumulated execution state.

Reconstruct pending stages from the accepted execution plan.

Resume at the next eligible stage.

Identify interrupted stages separately.

Restart interrupted stages only under the accepted side-effect safety contract.

Exclusions

The initial implementation SHALL NOT provide:

Arbitrary mid-operation suspension.

General operation-boundary checkpointing.

Replay-based recovery.

Unrestricted concurrent execution recovery.

Options B and C remain future architectural alternatives.

4. D-2: Checkpoint Persistence

Determination

EXECUTION-PRIVATE PROVIDER-MEMORY-BACKED PERSISTENCE ADOPTED.

Checkpoints SHALL persist through Provider Memory as an Execution Memory facility.

They SHALL NOT become ordinary Provider Memory records.

The accepted approach SHALL:

Use execution-private storage identities.

Preserve the existing memory boundary.

Reuse an authorised durable backend.

Prefer the existing opt-in SQLite-class implementation for initial conformance.

Reject configurations without a suitable durable substrate.

Preserve governance and provenance.

Derive continuity classification from accepted contracts.

Retention determination

Checkpoint retention SHALL be governed by an explicit, bounded lifecycle policy.

The Authority does not establish a new universal retention duration through this disposition.

Before implementation, the successor commission SHALL specify:

Checkpoint creation.

Replacement.

Expiry.

Deletion.

Recovery eligibility.

Storage cleanup.

Continuity classification

The existing continuity classes SHALL remain authoritative.

No new continuity class is adopted merely because checkpoint persistence exists.

A distinct class requires separate architectural justification.

5. D-3: Execution Identity

Determination

EXECUTIONIDENTITY WIRING ADOPTED.

Recovery SHALL preserve execution lineage while distinguishing the recovered run from the original run.

The accepted contract SHALL provide:

Stable execution lineage.

A fresh run_id for the recovered run.

Explicit recovery-event attribution.

Correlation with the originating execution.

Preserved provenance and replay anchors.

Replay separation

The existing play_id contract SHALL NOT be extended to represent recovery.

Recovery and replay remain distinct operations.

No recovered run may be represented as an uninterrupted continuation of the original process.

6. D-4: Side-Effect Safety

Determination

DUAL-MECHANISM PROTECTION ADOPTED WITH CONDITIONS.

The architecture SHALL employ:

6.1 Tool-boundary idempotency identity

A deterministic invocation identity derived from:

(execution_id, stage_id, invocation_index)

This identity SHALL support duplicate-invocation detection.

6.2 Invocation journal

A bounded journal SHALL preserve attributable invocation information associated with checkpointed execution.

The journal SHALL distinguish:

Completed invocations.

Interrupted invocations.

Previously observed external effects.

Invocations requiring reconciliation.

Invocations unsafe to repeat.

6.3 Mandatory safety restriction

An idempotency key does not establish that an external tool honours idempotency.

The initial recovery implementation SHALL NOT automatically repeat a potentially non-idempotent external operation unless:

The receiving capability honours an accepted idempotency contract; or

An authorised reconciliation mechanism establishes that repetition is safe.

Otherwise, recovery SHALL fail explicitly or require a separately authorised intervention.

Reserved decision

Making idempotency-key support mandatory across the general tool contract remains subject to a separate Authority determination.

No frozen tool surface is modified by this ratification.

7. D-5: Concurrent Recovery

Determination

FAIL-CLOSED EXCLUSION ADOPTED FOR MINIMUM VIABILITY.

The initial recovery implementation SHALL NOT checkpoint an execution while deferred parallel participants remain outstanding.

Where the deferral queue is non-empty:

Checkpoint creation SHALL be refused.

The refusal SHALL be attributable.

No partial participant state shall be represented as a valid checkpoint.

No incomplete join shall be represented as completed.

Future extension

Deferred-participant queue journalling is designated the preferred first bounded extension.

It SHALL require separate commissioning and acceptance of:

Participant reconstruction.

Join eligibility.

Cancellation state.

Late-result exclusion.

Timeout and freeze semantics.

Governance reauthorisation.

Concurrent recovery is not authorised by this disposition.

8. D-6: Governance and Memory Budgets

Determination

CURRENT-GOVERNANCE REAUTHORISATION ADOPTED.

Recovered execution SHALL re-enter through the existing governance mechanisms.

Previously granted permissions SHALL NOT automatically remain valid.

Memory-operation budgets

The Authority determines:

Current governance policy SHALL be re-evaluated.

Prior attributable resource consumption SHALL remain recorded.

Recovery SHALL NOT silently reset cumulative usage.

Remaining allowances SHALL be reconciled against the current applicable policy.

Where prior usage cannot be reliably established, recovery SHALL fail closed.

Delta semantics

The successor commission SHALL define the precise accounting mechanism for:

Previously consumed memory operations.

Current policy limits.

Remaining allowances.

Recovery-attributable operations.

Budget exhaustion.

No stored budget allocation shall be treated as an enduring grant of authority.

The detailed accounting mechanism remains an implementation-design gate, not permission to weaken existing governance.

9. D-7: Future Commissioning Destination

Determination

CHORAIS RUNTIME RESILIENCE SUCCESSOR TRANCHE ADOPTED AS THE FUTURE DESTINATION.

The Authority determines that execution recovery warrants a separately commissioned runtime-resilience activity.

It SHALL NOT be absorbed into:

WS3-D.

WS-5 Persona Execution.

WS-6 Cluster Cognition.

ECOS-J Plugin Formalisation.

Future concern

RC-WS3D-1: Execution Checkpointing, Rehydration and Failure Recovery

Status:

OPEN, DEFERRED TO RUNTIME RESILIENCE COMMISSIONING.

The existing MVP residual-concerns register entry R-24 SHALL remain traceable.

Zed SHALL reconcile the future destination with Fugue's authoritative future-concern conventions before creating any new record.

No duplicate concern shall be created.

Commissioning boundary

This disposition establishes the destination but does not open the successor tranche.

Its identifier, implementation scope and schedule require separate Authority commissioning.

10. Existing ADR Compatibility

The Authority confirms the following architectural relationships.

10.1 ADR-0113

ADR-0162 SHALL consume the existing Execution Memory doctrine.

In particular:

Recovery facilities persist through Provider Memory.

Execution Memory does not become Provider Memory.

Execution-private identities remain distinct from shared memory spaces.

Rehydrated state undergoes governance revalidation.

Continuity classifications are derived, not assigned arbitrarily.

ADR-0113 remains binding.

10.2 CAND-0144

CAND-0144 remains an independent candidate.

The Authority recognises its runtime-state preservation classification as an architectural compatibility watch-item.

ADR-0162 SHALL establish persistence authority for the checkpoint facility only.

It SHALL NOT generally reclassify all runtime state as durable or authoritative.

Any eventual promotion of CAND-0144 SHALL preserve this distinction.

10.3 ED-15

ED-15 remains a separate federation proof-boundary concern.

ADR-0162 does not resolve, absorb or supersede it.

The existing TOC-ECOS-01 constraint remains binding.

These compatibility relationships are supported by the candidate quality review.

11. Binding Recovery Safety Principles

The Authority adopts the following principles.

REC-P1: Persistence is not checkpointing.

REC-P2: Replay is not recovery.

REC-P3: Restart does not imply idempotence.

REC-P4: Rehydrated state confers no execution authority.

REC-P5: External side effects must not be repeated without an accepted safety or reconciliation contract.

REC-P6: Incompatible checkpoints fail closed.

REC-P7: Recovered execution preserves attributable provenance.

REC-P8: Concurrent recovery must preserve participant identity and join eligibility before it can be authorised.

These principles SHALL govern subsequent recovery implementation commissions.

12. Future Acceptance Requirements

The Authority adopts the REC-01..REC-14 test family as the minimum future conformance baseline.

Gate	Required outcome

REC-G1	Safe stage-boundary suspension

REC-G2	Durable checkpoint

REC-G3	Independent-process rehydration

REC-G4	Correct resume position

REC-G5	Completed-output preservation

REC-G6	Interrupted-stage classification

REC-G7	Side-effect safety

REC-G8	Governance reauthorisation

REC-G9	Execution identity continuity

REC-G10	Checkpoint compatibility

REC-G11	Replay attribution

REC-G12	Explicit unsafe-recovery refusal

Additional mandatory controls

The future implementation SHALL demonstrate:

Rejection of checkpoints with incompatible schema versions.

Rejection of mismatched execution-plan digests.

Refusal when required provenance is missing.

Refusal when prior resource consumption cannot be established.

Refusal of unsafe non-idempotent invocation repetition.

Refusal of checkpointing with outstanding deferred participants.

No disclosure of restricted checkpoint contents.

No bypass of current governance.

These tests are specified, not yet demonstrated.

13. ADR Promotion and Preservation

The Authority authorises controlled promotion of:

CAND-0162

to:

docs/adr/ADR-0162

under the established ADR lifecycle.

Required procedure

Zed SHALL:

Verify the current candidate and accepted ADR numbering state.

Confirm no identifier collision.

Preserve the original candidate.

Record this ratification disposition.

Incorporate D-1..D-7 into the accepted ADR text.

Preserve the conditions and exclusions in §§4–12.

Record the accepted ADR status.

Update the authoritative ADR index.

Preserve the candidate's review and revision history.

Record resulting file digests and promotion evidence.

Mandatory distinction

The promoted ADR establishes architectural authority.

It does not grant permission to modify runtime code.

No recovery implementation may begin without a separate commission.

14. Continuing Programme Restrictions

The Authority confirms:

WS-1 remains closed.

WS-4 remains closed.

WS3-A/B/C remain accepted.

WS3-D implementation acceptance remains separately governed.

WS-3 closure remains pending its preservation requirements.

WS-5 remains unopened.

All thirteen standing pauses remain in force.

R-17-6 concern preservation remains binding.

Existing XM8 preservation obligations remain unchanged.

No recovery implementation is authorised.

No remote Git push is authorised.

15. Recording Direction

Zed SHALL:

Record this disposition verbatim in the appropriate programme history.

Promote CAND-0162 through the accepted ADR lifecycle.

Record D-1..D-7 as binding architectural determinations.

Preserve the candidate's original evidence and status history.

Update the accepted ADR index.

Preserve RC-WS3D-1 as OPEN.

Reconcile its proposed Runtime Resilience destination with Fugue future-concern records.

Update the MVP residual-concerns register additively.

Preserve the REC-01..REC-14 acceptance family.

Record the completed ratification and promotion evidence.

Leave Runtime Resilience implementation unopened.

Leave WS-5 unopened.

No historical evidence SHALL be retrospectively rewritten.

16. Final Authority Determination

The Authority determines:

D-1: Stage-boundary checkpointing is ADOPTED.

D-2: Execution-private, durable Provider-Memory-backed checkpoint persistence is ADOPTED, subject to lifecycle and retention controls.

D-3: ExecutionIdentity wiring and recovery-event lineage are ADOPTED.

D-4: Dual-mechanism side-effect protection is ADOPTED WITH CONDITIONS.

D-5: Concurrent recovery is EXCLUDED FROM MINIMUM VIABILITY.

D-6: Governance reauthorisation and cumulative-budget reconciliation are MANDATORY.

D-7: A separate Chorais Runtime Resilience successor tranche is the ADOPTED FUTURE DESTINATION.

D-8: CAND-0162 is RATIFIED WITH CONDITIONS.

D-9: Controlled promotion to ADR-0162 is AUTHORISED.

D-10: RC-WS3D-1 remains OPEN, with future implementation ownership preserved.

D-11: REC-01..REC-14 are adopted as future acceptance requirements.

D-12: No recovery implementation is authorised.

D-13: WS-3 closure and WS-5 commissioning remain separately reserved.

17. Sign-off

Authority: figurativelycthulhu
Disposition: CAND-0162 RATIFIED WITH CONDITIONS
Accepted ADR: ADR-0162
Minimum viable model: STAGE-BOUNDARY CHECKPOINTING
Recovery storage: EXECUTION-PRIVATE, DURABLE PROVIDER-MEMORY-BACKED FACILITY
Recovery identity: FRESH RUN ID, EXPLICIT RECOVERY LINEAGE
Side-effect protection: IDEMPOTENCY KEYS AND INVOCATION JOURNAL, SUBJECT TO CONTRACTUAL SAFETY
Concurrent recovery: NOT AUTHORISED
Future destination: CHORAIS RUNTIME RESILIENCE
Implementation: NOT AUTHORISED

End of Authority Ratification Disposition.

AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01

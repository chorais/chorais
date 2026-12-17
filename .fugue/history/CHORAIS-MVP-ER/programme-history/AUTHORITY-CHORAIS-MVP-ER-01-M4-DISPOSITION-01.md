# AUTHORITY-CHORAIS-MVP-ER-01-M4-DISPOSITION-01

WS6-C Milestone M4: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Milestone: M4, R-28 Multiple-Output Materialisation
Disposition: GREEN, ACCEPTED. CONTINUE TO M5.

1. M4 Implementation Acceptance

The Authority accepts the implementation evidenced in WS6C-M4-R28-MULTIPLE-OUTPUT-IMPLEMENTATION-REPORT-01.md.

Acceptance area	Result
M4 unit tests	28 PASS
WS6-B compatibility tests	39 PASS
Targeted regression	1,519 passed, 42 subtests
Certified-surface compliance	PASS
XM8 unexplained drift	Zero
Registry modifications	None
Consensus-engine wiring	None

The Authority accepts:

Runtime-local Option R materialisation.
Authored minimum/maximum cardinality enforcement.
Per-document strict parsing and CIET validation.
Typed, ordered, zero-based multiple outputs.
Alias-indexed downstream consumption.
Explicit whole-invocation failure on invalid materialisation.
Preservation of existing single-output behaviour.

M4: ACCEPTED WITHOUT BLOCKING CONDITIONS.

R-28 remains OPEN pending final implementation acceptance.

2. Implementation Determinations

The Authority acknowledges and accepts the nine disclosed determinations in the M4 report.

A. Default cardinality

Multiple mode without authored bounds defaults to:

Minimum: 1.
Maximum: Unbounded.

Authored constraints take precedence.

B. Multiplicity declaration

An isolated io_multiplicity declaration remains inventory-only.

Multiple-output execution requires the accepted io_schema.outputs.multiplicity contract.

Conflicting declarations fail explicitly.

C. Strict document-set parsing

Trailing prose after a multiple-document set fails explicitly.

Existing single-output tolerance remains unchanged.

D. Output identity

The primary unaliased entry retains index-zero identity.

The alias-keyed view exposes the full ordered output set.

E. Failure taxonomy

Existing parse/schema errors remain authoritative, with output-index attribution.

The new cardinality error is accepted:

runtime.stage.persona_output_cardinality_failed

F. WS6-B B-G13 succession

The previous unsupported-multiplicity gate is superseded by the accepted M4 implementation.

Historical WS6-B evidence remains unchanged.

G. Interim journal representation

The current one-record-per-invocation journal representation is accepted as temporary.

M5 SHALL establish the approved per-document identity and replay contract.

H. Materialisation classification

cardinality_validated_materialisation is determined by execution mode, not merely the number of returned documents.

I. Ledger correction

The additive correction of the M3-2 effective_builder.py digest is acknowledged.

The final preservation reconciliation SHALL use independently recomputed digests rather than relying solely on interim entries.

3. XM8 Preservation

The Authority accepts M4-1..M4-4 as attributable interim drift.

The Executor reports:

Seven pinned-surface discrepancies.
All seven matched to the authorised ledger.
Zero unexplained drift.
Manifest unchanged.
Membership: 399.

No XM8 re-freeze is authorised at this checkpoint.

4. M5 Implementation Authority

The Authority explicitly directs CONTINUE TO M5.

M5 is designated a high-scrutiny checkpoint because it extends the accepted EMR identity, integrity and replay contracts.

Zed SHALL proceed with the authorised Group C surfaces:

chorais/runtime/accepted_output_journal.py
chorais/runtime/replay_contract.py
chorais/runtime/replay_harness.py

The existing authorised stage_executor.py integration may be modified only where necessary to connect the accepted M4 output set to the M5 journal and replay contracts.

5. Mandatory M5 Requirements
A. Per-document identity

Accepted-output records SHALL distinguish:

member_id
output_index


The implementation SHALL preserve:

Canonical persona identity.
Authored alias provenance.
Execution and stage identity.
Existing schema identity.
Resolution-event attribution where available.
B. Journal integrity

Zed SHALL demonstrate:

Canonical-JSON SHA-256 integrity.
Same identity/same digest idempotency.
Same identity/different digest conflict.
Deep-copy isolation.
Execution-scope isolation.
Explicit tamper rejection.
No silent record overwrite.
C. Collective-result journalling

M5 SHALL establish a journalled collective-result record containing:

Member identities.
Accepted output references.
Decision procedure.
Selected outcome.
Governance eligibility evidence.
Collective provenance.
D. Recorded replay

Replay SHALL:

Resolve the recorded member and output identity.
Verify journal integrity.
Revalidate governance before reuse.
Preserve the recorded typed output.
Preserve alias-indexed references.
Make zero provider calls.
Avoid Registry rediscovery.
Reject missing or mismatched records explicitly.
Preserve historical legacy-record interpretation.
E. Backward compatibility

Existing member-level journal and replay behaviour SHALL remain compatible.

No historical record may be silently reinterpreted or migrated.

6. M5 Acceptance Evidence

At completion, Zed SHALL demonstrate:

Multiple outputs journalled with distinct indices.
Alias/member identity continuity from PPRST through runtime, journal and replay.
Successful collective-result journalling.
Tamper and conflict negative paths.
Missing-member and missing-output replay failures.
Zero-provider-call recorded replay.
Legacy single-output replay compatibility.
No Registry or consensus-engine modification.
Zero unexplained XM8 drift.

The Executor SHALL run targeted EMR, WS6-C and relevant integration tests.

The complete unit suite is not required at this checkpoint unless behavioural remediation creates a separate regression obligation.

7. M5 Authority Checkpoint

At M5 completion, Zed SHALL return:

WS6C-M5-COLLECTIVE-EMR-REPLAY-IMPLEMENTATION-REPORT-01.md

The report SHALL include:

Exact journal schema changes.
Identity-tuple changes.
Replay selection contract.
Legacy compatibility evidence.
Integrity and negative-path results.
Targeted regression counts.
Certified-surface attribution.
XM8 interim drift reconciliation.
Outstanding concerns and qualifications.
Recommendation for M6.

M6 SHALL NOT COMMENCE WITHOUT AN EXPLICIT AUTHORITY CONTINUE DIRECTION.

Final Authority Determination

M4: ACCEPTED, GREEN
M5: AUTHORISED TO COMMENCE
M6–M7: NOT YET RELEASED
R-28: OPEN PENDING FINAL ACCEPTANCE
XM8: 399 MEMBERS, LOCKED
Consensus: UNWIRED
WS6-D: COMMITTED, UNOPENED
Remote push: NOT AUTHORISED

Authority: figurativelycthulhu

End of M4 Authority Checkpoint.

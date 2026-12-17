# AUTHORITY-CHORAIS-MVP-ER-01-M5-DISPOSITION-01

# WS6-C Milestone M5: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Milestone: M5, Collective Provenance, EMR and Replay
Disposition: GREEN, ACCEPTED. CONTINUE TO M6.

1. M5 Implementation Acceptance

The Authority accepts the implementation evidenced in WS6C-M5-COLLECTIVE-EMR-REPLAY-IMPLEMENTATION-REPORT-01.md.

Acceptance area	Result
M5 unit tests	23 PASS
EMR and runtime regression	415 passed, 4 subtests
Chord, Scena and integration	1,246 passed, 38 subtests
Combined targeted regression	1,661 passed, 42 subtests, zero failed
Certified-surface compliance	PASS
XM8 unexplained drift	Zero
Registry modifications	None
Consensus-engine wiring	None

M5 is accepted without blocking conditions.

2. EMR Identity and Replay Determination

The Authority accepts the additive journal and replay contract.

Record versions
Version 1: Legacy records without per-document identity.
Version 2: Aliased single-output and multiple-output records carrying output-index identity.

Alias-only parallel-action carriage remains version 1.

Per-document identity

The accepted identity dimensions are:

member_id
output_index

The implementation preserves canonical persona identity and authored-alias provenance.

Collective-result identity

The accepted collective-result key is:

(execution_id, stage_id, decision_procedure)

This establishes one accepted collective decision per stage and procedure within an execution.

The Authority acknowledges that a second differing result under the same identity must produce an explicit journal conflict.

Integrity

The Authority accepts the demonstrated:

Canonical-JSON SHA-256 integrity.
Idempotent duplicate writes.
Explicit conflicting-write rejection.
Deep-copy isolation.
Execution-scope isolation.
Tamper rejection.
Exact per-document replay identity.
Zero-provider-call replay.
No Registry rediscovery.
Legacy record compatibility.

3. M5 Implementation Determinations

The Authority acknowledges and accepts the eight disclosed determinations.

A. Record-version derivation: Version 2 is selected when per-document output-index identity is present.

B. Alias-only carriage: Provenance without a logical member ID does not create a new output identity.

C. Collective identity: The accepted three-part tuple excludes invocation index.

D. M4 journal succession: Per-document records supersede the interim representation for aliased single and multiple-output execution. Legacy unaliased records remain unchanged.

E. Resolution attribution: The stable logical member ID provides the recorded resolution attribution. No separate resolution-event identifier is required for M5.

F. Read-side boundary: Collective-result lookup APIs are accepted, but collective replay consumption is not yet wired.

G. Deep-copy contract: Write-time freezing and isolated handed-out copies are accepted. The authoritative stored record remains the return value.

H. EMJ-W12: The additive test-pin update is accepted as attributable preservation work.

Continuing qualification

Durable restart after process termination is not established by this milestone.

The accepted journal remains in-memory. M5 demonstrates recorded-result replay and integrity, not durable crash recovery.

4. XM8 Preservation

The Authority accepts M5-1..M5-6 as attributable interim drift.

The Executor reports:

Nine pinned-surface discrepancies.
All nine matched to the authorised ledger.
Zero unexplained drift.
Manifest unchanged.
Membership: 399.

No XM8 re-freeze is authorised.

5. M6 Implementation Authority

The Authority explicitly directs CONTINUE TO M6.

M6 SHALL implement the previously authorised runtime-local deterministic agreement procedures.

Authorised procedures
first_non_empty, retained as the compatibility default.
unanimous_agreement.
majority_agreement.

These operate over validated, explicitly comparable typed decision fields.

Mandatory requirements

Zed SHALL:

Resolve the authored decision procedure explicitly.
Preserve existing first_non_empty behaviour.
Determine eligible participants after governance and failure exclusions.
Enforce deterministic typed equality.
Apply unanimity and majority thresholds as authorised.
Preserve explicit abstention and dissent evidence.
Distinguish disagreement from refusal and failure.
Produce explicit non-success for insufficient agreement.
Preserve selected member/output attribution.
Journal the resulting collective decision under the accepted M5 identity contract.
Preserve the existing WS-3 binding semantics.
Reject unsupported procedures explicitly.

Prohibited behaviour

M6 SHALL NOT introduce:

Chairman or privileged Arbiter authority.
Institutional voting.
Weighted votes.
Blocking veto.
Consensus-engine wiring.
Registry modification.
General Candidate Selection Process execution.
Predicate evaluation.
Mesh recovery or rebinding.

6. Mandatory M6 Acceptance

Zed SHALL demonstrate:

Unanimous agreement succeeds only when the authored agreement conditions are satisfied.
Majority agreement requires a strict majority.
Ties and insufficient participation produce explicit non-success.
Abstentions follow the accepted contract.
Failed and refused members cannot influence agreement.
Genuine dissent is attributable.
Non-selection is not misclassified as dissent.
No silent fallback to first_non_empty.
Decision evidence remains deterministic.
Collective journalling records the actual decision procedure.
Existing WS6-A/B behaviour remains compatible.
Zero unexplained XM8 drift.

Important integration requirement

Because M5 introduced collective-result journalling before additional decision procedures existed, M6 SHALL demonstrate that the journalled decision outcome matches the actual selected agreement result.

A successful agreement must not be journalled as a first_non_empty decision.

7. M6 Checkpoint Requirements

At M6 completion, Zed SHALL return:

WS6C-M6-GOVERNED-AGREEMENT-IMPLEMENTATION-REPORT-01.md

The report SHALL include:

Implemented procedure contract.
Eligibility and governance rules.
Typed comparison semantics.
Abstention and dissent representation.
Success and non-success evidence.
Collective journal integration.
Targeted regression counts.
Certified-surface attribution.
XM8 interim drift reconciliation.
Remaining concerns and qualifications.

The complete unit suite remains scheduled for implementation completion, not this checkpoint.

M7 SHALL NOT COMMENCE WITHOUT AN EXPLICIT AUTHORITY CONTINUE DIRECTION.

Final Authority Determination

M5: ACCEPTED, GREEN
M6: AUTHORISED TO COMMENCE
M7: NOT YET RELEASED
R-28: OPEN PENDING FINAL ACCEPTANCE
XM8: 399 MEMBERS, LOCKED
Consensus: UNWIRED
WS6-D: COMMITTED, UNOPENED
Remote push: NOT AUTHORISED

Authority: figurativelycthulhu

End of M5 Authority Checkpoint.

---
Filing note (Executor, 2026-12-17): recorded verbatim from the Authority disposition text; repository HEAD `6217047b…` unchanged, working tree intentionally dirty (no commits, no push); manifest `tests/fixtures/mvp/lockdown_manifest.json` independently recomputed SHA-256 `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` / membership 399 / X.M.8 LOCKED — exact match at filing.

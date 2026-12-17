# AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-OPENING-ACCEPTANCE-01

Recorded VERBATIM on receipt, before any verification, selection or implementation act (per commission §14 and established programme practice). Additive programme-history record. No historical document rewritten.

---

AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-OPENING-ACCEPTANCE-01
Authority Disposition: EMR-II Opening Acceptance and Implementation Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Work unit: EMR-II, Accepted-Output Replay Read-Side
Classification: Opening assessment acceptance and implementation direction
Status: DRAFT FOR AUTHORITY ISSUE

1. Evidence acceptance

The Authority ACCEPTS EMRII-D1..D12.

EMRII-O01..O12: 12/12 PASS.

The Authority confirms:

EMR-I implementation has been accepted.
EMR-I XM8 preservation is complete.
The current replay architecture has been inspected.
Replay identity and journal-selection requirements have been assessed.
The S-1/S-2 boundary is established.
Governance re-entry and failure semantics are specified.
Certified-surface impacts are identified.
Existing replay regression populations are inventoried.

The accepted XM8 baseline is:

7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035

Membership: 398.

2. Architectural determination

The Authority adopts EMR-II-A: same-process journal-backed replay as the next bounded implementation stage.

The implementation SHALL:

Select previously accepted outputs.
Preserve typed values.
Revalidate governance.
Avoid provider reinvocation.
Fail explicitly on missing or invalid records.
Preserve existing replay simulation.
Distinguish reuse from generation.
3. Replay identity

The Authority accepts the proposed deterministic selection dimensions:

(scena_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity)

These SHALL be reconciled with the existing EMR-I identity tuple.

The process-local executor-instance anchor SHALL NOT become the replay identity.

4. R-A/R-B determination

R-B: Verify whether the original execution identity can be recovered from identity_chain.execution_identity_events.

R-A: Adopt explicit journal carriage as the preferred fallback if R-B cannot satisfy the accepted selection and isolation requirements.

No frozen identity model change is authorised.

5. Durability

S-1: Same-process reuse only.

S-2: Durable storage reserved for separate commissioning.

No Replay-Survivable or cross-restart claim is authorised.

6. Governance

ADR-0113 conditions C-1..C-4 remain binding.

Journal consumption SHALL occur after governance revalidation.

ADR-0162 recovery remains excluded.

7. Fugue-Fast direction

The Authority directs Zed to apply the ratified FM-M7 Fugue-Fast Operational Model wherever compatible with this commission.

Routine, already-authorised implementation and validation steps SHOULD be consolidated.

Authority returns SHALL occur at:

A binding stop condition.
An unexpected scope or governance conflict.
A required separate preservation act.
Final implementation acceptance.

No additional discretionary review gate is created.

8. Final determination

EMR-II OPENING: ACCEPTED.

EMR-II-A: SELECTED FOR BOUNDED IMPLEMENTATION.

R-B VERIFICATION: MANDATORY FIRST STEP.

R-A: PREFERRED FALLBACK.

S-2: RESERVED.

ADR-0162: EXCLUDED.

FUGUE-FAST: APPLY WHERE GOVERNANCE-PERMITTED.

EMR-II IMPLEMENTATION: REQUIRES THE COMMISSION BELOW.

Authority: figurativelycthulhu

End of Opening Acceptance.

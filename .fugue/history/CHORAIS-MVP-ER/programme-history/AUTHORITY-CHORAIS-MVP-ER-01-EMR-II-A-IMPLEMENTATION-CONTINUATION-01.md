# AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-IMPLEMENTATION-CONTINUATION-01

## Authority Direction: EMR-II-A Implementation Continuation

- **Recorded:** 2026-12-16 (verbatim on receipt)
- **Authority:** figurativelycthulhu
- **Executor:** Zed
- **Tranche:** CHORAIS-MVP-ER-01
- **Classification:** Execution continuation under existing commission
- **Disposition:** PROCEED
- **Governing instruments:** AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-OPENING-ACCEPTANCE-01; AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-REPLAY-IMPLEMENTATION-01

---

Authority: figurativelycthulhu
Executor: Zed
Tranche: CHORAIS-MVP-ER-01
Classification: Execution continuation under existing commission
Disposition: PROCEED

1. Design confirmation

The Authority confirms:

R-B: REJECTED for this implementation. The identity chain cannot distinguish repeated executions of the same Scena.
R-A: ADOPTED. Explicit journal carriage is the implementation mechanism.
S-1: Execution-scoped, same-process storage only.
S-2: Durable storage remains reserved.
ADR-0113: Conditions C-1..C-4 remain binding.
ADR-0162: Recovery and checkpointing remain excluded.

No new identity model is authorised.

2. Implementation authority

Zed SHALL proceed within the two previously authorised surfaces:

Surface	Permitted work
chorais/runtime/replay_contract.py	Additive journal carriage and compatible failure representation
chorais/runtime/replay_harness.py	Post-admissibility journal consumption and reuse provenance

The existing EMR-I journal implementation SHALL remain authoritative.

The requested EMJ-W12 clause adjustment may be made only if it is a test-contract clarification consistent with the accepted EMR-I interface. It must not silently weaken the existing assertion or expand the journal's public API.

3. Mandatory execution

Zed SHALL complete:

R-A journal carriage.
Deterministic accepted-output selection.
Governance revalidation before consumption.
Typed-value reuse without provider reinvocation.
Explicit missing, corrupted and incompatible-record failures.
Original provenance preservation.
Distinct reuse-event attribution.
Existing outcome-only simulation compatibility.
EMJ-R01..R12.
E2E-J1..J6.
Targeted regression and XM8 reconciliation.
EMRII-A-D1..D12.

4. Fugue-Fast execution

One consolidated implementation and evidence return is preferred.

Zed should complete the authorised implementation, targeted tests, preservation checks and recording in one continuous cycle.

Intermediate Authority returns are required only if:

A stop condition is triggered.
An excluded certified surface requires modification.
A frozen contract requires an incompatible change.
Governance revalidation cannot be preserved.
An unexplained XM8 discrepancy appears.
A new storage or recovery capability becomes necessary.

5. Preservation

The accepted XM8 manifest remains:

7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035

Membership remains 398.

Zed SHALL maintain attributable interim drift entries and prepare the consolidated re-freeze request.

No manifest modification or re-freeze execution is authorised.

6. Recording

Zed SHALL complete the outstanding additive session-log and active-tranche entries for the EMR-II instruments, then record the implementation evidence under the existing FM-M8 lifecycle.

No unrelated working-tree changes may be included.

Final Authority Determination

EMR-II-A: PROCEED.

R-A EXPLICIT JOURNAL CARRIAGE: CONFIRMED.

R-B: DISQUALIFIED ON VERIFIED IDENTITY EVIDENCE.

FUGUE-FAST: ONE CONSOLIDATED EXECUTION CYCLE.

EMJ-R01..R12 AND E2E-J1..J6: MANDATORY.

XM8 RE-FREEZE: PREPARATION ONLY.

EMR-II ACCEPTANCE: AUTHORITY-RESERVED.

WS-5: REMAINS CLOSED.

WS-6 / WS-7: NOT OPENED.

THIRTEEN STANDING PAUSES: IN FORCE.

REMOTE PUSH: NOT AUTHORISED.

Authority: figurativelycthulhu

End of Authority Direction.

---

**Recorded by Zed on receipt. Pre-edit verification at recording time (Phase I-0 evidence):**

- HEAD: `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged)
- XM8 manifest SHA-256: `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035` — MATCH, membership 398 — MATCH
- `chorais/runtime/replay_contract.py`: `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` — MATCHES commission pre-change pin
- `chorais/runtime/replay_harness.py`: `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` — MATCHES commission pre-change pin
- `chorais/runtime/accepted_output_journal.py`: `7ec23744359226ca5b63dc183259ca4c936b2289f5f5f1b6d3ba25499d0b221a` — matches EMRII-O inventory (unpinned, untouched)
- `chorais/natos/execution_identity.py`: `542c40a8e6317d2aff9516ed1e4bd9e356962c4c76206e638e593e8fc3b08d3e` (unpinned, untouched)
- R-B disqualification and R-A selection: verified this session (identity-chain evidence recorded in EMRII-A-D1)
- No behavioural implementation performed before this recording.

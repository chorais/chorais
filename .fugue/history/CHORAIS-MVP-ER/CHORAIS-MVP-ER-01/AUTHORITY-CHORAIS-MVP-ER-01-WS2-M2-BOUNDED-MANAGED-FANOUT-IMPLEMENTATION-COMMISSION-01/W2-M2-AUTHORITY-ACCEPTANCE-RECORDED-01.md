# W2-M2 AUTHORITY ACCEPTANCE — RECORDED 01

**Instrument reviewed:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01`
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2, Cognitive Orchestration Realisation` · **Milestone:** `W2-M2, Bounded Managed-Path Fan-Out`
**Authority:** `figurativelycthulhu` · **Recorded verbatim by:** Zed (FM-M7 Fugue-Fast) · **Date recorded:** 2026-12-22

---

Authority Review: WS-2 W2-M2 Milestone Return

Programme: CHORAIS-MVP-ER-01
Workstream: WS-2, Cognitive Orchestration Realisation
Milestone: W2-M2, Bounded Managed-Path Fan-Out
Authority: figurativelycthulhu

Disposition: GREEN / ACCEPT W2-M2 WITH RECORDED QUALIFICATIONS / STOP BEFORE W2-M3

## 1. Acceptance determination

The Authority ACCEPTS W2-M2 against the issued commission and its 12 acceptance gates, based on the executor's submitted evidence.

The following are accepted:

- AC-01 through AC-12: GREEN.
- 34 test-matrix cases: All dispositioned, including the justified I03 substitution.
- Regression: 1,326 passed, 76 subtests passed, three standing attributed failures.
- New failures: Zero.
- Unexplained drift: Zero.
- Implementation: Confined to the existing managed cluster executor.
- Preservation: Protected surfaces, governance restrictions and successor boundaries unchanged.

The implementation successfully establishes actual concurrent managed-path execution using the existing WS-4 ParallelCoordinator, with deterministic post-join ordering and unchanged first_non_empty arbitration.

W2-M2 is accepted as implemented.

## 2. Accepted qualifications

Four qualifications must remain visible in the milestone record.

| ID | Qualification | Authority treatment |
|---|---|---|
| W2-M2-Q1 | Three standing regression failures, C-1/C-2/C-3 | Carry unchanged |
| W2-M2-Q2 | Managed execution remains deadline-free | Accept within M2 scope; assess deadline policy separately |
| W2-M2-Q3 | Full-unit regression deferred | Require cumulative reconciliation before WS-2 closure |
| W2-M2-Q4 | Concurrent-abort effects may precede post-join failure propagation | Carry as an explicit execution-attribution concern |

### Q4: Concurrent-abort attribution

This is the most important qualification.

Under concurrent execution, another participant may have completed an external effect before an unexpected abort is surfaced during post-join arbitration.

The implementation correctly preserves fail-closed error propagation, but fail-closed propagation is not equivalent to proving that no external effects occurred.

The Authority therefore directs that:

- No completed or potentially completed participant effect be represented as unexecuted.
- Existing accepted-output and replay guarantees remain binding.
- The current behaviour be explicitly documented as a limitation.
- Any proposed remediation receive separate scope and acceptance criteria.

This does not invalidate W2-M2 acceptance, but it must not disappear during W2-M4 integration.

## 3. Recording direction

Zed is authorised to record:

- W2-M2: ACCEPTED / GREEN WITH RECORDED QUALIFICATIONS

The acceptance record shall reference:

- Issuance: fae9bdb0
- Implementation: e9df591b
- Recording evidence: dc93d325
- AC-01 through AC-12
- Complete 34-case test-matrix disposition
- Qualifications W2-M2-Q1 through Q4

The W2-M1 historical count discrepancy and W2-M2 scratch-count reconciliation remain documented without rewriting historical records.

## 4. Next milestone: W2-M3

W2-M3 Strategy and Weight Metadata is the next recommended implementation candidate.

Its commission should be bounded to:

- Preserve declared strategy and weight metadata through managed-path execution.
- Distinguish declared strategy from runtime arbitration behaviour.
- Preserve deterministic attribution and provenance.
- Avoid silently introducing weighted voting, consensus or new arbitration semantics.
- Preserve existing WS6-C/D contracts.
- Include explicit negative tests for unsupported strategy configurations.

W2-M3 must not become an opportunity to redesign the cluster execution engine.

The concurrent-abort attribution concern should be included in the W2-M3 entry assessment for visibility, but remediation should only enter W2-M3 if a separately justified, inseparable dependency is established and authorised.

## 5. Programme status

| Workstream | Status |
|---|---|
| WS-LE | CLOSED / GREEN WITH CARRIED QUALIFICATIONS |
| WS-2 W2-M1 | ACCEPTED |
| WS-2 W2-M2 | ACCEPTED / GREEN WITH QUALIFICATIONS |
| WS-2 W2-M3 | NOT RELEASED |
| WS-2 W2-M4 | NOT RELEASED |
| INC-5 | NOT RELEASED |
| CLE | OPEN / DESIGNED / RATIFIED / NOT STARTED |
| MVP-ER-01 | OPEN |

## Final Authority Disposition

ACCEPT W2-M2.

AUTHORISE recording of milestone acceptance.

AUTHORISE preparation of the bounded W2-M3 commission.

DO NOT RELEASE W2-M3 IMPLEMENTATION THROUGH THIS DISPOSITION.

The managed execution path now has the two essential foundations established by W2-M1 and W2-M2:

1. Reliable declared cognition and real cluster execution.
2. Bounded concurrent fan-out with deterministic result projection.

The next task is to establish the remaining strategy and weight attribution requirements without changing the already accepted arbitration contracts.

Signed: figurativelycthulhu

---

**Recording note (2026-12-22, Zed):** the Authority's review was delivered together with the operative W2-M3 issuance instrument, which itself releases W2-M3 implementation (AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01, recorded verbatim in this history root). The review's "AUTHORISE preparation of the bounded W2-M3 commission / DO NOT RELEASE W2-M3 IMPLEMENTATION THROUGH THIS DISPOSITION" posture is therefore superseded by the separate, later-signed issuance instrument recorded alongside this acceptance. W2-M2-Q1..Q4 remain carried; none is discharged by the W2-M3 commission (its §1.2 restates them as binding).

— W2-M2 AUTHORITY ACCEPTANCE — RECORDED 01 END —

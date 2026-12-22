# W2-M2 IMPLEMENTATION COMMISSION — DRAFT RECEIVED FROM AUTHORITY — NOT ISSUED

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` (Cognitive Orchestration Realisation, D-REG-1 adjudicated) · **Milestone:** `W2-M2` (bounded managed-path fan-out)
**Authority:** `figurativelycthulhu` · **Executor for recording:** Zed (FM-M7 Fugue-Fast) · **Date recorded:** 2026-12-22
**Status:** **DRAFT — READY FOR AUTHORITY ISSUANCE / NOT ISSUED / NOT EXECUTED**

Recording basis: delivered with the Authority's W2-M1 acceptance review (recorded at `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01/W2-M1-AUTHORITY-ACCEPTANCE-RECORDED-01.md`). Per Authority determination **W2-M1-A7**, only the **preparation** of the W2-M2 implementation commission is authorised; per **W2-M1-A8**, **NO ADDITIONAL MILESTONE IS RELEASED** by that acceptance disposition. The draft text below is recorded verbatim as received; it carries no official instrument ID (the directory label above is a recording placeholder, not an instrument identifier — the ID will be fixed at Authority issuance). **Zed performs no W2-M2 work under this record.**

---

## Draft text (verbatim as delivered)

**W2-M2 Implementation Commission: Draft Complete**

Proposed Authority disposition

AUTHORISE W2-M2 ONLY, SUBJECT TO VERIFIED W2-M1 ACCEPTANCE.

Implementation scope

W2-M2 introduces bounded parallel execution into the managed cognitive-orchestration path.

| Area | Requirement |
|---|---|
| Execution | Reuse WS-4 ParallelCoordinator |
| Concurrency | Enforce existing fan-out ceilings |
| Determinism | Stable post-join ordering |
| Arbitration | Preserve first_non_empty |
| Isolation | Independent worker contexts |
| Timeouts | Existing deadline and cancellation contracts |
| Replay | Preserve zero-call recorded replay |
| Governance | Preserve WS-7 and WS6-C/D guarantees |

Acceptance framework

The commission establishes 12 acceptance gates, AC-01 through AC-12, covering:

Bounded concurrency and coordinator reuse.
Identity, provenance and cognition preservation.
Deterministic result projection.
Sequential-versus-parallel equivalence.
Timeout, cancellation and partial-failure handling.
Real-route integration tests.
Regression and protected-surface preservation.
Local recording and milestone STOP.

Deliverables

W2-M2-D1 through D7, including implementation evidence, concurrency tests, regression results and an independently reviewed milestone return.

Important entry condition

Zed must verify that W2-M1 has been formally accepted and recorded before beginning W2-M2 product changes.

The previous Authority review recommended acceptance, but a recorded acceptance instrument must be established.

Exclusions

No W2-M3/M4 implementation, plugin/tool remediation, CLE activation, new execution engine or distributed Mesh functionality is authorised.

The draft is ready for Authority issuance and delivery to Zed.

Signed: figurativelycthulhu

---

## Recording notes

1. **Entry condition noted, not satisfied by issuance:** the draft's own entry condition requires verified recorded W2-M1 acceptance before any W2-M2 product change. The W2-M1 acceptance record now exists (see the commission directory's `W2-M1-AUTHORITY-ACCEPTANCE-RECORDED-01.md`), but **issuance of this W2-M2 commission remains a separate Authority act** — the draft is recorded exactly as delivered, "ready for Authority issuance", and Zed does not self-issue.
2. **No execution:** no W2-M2 design, code, test or recording work is performed under this record. W2-M3/M4, INC-5, plugin/tool remediation, CLE activation, new execution engines and Mesh distribution all remain excluded.
3. Successor routing preserved: WS-4 `ParallelCoordinator` reuse is in-scope for the eventual commission; WS6-C/D arbitration-vs-consensus and WS-7 error/replay contracts remain binding; W2-M1 carriage contracts remain the accepted baseline W2-M2 builds upon.
4. On issuance, the Authority instrument will be recorded verbatim at its own history directory with its official instrument ID, and execution will begin only under the issued commission with its AC-01..AC-12 gates and W2-M2-D1..D7 deliverables.

— W2-M2 DRAFT RECORD END —

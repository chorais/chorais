# ADR-D4 — Checkpoint and Rehydration Contract

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory contract specification for the PROPOSED candidate. Persist-vs-reconstruct determination per commission §5.

## Contract statement

A checkpoint is the minimum state a **new runtime process** requires to resume a suspended execution from the next eligible stage, without bypassing governance and without misrepresenting interrupted work as completed. Elements below are classified **PERSIST** (must be written into the checkpoint) or **RECONSTRUCT** (derivable in the resuming process from persisted inputs + composition plan).

| # | Element | Class | Basis (verified) |
|---|---------|-------|------------------|
| 1 | Execution identity (`execution_id`, `run_id`, lineage) | **PERSIST** | `natos/execution_identity.py:24–38`; recovered runs allocate fresh `run_id` via `from_existing()` (L91–107); recovery lineage evidenced by recovery events, not `play_id` extension (REC-AD-04) |
| 2 | Composition identity and version | **PERSIST** | Required for plan binding; plan-binding digest is the REC-AD-11 compatibility check |
| 3 | Plan-binding digest + checkpoint schema version | **PERSIST** | REC-AD-11 fail-closed; mismatch ⇒ explicit refusal (REC-G10/G12) |
| 4 | Completed-stage ledger | **PERSIST** | Written only on stage completion (REC-AD-05); the definitive completed/interrupted classifier |
| 5 | Interrupted-stage record | **PERSIST** | Identity of the stage in flight at suspension; classifies it as interrupted (REC-G6) |
| 6 | Pending stages | **RECONSTRUCT** | Derived from the composition plan (`plan.transition_graph`) minus the completed ledger |
| 7 | Accumulated stage outputs | **PERSIST** (via RuntimeState + reserved keys) | Nine RuntimeState fields (`runtime_classes.py:468–490`) + seven WS3A reserved keys (`stage_executor.py:75–84`) constitute the accumulated-output estate |
| 8 | Join evidence (completed joins) | **PERSIST** | Recorded per completed stage; REC-G9 requires its preservation |
| 9 | Deferred-participant queue | **PERSIST the guard, not the queue** (minimum viability) | Checkpoint SHALL NOT be taken while the queue is non-empty — explicit refusal (REC-AD-08 option b); queue-journaling is the named first bounded extension (option c) |
| 10 | Memory references | **RECONSTRUCT** (re-resolve) | Re-resolved through the boundary (`boundary.py:24–26` P3 doctrine); continuity classes bound what survives restart; checkpoint namespace execution-private per ADR-0113 P2 |
| 11 | Governance context | **RECONSTRUCT (re-derive)** — persisted only as a reference | REC-P4: rehydrated state confers no authority; budgets re-derived per-request (`memory_adapter.py:245–262`); REC-AD-10 |
| 12 | Replay/provenance anchors | **PERSIST** | Digest anchors linking the checkpoint to execution evidence; REC-AD-12 / REC-G11 |
| 13 | External side-effect status | **PERSIST** (invocation journal, bounded) | Stage-boundary invocation journal + tool-boundary idempotency keys from `(execution_id, stage_id, invocation_index)` (`runtime_classes.py:493–500`); mid-stage invocations of an interrupted stage are detectable only at the tool boundary (REC-AD-07) |
| 14 | Current stage pointer | **RECONSTRUCT** | Next eligible stage = first plan stage not in the completed ledger |

## Rehydration procedure (PROPOSED)

1. New process loads the checkpoint; validates schema version and plan-binding digest — fail closed on mismatch (REC-P6).
2. Reconstructs the pending-stage set from plan + completed ledger; rejects if a deferral guard is set (REC-AD-08).
3. Allocates identity via `from_existing()` — inherited lineage, fresh `run_id`; records a recovery event (REC-AD-04).
4. Re-resolves memory references through the boundary under current governance (REC-AD-09); re-derives `__memory_ops__` budgets (REC-AD-10).
5. Resumes at the next eligible stage; interrupted stages restart from their beginning under REC-AD-06/REC-P3, with REC-AD-07 mechanisms as the sole mid-stage side-effect protection.

## Explicit non-claims

- A stored memory value is not a checkpoint (REC-P1).
- Replay evidence does not constitute a resumable checkpoint (REC-P2).
- Nothing here authorises implementation. All classes above are PROPOSED for the candidate, subject to Authority ratification.

**Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. No implementation performed.

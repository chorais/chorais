# ADR-D5 — Governance and Side-Effect Safety Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory assessment of commission §6. The governing principle: **a previously authorised operation does not automatically remain authorised when execution resumes.**

## Governance integrity requirements — status

| Requirement (commission §6) | Candidate disposition | Assessment |
|---|---|---|
| Recovery does not bypass current governance | REC-AD-10: mandatory re-derivation of governance on resumption, per the per-request model (`memory_adapter.py:245–262` — governance evaluated at each request, not held as durable authority). | **Satisfied structurally.** The per-request model is the natural re-derivation point; no durable-authority path exists to bypass. |
| Checkpoints validated under an accepted trust contract | REC-AD-11: schema version + plan-binding digest; fail closed on incompatibility (REC-P6). | **Satisfied at minimum viability**; authentication of checkpoints beyond digest/plan compatibility (e.g. tamper-evidence of the store itself) is an open hardening item the candidate should inherit into the resilience successor. |
| Rehydrated values retain provenance | REC-AD-12 + replay/digest anchors persisted (ADR-D4 #12). | **Satisfied.** |
| Restricted state is not disclosed | Boundary doctrine (`boundary.py:24–26`): restored values re-enter only through governance re-validation; execution-private namespace (ADR-0113 P2). | **Satisfied.** |
| Repeated external actions prevented, reconciled or explicitly refused | REC-AD-07: tool-boundary idempotency keys + stage-boundary invocation journal; REC-P5 refuses uncontracted repetition. | **Bounded and honest**: mid-stage protection exists only at the tool boundary and only where tools honour the key contract; remainder explicitly declared out of minimum viability. |
| Unsafe restart fails closed | REC-P6 + REC-AD-08 deferral guard + REC-AD-11 mismatch refusal (REC-G12). | **Satisfied.** |
| Incompatible checkpoints rejected | REC-AD-11 (above). | **Satisfied.** |
| Replay is not mistaken for recovery | REC-P2; REC-AD-04/12 lineage separation; `REPLAY_SURVIVABLE` deliberately absent from continuity classes (`boundary.py:208–218`). | **Satisfied — and structurally reinforced** by the continuity-class design. |
| Rehydrated state confers no execution authority | REC-P4. | **Satisfied.** |

## Open governance item

**`__memory_ops__` budget and delta semantics (REC-AD-10 remainder)** — UNRESOLVED in the candidate, correctly flagged. Recommendation (ADR-D2): a recovered execution re-derives its `__memory_ops__` budget from the **current** governance configuration; inheriting a stored allocation is not recommended (violates REC-P4). Delta semantics (whether a recovered run's budget resets, resumes or is prorated) is a genuine Authority determination requiring a governance-policy decision — it cannot be settled by evidence alone.

## Side-effect safety boundary (honest scope)

- **Protected at minimum viability:** invocation-duplicate detection via `(execution_id, stage_id, invocation_index)` keys at the tool boundary; reconciliation of recorded (journaled) invocations for the interrupted stage.
- **Not protected at minimum viability (declared):** external actions by tools that do not honour the key contract; non-idempotent side effects repeated on stage restart (REC-P3 remainder) — mitigated only by the interrupted stage restarting *instead of resuming mid-operation*, which bounds but does not eliminate duplication. This is explicitly surfaced for the ratifying Authority as the principal safety trade-off of Option A.

**Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. No governance code touched; no implementation performed.

# ADR-D8 — Future-Concern Ownership and Destination Recommendation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory destination validation. No successor workstream is opened by this commission; no FCQR mutation performed.

## Ownership validation

- **Concern:** RC-WS3D-1 — "Execution Checkpointing, Rehydration and Failure Recovery", priority HIGH, origin WS3-D Completion Hardening (ADDENDUM WS3-D-H1 §6).
- **Register record:** R-24 in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (entry at L519+), validated against programme conventions.
- **Duplicate check:** no equivalent concern exists elsewhere in the register or `.fugue/future/future-concern-register.md` (ED-15 at L398–423 is the federation proof-boundary concern — related but not equivalent; explicitly *not* consumed). **No duplicate created.**
- **Candidate linkage:** CAND-0162 (allocated under CM-1; H1-D4) is the concern's architectural vehicle. The candidate's §15 records the concern's promotion route: RC-WS3D-1 to a `.fugue/future/` view or FCQR row occurs via the destination-establishing authority act (H1-D6 DESTINATION RECONCILIATION) — **not** by this review.

## Destination assessment

Candidate §15 proposes: **Chorais Runtime Resilience successor workstream or tranche.** Commission Document 1 (§10) and ADDENDUM WS3-D-H1 (§11) preserve this as subject to candidate-review; the hardening commission's WS3-D Closure Boundary explicitly states WS3-D closure is NOT blocked by future recovery implementation.

| Option | Assessment |
|---|---|
| Narrowly scoped WS-3 successor | Rejected as primary: recovery is not a WS-3 data-flow concern; a narrow successor risks inheriting WS-3's XM8/freeze context for unrelated architecture. |
| WS-5 or WS-6 | Rejected for now: WS-5 is NOT OPENED and its mandate is not runtime resilience; attaching recovery there would expand its scope without authority. |
| **Separate Runtime Resilience tranche (successor to WS-3, after WS-3 closure)** | **RECOMMENDED.** Recovery is a self-contained runtime-resilience architecture with its own ADR (CAND-0162), its own REC-AD decision set and its own REC-G1..G12 acceptance family. A dedicated tranche isolates its freeze implications (checkpointing touches the execution loop, stage executor and memory boundary — all protected surfaces) from the WS-3 closure package. |

## Preconditions and triggers recorded for the concern

- **Ratification dependency:** CAND-0162 must be ratified (Option A confirmed; REC-AD-03/04/07/08/10 decided) before any implementation commission. Candidate remains PROPOSED ONLY.
- **Implementation prerequisites (from this review):** durable opt-in substrate selected (REC-AD-03); identity wiring adopted (REC-AD-04); tool-side idempotency-key contract decided (REC-AD-07 — may require a separate tool-contract determination given frozen tool surfaces); concurrent-recovery scope confirmed as fail-closed minimum viability (REC-AD-08); `__memory_ops__` budget/delta semantics decided (REC-AD-10).
- **Reconsideration trigger:** Authority decision to commission the Runtime Resilience tranche, or an operational driver (e.g. long-running compositions in the System Probe estate) requiring suspension capability earlier.
- **Acceptance criteria:** REC-G1..G12 (ADR-D7 gate table); measurable, none currently claimed.
- **XM8/freeze implications:** checkpointing implementation will touch the execution loop, stage executor and memory boundary; every modified pinned surface requires an attributable interim-ledger entry under the standing XM8 preservation regime; the consolidated re-freeze remains deferred until WS-3 preservation.

**Posture:** destination recommended, not established. No FCQR mutation, no successor workstream opened, WS-5 NOT OPENED. CAND-0162 remains CANDIDATE / PROPOSED ONLY.

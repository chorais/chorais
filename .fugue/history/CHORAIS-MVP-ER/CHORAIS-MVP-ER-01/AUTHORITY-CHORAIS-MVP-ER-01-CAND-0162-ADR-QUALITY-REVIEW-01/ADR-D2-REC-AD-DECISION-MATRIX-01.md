# ADR-D2 — REC-AD-01..12 Decision Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory decision preparation. Recommendations only; all authority remains external.

Each row: verified evidence → options → recommended decision → consequences → governance implications → implementation cost → acceptance tests → remaining Authority choices. Deep treatment for the four commission-flagged questions (REC-AD-03, 04, 07, 08) per §3.

---

## REC-AD-01 — Resumable execution boundary

- **Evidence (verified):** the stage loop in `runtime_loop.py` is the natural suspension point; stage completion is observable; `runtime_loop.py:274–277` resets RuntimeState unconditionally today.
- **Options:** (a) stage boundary; (b) operation boundary within stages; (c) arbitrary interruption.
- **Recommended:** **Stage boundary** (Option A). This matches the Authority's stated preference and the candidate's PROPOSED answer.
- **Consequences:** recovery granularity = whole stages; mid-stage interruption restarts the stage (REC-AD-06).
- **Governance:** none new; each resumed stage re-enters through existing per-stage governance.
- **Cost:** low — no intra-stage progress capture needed.
- **Tests:** REC-G1 (safe suspension), REC-G4 (correct resume position).
- **Authority choice:** confirm Option A as minimum viable model.

## REC-AD-02 — Checkpoint contents

- **Evidence (verified):** H1-D2 field inventory — nine RuntimeState fields (`runtime_classes.py:468–490`), seven WS3A reserved keys (`stage_executor.py:75–84`), plus six beyond-state needs (deferred-participant queue, completed-stage ledger, execution identity, governance-context *reference*, replay/digest anchors, plan binding).
- **Options:** (a) RuntimeState only; (b) RuntimeState + reserved keys; (c) full H1-D2 list.
- **Recommended:** **(c) full H1-D2 list**, as the candidate PROPOSES. Persist vs reconstruct split in ADR-D4.
- **Consequences:** checkpoint schema needs versioning; plan-binding digest required for compatibility checks (REC-AD-11).
- **Governance:** governance context is persisted as a *reference*, never as authority (REC-P4); re-derived on resumption.
- **Cost:** moderate — mostly aggregation of existing structures.
- **Tests:** REC-G2, REC-G5.
- **Authority choice:** none beyond substrate (AD-03).

## REC-AD-03 — Checkpoint persistence substrate ★ commission-flagged

- **Evidence (verified):** ADR-0113 **P2 (ratified, verbatim)**: Execution Snapshots / Recovery / Restoration / Hibernation / PersistentExecutionMemory are valid Execution Memory facilities; they persist **through** Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private namespaces key on execution-unique identity outside L-2 shared-space names; restored state re-enters through governance re-validation. **P4** supplies the boundary mechanism (`chorais/memory/boundary.py` — attribution, governance validation, valid space, reachable substrate). **P9**: continuity classes are derived, never assigned by fiat. WS3-D3 has already realised an opt-in durable (SQLite-class) backend alongside in-memory default storage.
- **Options:** (a) new bespoke checkpoint store outside memory architecture; (b) Provider Memory via boundary as an Execution Memory facility; (c) filesystem-only side channel.
- **Recommended:** **(b)**, refined: checkpoints persist THROUGH Provider Memory as an Execution Memory facility in an execution-private namespace keyed on execution-unique identity; they never become Provider Memory records (AP-10; C-5); continuity class is derived per P9, not declared; the concrete substrate is the **durable opt-in backend (SQLite-class)** — in-memory storage cannot by definition satisfy cross-restart recovery, so stage-boundary recovery is only meaningful when the composition's memory estate includes a deployment-survivable backend.
- **Consequences:** no second storage architecture (principle D-1 spirit); recovery availability is conditional on the composition's storage selection — this must be stated in the ADR's consequences, not hidden.
- **Governance:** checkpoint writes and rehydrated reads traverse the boundary's governance validation; restored values re-enter only through re-validation (P2).
- **Cost:** low-to-moderate — the boundary and durable backend exist; work is namespace/schema and lifecycle.
- **Tests:** REC-G2 (durable checkpoint), REC-G10 (checkpoint compatibility), REC-G8 (governance reauthorisation).
- **Remaining Authority choices:** substrate confirmation (SQLite-class durable backend vs. new facility); retention class; whether checkpoints warrant a distinct derived continuity class alongside RESTART_SURVIVABLE/DEPLOYMENT_SURVIVABLE.

## REC-AD-04 — Execution identity preservation ★ commission-flagged

- **Evidence (verified):** `natos/execution_identity.py:24–38` exists; `from_existing()` at L91–107 with docstring "Used when resuming or replaying execution" — present but unwired. `play_id` is a per-replay construct (`from_existing(is_replay=True)`).
- **Options:** (a) leave unwired; (b) wire `ExecutionIdentity` into the loop; recovered runs consume `from_existing()` inheriting lineage with a fresh `run_id`; (c) extend `play_id` semantics to cover recovery lineages.
- **Recommended:** **(b), with a correction:** recovery lineage is distinct from replay. `play_id` SHOULD NOT be extended; recovery lineage SHOULD be evidenced by explicit recovery events linking the distinct `execution_id` values, with provenance preserved through the replay/provenance anchors of REC-AD-12. Recorded in the candidate §13 revision (ADR-D9).
- **Consequences:** identity continuity is attributable without overloading replay semantics; replay's per-replay `play_id` contract is untouched.
- **Governance:** identity continuity enables REC-G9 without granting restored state authority (REC-P4).
- **Cost:** low — wiring an existing, purpose-built class.
- **Tests:** REC-G9 (identity continuity), REC-G11 (replay attribution).
- **Remaining Authority choices:** adoption of the wiring; lineage-evidence mechanism (recovery-event attribution vs. any `play_id` extension — extension not recommended).

## REC-AD-05 — Completed vs interrupted stages

- **Recommended (as candidate PROPOSES):** a completed-stage ledger, written only on stage completion. Interrupted = attempted-but-not-ledgered. Trivially consistent with the boundary-ledger approach of REC-AD-01.
- **Tests:** REC-G5, REC-G6.

## REC-AD-06 — Restart policy for interrupted operations

- **Recommended (as candidate PROPOSES):** restart-from-beginning for interrupted stages, per REC-P3: restart does not imply idempotence — side-effect safety is delegated to REC-AD-07's mechanisms. Resume-from-operation-boundary (Option B) is explicitly out of minimum-viability scope.
- **Tests:** REC-G4, REC-G6, REC-G7.

## REC-AD-07 — Duplicate external side effects ★ commission-flagged

- **Evidence (verified):** `ToolInvocationRequest` (`runtime_classes.py:493–500`) already carries `execution_id`, `stage_id`, and invocation ordering — the raw material for an idempotency key exists. Stage-boundary checkpointing means **mid-stage invocations are unrecorded at checkpoint time**; the ledger records only completed stages.
- **Options:** (a) idempotency keys only; (b) invocation journal only; (c) both.
- **Recommended:** **(c) both, honestly scoped.** (i) **Idempotency keys** derived from `(execution_id, stage_id, invocation_index)` — available at the tool invocation boundary, covering mid-stage invocations including those inside an interrupted stage. (ii) A **stage-boundary invocation journal** recording tool invocations per stage, enabling reconciliation of what the interrupted stage actually did before restart. Honesty requirement per REC-P3/P5: key-based detection at the tool boundary is the **only** mid-stage protection the minimum-viable model provides; detection depends on tools honouring the key contract — that honouring is a System Probe/tool contract question for the ratifying Authority. The remainder of REC-P3 (arbitrary non-idempotent external actions) is accepted as beyond minimum viability and explicitly declared in the ADR.
- **Consequences:** no side-effect journal *subsystem* is introduced as a new architecture; the journal is a bounded checkpoint-field addition.
- **Governance:** keys are attribution data, not authority; repeat invocations still pass governance.
- **Cost:** moderate — key derivation is cheap; journal carriage through the checkpoint is additive.
- **Tests:** REC-G7 (side-effect safety), REC-G12 (explicit unsafe-recovery refusal).
- **Remaining Authority choices:** whether key-honouring becomes a tool-contract requirement (touches tool contracts — frozen surfaces — and therefore requires a separate determination); whether reconciliation (REC-P5's "accepted retry or reconciliation contract") is in or out of the first implementation.

## REC-AD-08 — Parallel participant and join reconstruction ★ commission-flagged

- **Evidence (verified):** the deferred-participant queue lives in the stage executor; join evidence is recorded per WS3 join semantics; H1's classification found concurrent recovery the least-supported capability.
- **Options:** (a) full concurrent recovery (pending/completed/abandoned/cancelled participants reconstructed); (b) fail-closed: checkpoint SHALL NOT be taken while the deferral queue is non-empty — explicit refusal; (c) queue-journaling as a first bounded extension.
- **Recommended:** **(b) fail-closed at minimum viability, with (c) as the named first bounded extension.** A checkpoint must not be created while deferred participants are outstanding; recovery of a composition that would require it fails explicitly (REC-G12, REC-P6 fail-closed). This preserves REC-P8 trivially (no concurrent state is reconstructed, so join eligibility and participant identity cannot be corrupted) without making unsupported claims — commission §7 permits explicit exclusion. (c) journals the queue contents into the checkpoint so that a *later* bounded extension can reconstruct pending participants without schema change.
- **Consequences:** recovery is limited to compositions without outstanding deferrals at suspension time — a real but clearly-bounded limitation, honestly declared.
- **Governance:** late-result exclusion and freeze-timeout semantics are untouched (no deferral exists at recovery).
- **Cost:** (b) near-zero (one guard); (c) moderate.
- **Tests:** REC-G12; REC-08/REC-G-parallel items only for the future extension.
- **Remaining Authority choices:** confirm fail-closed minimum viability; decide whether (c) is in the first implementation or the resilience successor.

## REC-AD-09 — Execution-memory rehydration

- **Recommended (as candidate PROPOSES):** restored memory references resolve only through the boundary (`boundary.py:24–26` P3 doctrine: continuity classes bound what survives restart); rehydrated values re-enter through governance re-validation; execution-private namespace per P2.
- **Tests:** REC-G3, REC-G8.

## REC-AD-10 — Governance reauthorisation

- **Candidate status:** PROPOSED (mandatory re-derivation per the per-request model, `memory_adapter.py:245–262`), with the `__memory_ops__` budget and delta semantics explicitly UNRESOLVED.
- **Recommended:** re-derivation stands. The budget question is a genuine Authority decision: whether a recovered execution re-derives its `__memory_ops__` budget from the current governance configuration (recommended) or inherits a stored allocation (not recommended — violates REC-P4).
- **Tests:** REC-G8.

## REC-AD-11 — Incompatible checkpoints

- **Recommended (as candidate PROPOSES):** plan-binding digest + checkpoint schema version; mismatch fails closed (REC-P6). Persist both in the checkpoint (ADR-D4).
- **Tests:** REC-G10, REC-G12.

## REC-AD-12 — Recovery / replay / provenance interaction

- **Recommended (as candidate PROPOSES):** checkpoint, replay and provenance remain separate ledgers; recovered executions are a distinct lineage linked by identity (REC-AD-04), never presented as a continuation of the original run. Replay remains a deterministic re-execution, not a recovery (REC-P2).
- **Tests:** REC-G11.

---

**Posture:** all REC-AD-01..12 dispositioned — PROPOSED recommendations with evidence, or explicitly reserved Authority decisions (03 substrate/retention, 04 adoption, 07 tool-contract scope, 08 extension timing, 10 budget semantics). No question silently settled. No implementation performed.

# W2-M2-D4 — Timeout, Cancellation/Drain, Typed Failure and Replay Evidence

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M2`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01` (ISSUED, recorded `fae9bdb0`)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `fae9bdb0`
**Evidence suite:** `tests/unit/test_ws2_w2m2_fanout.py` (all cited tests PASSED) + WS-7 regression populations (D5).

---

## 1. Binding timeout vocabulary statement

The managed cluster path passes **no deadlines** to the coordinator (`Participant(deadline_s=None)`; D1 decision 6): the sequential path had none, and no authored timeout vocabulary exists on the managed path — inventing one would be semantics creep (commission §3). Every participant is therefore terminal at the join barrier on the managed path today. The commission's M2-C obligations are evidenced through the **coordinator's own accepted contracts** (unchanged `parallel_coordinator.py`, 48-test WS-4 suite green — D5 R02) plus direct-coordinator tests in the W2-M2 suite using the identical join invocation shape. No new cancellation semantics; Pause #12 respected (no checkpoint/restart implementation).

## 2. Drain contracts (source-verified; C05 evidence)

`ParallelCoordinator._drain_stragglers` passes `participant_deadline_s=None` to `_effective_deadline`, producing two distinct, existing contracts — both evidenced live in `test_c05_participant_deadline_classification_bounded`:

**(a) Join-level `participant_deadline_s`** — the participant's own deadline is unset, so at drain `_effective_deadline` returns `None` → full `drain_grace_s` (5.0) applies. Live result: join with `participant_deadline_s=0.3`, slow member completes at ~0.5s during drain:
- slow record `status == "timeout"`, **`outcome` populated** (`succeeded`, `outputs == {"k": "slow"}`), `post_join == True`, `drain_expired == False` — the external effect happened and is recorded as post-join evidence, **never labelled unexecuted**;
- fast record `succeeded`, `post_join == False`;
- canonical attribution: exactly one error with `code == "runtime.join.participant_timeout"`;
- **the late-drained slow output is never promoted into the merge**: `merged_outputs == {"k": "fast"}` only (no partial-result promotion to collective agreement — commission M2-C);
- bounded: join duration < 4.5s (drain bounded by the straggler's completion, never the full grace horizon);
- **no blind retry**: invocation counter exactly `{fast: 1, slow: 1}`.

**(b) Participant-level `deadline_s`** — the participant's own deadline has already expired at drain, so grace = `max(min(negative, 5.0), 0.0) = 0` → `drain_expired == True`. Live result: single participant, `deadline_s=0.2`, work completes at ~0.5s:
- `status == "timeout"`, **`outcome is None`**, `post_join == True`, `drain_expired == True` — **uncertainty preserved**: no fabricated result, no "unexecuted" claim;
- canonical error `runtime.join.participant_timeout` with message containing `"exceeded its deadline"`;
- `merged_outputs == {}`; exactly one invocation.

## 3. Deferred cancellation and bounded drain (C06)

`test_c06_deferred_cancellation_bounded_drain` — `strategy="first"` decision fires on the fast member (~0.05s); the slow member (9s) is still running. Live result:
- join returns with the slow member deferred-cancelled: record `status == "abandoned"`, `post_join == True`, `drain_expired == True`, `outcome is None` (never completed);
- **bounded drain observed**: join duration < 7.0s — the join returned inside the ≈5s drain grace, never for the slow member's full duration; a serial implementation fails this test outright;
- no unbounded hang; exactly one invocation of each participant.

## 4. Effect completing after timeout (C07)

`test_c07_effect_completing_after_timeout_is_reported_not_retried` — join-level `participant_deadline_s=0.2`, slow member completes at 0.4s during the bounded drain. Live result: outcome reported as post-join evidence (`post_join == True`, `drain_expired == False`, outcome populated), `merged_outputs == {}` (late output never merged), canonical timeout error asserts `"exceeded its deadline"`, **exactly one invocation — no retry of the uncertain-or-completed effect** (commission M2-C; matrix C07).

## 5. Typed failure and projection seams

| Mechanism | Evidence |
|---|---|
| Outcome-unknown projection (coordinator-assigned `timeout`/`abandoned`/`refused` statuses) | `_execute_members` projects a typed `PersonaExecutionError("Cluster member '<K>' has no accepted outcome: participant status '<status>' (outcome-unknown, not retried)")` — timeout/refusal is never evidence the effect never happened; never retried; never fabricated as success. Not reachable on the deadline-free managed path today; the seam is exercised through the coordinator contracts above and by `_classify_record` construction |
| Coordinator BaseException conversion (workers never raise for `Exception`) | `_classify_record` detects the coordinator's conversion by empty `metadata["kind"]` → `coordinator_aborted`; `_coordinator_abort_error` reconstructs a loud `ClusterExecutionError` from the outcome's canonical error message (fallback message names the member). D07(a): unsupported `timeout_mode` fails loud `StrategyError` `runtime.join.invalid_timeout_mode` — no silent unbounded fallback |
| Sequential abort reproduction | Post-join scan finds the sorted-first `unexpected`/`coordinator_aborted` member, projects through the cutoff, merges its fork state/logs (matching sequential), and **re-raises the original exception** — byte-identical exception identity/type to sequential (D2 §3; adjudicated concurrent-dispatch difference recorded, not hidden) |
| Governance refusal precedence (D05) | Pre-dispatch `PersonaSafetyError` → denied member's provider never invoked; refusal attributed (`failed_personas`, `safety_violations` carrying `gov-denied:test-envelope`, `cluster.persona.execute.safety_error persona=<K>` log line); survivor executes normally — WS-7 taxonomy shape preserved |
| Typed member failure attribution (D06) | `PersonaExecutionError` attributed to the correct member (`failed_personas == ["Critic@1.0"]`), provider untouched for the failing member, no fabricated collective agreement, `safety_violations == []` |
| Unsafe-context refusal (D07b) | Slots-only context → `ClusterExecutionError("Execution context cannot be safely isolated for bounded parallel fan-out")` with zero provider calls — never executed with a shared mutable context |

## 6. WS-7 provenance, attribution and replay preservation

1. **WS-7 M1–M4 suites: 178 passed** on the modified runtime (D5 §2) — canonical error identity, attribution, accepted-output journal and zero-call recorded replay contracts verified unchanged. No journal/provenance code path was edited (diff is confined to `cluster_executor.py` member execution — D2 §1).
2. **I03 live journal evidence:** canonical CLI run of `tests/fixtures/cluster/ws6a_cluster_execution.chord` (rc 0, terminated) produced member-level accepted-output journals for `stage_Deliberate` (members `Analyst`, `Skeptic`, all `acceptance == "accepted"` on execution `trace:Demo`); `verify_integrity` across every record created **zero new records** — integrity verification re-invokes nothing. (Justified substitution recorded in D3 §1 I03: member-level journalling lives in `stage_executor.py`, not the W2-M2-modified file; full zero-call replay semantics covered by R03.)
3. **Zero-call replay non-redispatch:** W2-M2 adds no retry path anywhere — the only per-member execution is the single `_member_work` invocation; C05/C06/C07 each assert exactly one invocation per participant; D05/D06 assert the denied/failing member's provider is untouched.
4. **Governance refusal precedence untouched** (governance layer above the cluster executor unchanged); managed-Scena governance suites pass (D5: `tests/mvp/scena/` 106 passed).

## 7. Honest concurrent-abort adjudication (recorded, not waived)

Sequential aborts before later members are dispatched; the concurrent path dispatches all members and re-raises the abort post-join. Members already dispatched may have executed — their external effects are real and not attributed. This is the exact adjudicated semantics from D1 §3 decision 4, surfaced here per commission M2-C ("distinguish … outcome-unknown external effects") and covered by the AC-05 variable-field allowlist for abort scenarios. No code path claims a later member "did not execute" — nothing is asserted that the coordinator did not record.

— W2-M2-D4 END —

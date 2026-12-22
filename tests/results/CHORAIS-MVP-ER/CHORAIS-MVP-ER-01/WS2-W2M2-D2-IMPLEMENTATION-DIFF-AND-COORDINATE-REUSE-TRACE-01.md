# W2-M2-D2 — Implementation Diff and Coordinator-Reuse / Isolation / Merge Trace

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M2`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01` (ISSUED, recorded `fae9bdb0`)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `fae9bdb0`
**Binding design:** W2-M2-D1 §3 decisions 1–9.

---

## 1. Diff inventory (working tree at time of writing; committed in D7)

| File | Change |
|---|---|
| `chorais/runtime/cluster_executor.py` | +468/−21 — single production file |

**Total: 1 file changed, 468 insertions(+), 21 deletions(−).** No new runtime module, no second scheduler/coordinator/executor/resolver/evaluator, no grammar/CLE syntax, no fixture/manifest/pin/protected-surface change. Companion new test file `tests/unit/test_ws2_w2m2_fanout.py` (26 tests + 6 subtests) is test-estate only.

### 1.1 Removed (the −21)

The sequential sorted member loop in `ClusterExecutor.execute` (`for persona_key in sorted(routed_personas.keys()): …` with its `PersonaResult`/`PersonaSafetyError`/`PersonaExecutionError` handling) — 21 lines — replaced by a single call to the new `_execute_members(...)`. Everything before the loop (`_initialize_context`, `_route_personas`, zero-refs typed `ClusterRoutingError`, broadcast log) and after it (`_arbitrate`, `arbitration_metadata`, `ClusterResult`) is byte-untouched.

### 1.2 Added (the +468)

**New imports:** `copy`; `dataclass_fields`/`is_dataclass` from `dataclasses`; `Participant`/`ParticipantOutcome`/`ParallelCoordinator` from `chorais.runtime.parallel_coordinator`.

**Module-level (private, no exported surface):**

| Symbol | Role |
|---|---|
| `_MissingSentinel` / `_MISSING` | Distinguishes an absent field/entry from a stored `None` during merge-back |
| `_MemberDispatch` (dataclass, slots) | Per-member dispatch record prepared entirely in the parent thread: `key`, `persona_ir`, `input_data`, `fork_ctx`, `fork_exec`, `baseline` (fork's own pre-dispatch snapshot), `fragment` (worker log lines) |
| `_object_field_map(value)` | Per-field view of a tracked plain object (dataclass fields or `__dict__`), or `None` |
| `_snapshot_for_merge(value)` | Structural snapshot for merge-back: dicts/lists snapshotted recursively; scalars by value; dataclasses per declared field; everything else (registries, hooks, callables, mapping proxies, tuples) **by reference** so unchanged positions are identity-skipped and shared objects are never reassigned on the parent |
| `_snapshot_context_state(context)` | Snapshot of a fork context as that member's pre-dispatch baseline; context itself always tracked as a merge node for every context family (runtime dataclass, plain `__dict__` object, dict) |
| `_apply_merge_delta(fork, baseline, parent)` | Parent-thread delta application: applies `delta(fork vs baseline)` onto the parent — list fields suffix-append, dict fields assign changed keys (sorted member order == sequential parent semantics) |

**Methods on `ClusterExecutor` (all private; public signatures unchanged):**

| Method | Role |
|---|---|
| `_execute_members(...)` | Replaces the sequential loop (call site in `execute`). Builds sorted member dispatches → `Participant` list → `ParallelCoordinator().join(participants, strategy="all", deterministic=True)` → classify records → sequential-abort scan → sorted-order projection into `persona_results`/`persona_errors`/`safety_violations` → per-member state merge-back → re-raise abort error if any |
| `_prepare_member(...)` | Per-member fork: `_isolate_context` + `_share_memory_backend` + `_fork_persona_executor` + baseline snapshot |
| `_isolate_context(context)` | Context fork using the family's sanctioned copy semantics: `clone()` where provided, else `copy.deepcopy` for dicts/dataclasses/`__dict__` objects; anything else → loud `ClusterExecutionError("Execution context cannot be safely isolated …")` (never executed with a shared mutable context) |
| `_share_memory_backend(parent, fork)` | Re-points the fork's deep-copied `memory_context.memory_backend` at the parent's shared backend, keeping member memory-write accumulation sequential-equivalent on the shared object |
| `_fork_persona_executor()` | `copy.copy` of the persona executor sharing registries/hooks, with a **fresh `compatibility_diagnostics` list** per fork (resolves hazard H3); parent `extend`s fork diagnostics in sorted order post-join |
| `_member_work(dispatch)` | Builds the worker callable: emits per-member log fragment (`start`, then `ok`/`safety_error`/`error`), maps `PersonaResult`→`succeeded`/kind `result`, `PersonaSafetyError`→`failed`/kind `safety`, `PersonaExecutionError`→`failed`/kind `execution`, any other `Exception`→`failed`/kind `unexpected` (original exception carried); `BaseException` escapes to the coordinator whose conversion is detected post-join by empty metadata |
| `_classify_record(record)` | Post-join classification: executor outcomes carry `metadata["kind"]`; coordinator BaseException conversion (empty metadata) → `coordinator_aborted`; coordinator-assigned `timeout`/`abandoned`/`refused` statuses → `outcome_unknown`; nothing inferred that the coordinator did not record |
| `_coordinator_abort_error(dispatch, outcome, context)` | Reconstructs a loud `ClusterExecutionError` (first recoverable message from the outcome's canonical errors, else a named fallback) for coordinator-converted participant failure |
| `_apply_member_state(dispatch, context, logs)` | Parent-thread merge of one member: `logs.extend(fragment)`; `_apply_merge_delta(fork, baseline, parent)`; parent `compatibility_diagnostics.extend(fork_diagnostics)` |

## 2. Coordinator-reuse trace (commission M2-A)

- **Single join invocation shape, identical to the canonical WS-4 loci** (`stage_executor.py`, `runtime_loop.py` — untouched): `ParallelCoordinator().join(participants, strategy="all", deterministic=True)`.
- Participants: `Participant(key=f"persona:{K}", authored_order=index, work=self._member_work(dispatch), deadline_s=None)` — one participant per routed member, **authored order = sorted-key order = sequential order** (coordinator projects records in authored order; `deterministic=True` asserts merged-output order == authored order).
- Pool bound: coordinator `max_workers=len(order)` — exactly one worker thread per routed member; no submitted work beyond routed members; **the pool bound is the fan-out ceiling disposition** (D1 §2.4 — no numeric ceiling exists on the managed path; none invented).
- **No deadlines are handed to the coordinator on the managed path** (`deadline_s=None`; D1 decision 6): the sequential path had none, and inventing timeout config keys would be language-semantics creep (commission §3). Timeout/drain contracts are evidenced through the coordinator's own accepted contracts (D4).
- `ParallelCoordinator`, `Participant`, `ParticipantOutcome`, `JoinResult` — **zero lines changed** in `parallel_coordinator.py`. The coordinator's own error taxonomy (`runtime.join.participant_timeout`, `runtime.join.invalid_timeout_mode` via `StrategyError`) is consumed as-is.
- Workers never let exceptions escape the work callable for `Exception` subclasses, so the coordinator's BaseException conversion is only reachable for `BaseException` — detected post-join by empty `metadata["kind"]` and reproduced as a loud abort (§3 below).

## 3. Sequential abort semantics (explicitly reproduced, not hidden)

The coordinator never re-raises worker exceptions (`_resolve_outcome` catches `BaseException` → `ParticipantOutcome(status="failed")`). Sequential semantics — an exception other than the two typed persona errors propagates out of `execute()` immediately, aborting later members — is reproduced post-join:

1. `_classify_record` marks such records `coordinator_aborted` (empty metadata discriminator) or `unexpected` (kind carried by the worker wrapper).
2. `_execute_members` scans classifications **in sorted order**, takes the FIRST such member as the cutoff.
3. Projection covers only members up to and including the cutoff (`projected_limit = abort_index + 1`); their fork state and log fragments are still merged (matching sequential, where the aborting member's context/log effects are real).
4. The original exception (or the reconstructed loud `ClusterExecutionError`) is re-raised — byte-identical exception identity/type to sequential.
5. **Adjudicated difference (recorded, honest):** concurrently dispatched later members may have executed before the abort raise (sequential aborts before later members are dispatched). Their effects are real and not attributed — exactly the concurrent-abort semantics adjudicated in D1 §3 decision 4, evidenced in D3/D4 and covered by the AC-05 allowlist.

## 4. Deterministic projection and merge-back trace (commission M2-B)

- **Projection order:** records projected strictly in `member_keys` sorted order; `persona_results`, `persona_errors` and `safety_violations` accumulate in exactly the sequential order (including `safety_violations` from both `PersonaResult.safety_violations` and `PersonaSafetyError.violations`).
- **Arbitration untouched:** `_arbitrate` remains the sole selector over `persona_results` (sorted first_non_empty); `join.status`/`winner`/`decision_kind` are never mapped into cluster outcomes; a failed member does not fail the cluster; zero successes → `ClusterArbitrationError` exactly as sequential (G04 evidence).
- **Log stream:** per-member fragments emitted by workers into fork context + returned fragment; parent assembles `[context.initialized, cluster.routing.broadcast] + fragments(sorted) + [cluster.arbitration.selected]` — byte-identical stream to sequential (G06 byte-equality evidence).
- **Context merge-back:** parent-thread only; per-member delta against the fork's **own** pre-dispatch baseline (`_snapshot_context_state`), applied in sorted order — reproduces sequential parent `metadata`/`memory_state`/`logs`/`provider_info`, including downstream-visible accumulation of member memory writes (hazard H4) via the shared memory backend re-point (§1.2 `_share_memory_backend`).
- **Diagnostics merge-back:** fresh per-fork `compatibility_diagnostics`, parent `extend` in sorted order (hazard H3) — no race, byte-identical diagnostics.
- **Outcome-unknown projection seam:** coordinator-assigned `timeout`/`abandoned`/`refused` statuses map to a typed `PersonaExecutionError("Cluster member '<K>' has no accepted outcome: participant status '<status>' (outcome-unknown, not retried)")` — a wait expiring is never treated as evidence the external effect never happened; never retried; never fabricated as success (commission M2-C). Not reachable on the deadline-free managed path today; exercised via the coordinator's own contracts and synthetic projections (D4).

## 5. Identity and W2-M1 carriage preserved

- Routed member keys, resolved `PersonaIR`/`PersonaEffectiveIR` (with W2-M1 declared cognition/config carriage from `_route_personas`), registry binding, provider selection and per-member provenance are **prepared in the parent thread before dispatch** (deterministic; C04 evidence: identity allocation invariant under reversed completion).
- `_route_personas`, `_payload_to_persona_config`, the `persona_ids`+`personas` vocabulary harvest — all W2-M1 code — unchanged.
- Forked executors share registries/hooks by reference; declared identity/version/binding flows to the real provider unchanged (I05 evidence).

## 6. What was NOT changed

Canonical Chord authored-identity carriage; WS6-A/B/C/D agreement/quorum/arbitration authority and the WS6-A ceiling evaluation contract; WS-4 `ParallelCoordinator`; `PersonaExecutor` (public signature unchanged; only shallow-copied per fork); `ScenaExecutor`, `StageExecutor`, `DefaultStageExecutor` (frozen symbols — untouched); `assembly_executor.py`; WS-7 error identity/attribution/journal/zero-call replay; XM8/M7/parser pins; reserved-word pin 118; all fixtures/manifests/certified surfaces; no second engine; no new grammar; no plugin/tool scope; CLE `CHORD-LANGUAGE-EXTENSIONS` untouched (OPEN / DESIGNED / RATIFIED / NOT STARTED).

— W2-M2-D2 END —

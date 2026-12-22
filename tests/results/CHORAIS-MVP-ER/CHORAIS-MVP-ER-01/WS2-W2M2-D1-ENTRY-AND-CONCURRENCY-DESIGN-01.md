# W2-M2-D1 — Entry/Contract Inventory, Concurrency Design, Baseline and Blast Radius

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M2`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01` (ISSUED, recorded `fae9bdb0`)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Stage:** W2-M2.0 (entry/design gate)
**Entry HEAD:** `fae9bdb0` (main; W2-M2 issuance recording commit; local only, no remote push)
**W2-M1 implementation commit:** `7464cc1a` · **W2-M1 acceptance recorded:** `86d19028`

---

## 1. Entry verification (commission §1 entry gate)

| Precondition | Verified |
|---|---|
| HEAD `fae9bdb0` on `main`; tracked tree clean; W2-M2 commission ISSUED and recorded verbatim (issuance record `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01/ISSUANCE-RECORDED-01.md`, session-log `:16-w2m2-issued-in-execution`, tranche-map `:01-w2m2-issued`, active-tranche `:16`) | YES (`git log`; `git status --porcelain` shows only pre-existing untracked scratch) |
| W2-M1 formally accepted and recorded as a separate instrument | YES — `W2-M1-AUTHORITY-ACCEPTANCE-RECORDED-01.md` at commit `86d19028` (verified again at `7e61f12b` recording) |
| W2-M1 implementation/evidence ancestry | YES — implementation `7464cc1a` (D1..D7 + 18-test suite), evidence/D7 `eb30fe4c`, acceptance `86d19028` |
| Entry baseline tests GREEN (this session, exact commands below) | YES — **73 passed** (`test_ws2_w2m1_cognition_carriage.py` 18, `test_cluster_executor.py` 7, `test_ws4_parallel_coordinator.py` 48), zero failures, zero skips |
| x140/x141 API freeze intact | YES — `chorais/runtime/api_freeze_manifest.json`: `api_surface_version 1.0.0-beta`, 76 `frozen_symbols`; frozen executor symbols unchanged (`ScenaExecutor`, `StageExecutor`, `DefaultStageExecutor`, tool executors — `ClusterExecutor` and `ParallelCoordinator` are **not** frozen symbols; their public signatures are nevertheless kept unchanged per commission §3). Full x140/x141 freeze suites are part of the W2-M2.3 regression population (AC-09). |
| Protected surfaces | YES — XM8/X.M.8 LOCKED 405 members digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved-word pin 118; M7 pins; FCQR statuses; CLE `CHORD-LANGUAGE-EXTENSIONS` OPEN / DESIGNED / RATIFIED / NOT STARTED — all unchanged at entry HEAD (no tracked change exists after `fae9bdb0`) |
| Standing pauses | YES — thirteen standing pauses binding, incl. Pause #12 (no checkpoint/restart implementation) — unchanged |
| Scratch preserved | YES — **16 pre-existing untracked entries** inventoried at entry, none touched by W2-M2.0 |

**Entry gate verdict: SATISFIED. W2-M2 execution authorised to proceed (W2-M2.0 → W2-M2.1).**

## 2. Contract inventory (verified at entry HEAD, all citations this-session)

### 2.1 Sequential managed-cluster member loop — `chorais/runtime/cluster_executor.py`

| Element | Location (line) | Contract |
|---|---|---|
| `ClusterExecutor.execute` | `:96–158` | Entry point. `_initialize_context` (sets `metadata["cluster"]`) → `_route_personas` → zero-refs typed failure `ClusterRoutingError("Cluster routing resolved zero personas", context_snapshot=...)` → broadcast log → **sequential sorted loop** → `_arbitrate` → `arbitration_metadata` → `ClusterResult` |
| Sorted member loop | `:117–144` | `for persona_key in sorted(routed_personas.keys())`: emit `cluster.persona.execute.start persona=<K>` → `self._persona_executor.execute(persona_ir, input_data, context)` → on `PersonaResult`: extend `safety_violations` with `result.safety_violations`, emit `cluster.persona.execute.ok persona=<K>`; on `PersonaSafetyError`: extend `safety_violations` with `exc.violations`, record `persona_errors[K]`, emit `cluster.persona.execute.safety_error persona=<K>`; on `PersonaExecutionError`: record `persona_errors[K]`, emit `cluster.persona.execute.error persona=<K>` |
| Abort semantics | `:117–144` | **No catch-all**: any exception other than `PersonaSafetyError`/`PersonaExecutionError` propagates out of `execute()` immediately, aborting all later (sorted-order) members. Later members' provider effects are real and not undone. This must be explicitly reproduced post-join (§3 decision 4). |
| `_arbitrate` | `:307+` | Sorted-key first-non-empty over `persona_results`; raises `ClusterArbitrationError` when zero successes. UNCHANGED by W2-M2. |
| `arbitration_metadata` | `:133–149` | Honest label `strategy: "first_non_empty"` (ALPHA-DEMO:2 Priority 4 — semantics and label must never be altered), `selected_persona`, `attempted/successful/failed_personas` all sorted lists. UNCHANGED by W2-M2. |
| `_emit_log` | module-private | Appends to executor-local `logs` list **and** calls `context.log(level="INFO", message=..., source="ClusterExecutor", category="cluster")` |
| `ClusterResult` | `:82–87` | `output: str, persona_results: dict[str, PersonaResult], arbitration_metadata: dict, safety_violations: list, logs: list[str]` — schema UNCHANGED by W2-M2 |
| W2-M1 carriage | `_route_personas` | Declared cognition carriage (`_declared_payload_fields`), `persona_ids`+`personas` vocabulary harvest — UNCHANGED by W2-M2 |

### 2.2 WS-4 `ParallelCoordinator` — `chorais/runtime/parallel_coordinator.py` (existing, reused unchanged)

| Element | Location (line) | Contract |
|---|---|---|
| `ParallelCoordinator` | `:436` | Constructor `ParallelCoordinator(drain_grace_s=5.0, poll_interval_s=0.01)` — **no ceiling parameter** |
| `join(participants, *, strategy, quorum_n, required_set, timeout_mode, scope_deadline_s, participant_deadline_s, deterministic)` | `:458` | Returns `JoinResult(status, strategy, quorum_n, merged_outputs, records, winner, errors, join_evidence, decision_kind, timeout_partial)` |
| `Participant(key, authored_order, work, deadline_s)` | `:261` | Work callable; `authored_order` fixes projection order |
| `ParticipantOutcome(status ∈ succeeded|failed|refused, outputs, errors, events, native_result, metadata)` | `:236` | Coordinator assigns timeout/abandoned states itself |
| `ParticipantRecord` | `:273` | Per-participant record in `JoinResult.records`, in **authored order** (P4-12 batch processing) |
| Pool bound | `:504` | `max_workers=len(order), thread_name_prefix="chorais-ws4-join"` — **one thread per participant; never unbounded over-dispatch** |
| Work-callable exception handling | `_resolve_outcome :701` | **Catches `BaseException`** from work callables and converts to `ParticipantOutcome(status="failed", errors=[participant_exception])` — the coordinator never re-raises worker exceptions, so sequential's propagate-abort semantics must be reproduced explicitly post-join (§3 decision 4) |
| Bounded drain | `_drain_stragglers :733` | Post-join records marked `post_join=True`, never aggregated into join results; a timeout-marked participant whose work finishes during drain keeps its native outcome as post-join evidence |
| Deterministic assertion | `join(..., deterministic=True)` | Checks merged-output order == authored order |

### 2.3 Canonical WS-4 reuse loci (sanctioned patterns, not modified)

- `chorais/runtime/stage_executor.py:3860–3990` and `:7400–7520` — participants keyed `stage:<name>` / `persona:<target>#<index>` / `tool:<target>#<index>`, `authored_order=index`, per-participant `RuntimeState` fork (counter allocation on dispatch thread), shared plan-level context, join, project `result.records` in authored order; `StrategyError` → loud `StageResult`.
- `chorais/runtime/runtime_loop.py:1060–1145` — same join invocation shape.

### 2.4 Fan-out ceiling disposition (commission M2-A: "actual accepted runtime fan-out ceiling")

**Finding: no numeric fan-out ceiling exists on the managed cluster path.**

- `GovernorRuntime.evaluate_concurrency` + `ConcurrencyLimit` (`chorais/governor/models.py:181`) are wired only into the `chorais/execution/` orchestration substrate (`GovernorOrchestrationRuntime`); **zero matches** for any ceiling wiring in `chorais/runtime/cluster_executor.py` / `persona_executor.py` (grep-verified this session).
- Canonical WS-4 loci (§2.3) already fan out concurrently over persona/tool participants **without a numeric ceiling**.

**Disposition (recorded, not invented):** the accepted ceiling contract for W2-M2 is the **coordinator pool bound itself** — `max_workers=len(participants)`, i.e. exactly one worker thread per routed member, and no more submitted work than routed members. This (a) never launches unbounded work, (b) is identical to the ceiling already accepted on the canonical WS-4 path, (c) makes the pool bound itself the over-limit impossibility: `routed_personas` are enumerated before dispatch, so an "over-limit request" cannot exist by construction — all members are eligible, and the boundary case (member count == pool size) is exercised by every multi-member test. D01/D02 evidence: `max_workers == member count`, all members eligible, no extra workers, no off-by-one rejection. **No numeric ceiling is introduced, and none is invented into config** (that would be semantics creep under commission §3).

### 2.5 Context shapes (fork helper must handle all three; verified)

1. `chorais/runtime/context.py:ExecutionContext` (managed Scena path coercion) — dataclass; identity fields immutable, state containers mutable; **`.clone()` (`:535`) is the sanctioned copy**: deep-copies mutable containers, shares `registry`/`registry_hub` by reference, clones `provider_context` via `_clone_provider_context` (shares `provider_registry`/`registry_hub` refs, deep-copies config/token usage). `context.log()` appends to `context.logs`.
2. `chorais/execution/types.py:ExecutionContext` (used by W2-M1 hub tests; slots dataclass) — `.log()` appends `ExecutionLogEntry`; has `metadata`/`memory`/`logs` containers.
3. Plain dict contexts — duck-typed (`metadata`/`log`).

`ClusterExecutor`/`PersonaExecutor` are duck-typed against all three.

### 2.6 Shared-mutation hazards inventory (all verified)

| # | Hazard | Resolution |
|---|---|---|
| H1 | Cluster executor-local `logs` list + `context.log` side-channel | Workers never touch parent; per-member lines emitted into worker's fork + returned fragment; parent post-join assembles (§3 decision 3) |
| H2 | `PersonaExecutor._initialize_context` writes `metadata["persona"]`, `metadata["runtime"]`, `context.registry/hub` | Contained per fork; merge-back reproduces parent state |
| H3 | `PersonaExecutor._invoke_provider` shadow-mode → `record_compatibility_diagnostics(self, ...)` → `self.compatibility_diagnostics.extend(...)` (`compatibility_gate.py:329–356`) — **race on the shared PersonaExecutor instance** | Per-member forked PersonaExecutor with fresh `compatibility_diagnostics`; post-join parent `extend` in sorted order (§3 decision 7) |
| H4 | `memory_writeback`/`memory_retrieve` mutate `context.memory_state` — sequential parent accumulates member writes (downstream nodes may read) | Fork per member; post-join sorted-order delta merge-back onto parent (§3 decision 2) |
| H5 | `context_snapshot_from_context` (`errors.py:72+`) captures `metadata` + `logs` + `provider_info` — snapshot `logs` legitimately diverge under forks | Adjudicated variable field (§3 decision 8, AC-05 allowlist) |
| H6 | `PersonaResult.safety_violations` + `PersonaSafetyError.violations` feed `ClusterResult.safety_violations` | Collected per member, merged in sorted order |

## 3. Concurrency design (W2-M2.0 deliverable — binding for W2-M2.1)

**Principle: the ONLY production change is inside `chorais/runtime/cluster_executor.py` — the sequential per-member loop is replaced by bounded parallel dispatch through the existing `ParallelCoordinator`, with a post-join projection/merge-back engineered so that every stable observable is byte-identical to the sequential implementation on fixed fixtures.**

### Decision 1 — Worker context fork per member (dispatch time)

At dispatch, for each member (in sorted-key order), create an **isolated fork** of the parent context:

- runtime `ExecutionContext` → `.clone()` (sanctioned copy; shares `registry`/`registry_hub` by reference so backend call logs stay on the real shared backends — W2-M1 flagship asserts backend call log as a set);
- `chorais.execution.types.ExecutionContext` → `dataclasses.replace` + deepcopy of the mutable state containers (`metadata`, `memory`, `logs`, etc.);
- plain dict → `copy.deepcopy`;
- any other object exposing a callable `.clone()` → use it;
- otherwise → `copy.deepcopy` of the object.

Forks share registry hubs / provider backends / safety hooks / memory hooks / trigger activation **by reference** (read-only shared services); all mutable per-execution state is fork-local.

### Decision 2 — Post-join sorted-order delta merge-back (parent thread only)

The parent, post-join and single-threaded, applies each member fork's **delta vs the common pre-dispatch baseline** onto the parent context, iterating members in **sorted-key order**: list fields append new items; dict fields assign changed keys (last-writer-wins in sorted order == sequential parent semantics). This reproduces the sequential parent's `metadata`, `memory_state`, `logs`, `provider_info` byte-identically, including the downstream-visible accumulation of member memory writes (H4). Merge-back happens on the dispatching thread only — no concurrent mutation of the parent context (commission M2-A).

### Decision 3 — Worker-emitted per-member log lines

Each worker emits **its own** per-member cluster log lines (`cluster.persona.execute.start`, then `ok` / `error` / `safety_error`, with `persona=<K>`) into its fork context and returns them as a per-member fragment. The parent post-join assembles `ClusterResult.logs` as: `[context.initialized log, cluster.routing.broadcast]` + per-member fragments **in sorted-key order** + `[cluster.arbitration.selected]` — byte-identical to the sequential log stream, including W2-M1's `cluster.persona.execute.ok persona=<Name@Version>` assertions.

### Decision 4 — Worker outcome mapping and sequential abort semantics

Each worker wraps its member execution into a `ParticipantOutcome`:

| Member outcome | Mapping |
|---|---|
| `PersonaResult` returned | `status="succeeded"`, `native_result=PersonaResult`, `metadata={"member_key": K, "kind": "result"}` |
| `PersonaSafetyError` raised | `status="failed"`, kind=`"safety"`, violations + exception carried |
| `PersonaExecutionError` raised | `status="failed"`, kind=`"execution"`, exception carried |
| Any other exception raised | `status="failed"`, kind=`"unexpected"`, native_result = the exception |

Post-join, the parent **re-raises the sorted-first "unexpected" exception** to reproduce sequential abort semantics (coordinator swallows worker exceptions by design — this step is mandatory). Adjudication recorded: concurrently dispatched later members' provider effects are real and not undone by the abort — identical to sequential, where a mid-loop abort also leaves no later member executed but does leave earlier members' effects. The abort fires **after** the join completes (all members dispatched concurrently; sequential aborts before later members are dispatched — the difference is captured as: the re-raise is identical, but members already dispatched may have executed; this is the honest concurrent-abort semantics, surfaced in D3/D4 evidence and in the AC-05 variable-field adjudication for this scenario).

Because workers never let exceptions escape, coordinator-level conversion never triggers; outcome classification happens in the worker wrapper deterministically.

### Decision 5 — Deterministic post-join projection

`persona_results` / `persona_errors` / `safety_violations` are rebuilt from `JoinResult.records` in **authored order** (participants are constructed in sorted-key order, so authored == sorted == sequential order):

- succeeded records → `persona_results[K] = native_result`; `safety_violations` extended with `result.safety_violations` (sorted-order accumulation identical to sequential);
- failed records kind=`"safety"` → `safety_violations` extended with the carried violations, `persona_errors[K]` = exception;
- failed records kind=`"execution"`/`"unexpected"` → `persona_errors[K]`;
- coordinator-assigned `timeout`/`abandoned` records (not reachable on the managed path today — no deadlines are passed — but handled canonically): member → failed with outcome-unknown classification; native result taken from post-join drain evidence if present; never labelled definitely-unexecuted; never blind-retried.

Projection is a private seam (`_project_join_result`-shaped), unit-testable with synthetic records (AC-06/C05–C08 evidence without inventing timeout vocabulary). Coordinator `join.status` / `winner` / `decision_kind` are **never mapped into cluster outcomes** — `_arbitrate` remains the sole selector over `persona_results` (sorted first_non_empty), a failed member does not fail the cluster, and zero successes → `ClusterArbitrationError` exactly as sequential.

### Decision 6 — Timeouts and drain (no invented vocabulary)

The managed path passes **no deadlines** (sequential had none; no authored timeout vocabulary exists — inventing config keys would be semantics creep under §3). Timeout/drain contracts are evidenced via: (a) existing accepted WS-4 coordinator suite (R02, 48 tests green at entry); (b) direct-coordinator concurrency tests in the new W2-M2 suite using the same join invocation shape (C05–C07); (c) projection-seam unit tests with synthetic timeout/abandoned records (D4). No new cancellation semantics; Pause #12 respected (no checkpoint/restart).

### Decision 7 — PersonaExecutor fork per worker

Same class, same coerced `registry_hub`, same `_safety_hook`/`_memory_hook`/`_trigger_activation` references, **fresh `compatibility_diagnostics` list** per fork, constructed via a private module-level factory in `cluster_executor.py` reading the existing instance's attributes. Post-join, parent `compatibility_diagnostics.extend(fork_diagnostics)` in sorted-key order → byte-identical diagnostics to sequential, no race (H3 resolved). `PersonaExecutor` public signature unchanged.

### Decision 8 — AC-05 comparison contract (adjudicated differences, never silent)

**Stable fields — byte-equal on fixed fixtures:** member keys and sorted order; `persona_results` contents and shape; `persona_errors` membership and error code/type/originating member; `safety_violations` contents and order; `arbitration_metadata` (all five fields); `ClusterResult.logs` (entire assembled stream); parent context `metadata`/`memory_state`/`logs`/`provider_info` after merge-back; selected member under `first_non_empty`; W2-M1 declared cognition/config carriage; declared identity/version/binding.

**Adjudicated variable fields (explicit allowlist, rationale recorded):**
1. Error `context_snapshot.logs` — fork-local; prior members' log lines were never concurrently knowable to a failing member (sequential snapshots carried prior members' lines). Semantics compared (error identity/type/member equality); the `logs` divergence is the concurrency-isolation consequence.
2. Provider backend call **order** — set-equal, order varies with completion (backend call log asserted as a set; W2-M1 flagship assertion already set-based).
3. Actual completion order — inherent; controlled-barrier schedules make it deterministic per test.

An unexpected changed field is a test failure until adjudicated.

### Decision 9 — Single-member clusters

Routed through the coordinator too — uniform code path (no sequential special case), evidenced by G01 against the sequential oracle.

## 4. Baseline

| Population | Result (this session, exact) |
|---|---|
| `tests/unit/test_ws2_w2m1_cognition_carriage.py` | 18 passed |
| `tests/unit/test_cluster_executor.py` | 7 passed |
| `tests/unit/test_ws4_parallel_coordinator.py` | 48 passed |
| **Combined** | **73 passed, 0 failed, 0 skipped** (command: `python3 -m pytest <three paths> -q`) |

These are the W2-M2.0 entry baselines; they are historical baselines, not W2-M2 results (W2-M2.3 records actuals).

## 5. Blast-radius estimate

| Surface | Change |
|---|---|
| `chorais/runtime/cluster_executor.py` | ONLY production file: replace sequential member loop with coordinator join + post-join projection/merge-back; private helpers only (context fork, PersonaExecutor fork factory, projection seam). `_route_personas`, `_arbitrate`, `arbitration_metadata`, `ClusterResult` schema, all public signatures, log line vocabulary, error vocabulary — unchanged. |
| `tests/unit/test_ws2_w2m2_fanout.py` | NEW focused suite (34 test-matrix cases G01–G06, D01–D07, C01–C08, I01–I05, R01–R06, P01–P02). |
| Everything else | UNCHANGED — `parallel_coordinator.py`, `persona_executor.py`, `stage_executor.py`, `runtime_loop.py`, `scena_executor.py`, `assembly_executor.py`, freeze manifest, pins, fixtures, grammar: no edits planned. |

W2-M1 behaviour is a strict invariant of this design (byte-identical stable observables), so regression risk is concentrated in the touched loop; the W2-M1 18-test suite, managed-Scena 106, and WS-4 48 suites directly guard it.

## 6. W2-M2.0 STOP check (commission §4)

**No material contract mismatch found.** The commission's binding constraints map onto verified contracts without conflict:

- Coordinator reuse: `ParallelCoordinator` public API covers every required capability (participant ordering, outcome records, bounded drain, deterministic assertion) — no coordinator change needed.
- Ceiling: dispositioned as the pool bound (§2.4) — no invented number, no silent unbounded dispatch.
- Context isolation: sanctioned `.clone()` + the three-shape fork helper (§2.5, decision 1) resolves every inventoried hazard (§2.6) without touching shared-mutation surfaces.
- Byte-equality: the delta merge-back + worker-emitted fragments + sorted-order projection make all stable observables reproducible (decision 8 allowlist is complete and non-silent).
- Abort semantics: explicitly reproduced via post-join re-raise (decision 4), with the concurrent-abort difference adjudicated rather than hidden.
- No protected surface, pin, pause, FCQR status, CLE state or governance contract is touched by the design.

Design gate PASSED. Proceeding to W2-M2.1 (bounded implementation) under the issued commission; next controlled gate is the W2-M2 milestone return (D1..D7 + AC-01..AC-12 + 34-case matrix), STOP at Authority review.

— W2-M2-D1 END —

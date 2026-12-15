# H1 D1 — Recovery Capability Inventory (Addendum WS3-D-H1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H1)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Classification: INVESTIGATION AND RECORDS ONLY — NO RECOVERY IMPLEMENTATION AUTHORISED

## 0. Scope and method

This inventory classifies the canonical Chorais runtime's current recovery capabilities
against eight commissioned questions (D1–D8). Classification bands: **Already
implemented / Component-supported / Contract-supported / Requires bounded extension /
Requires new architecture / Unsupported**. Every claim is evidence-backed by file:line
references in the repository as of 2026-12-15. No implementation was performed and none
is authorised by this deliverable (Addendum WS3-D-H1 mandate: investigation only).

**Headline determination:** the canonical runtime has **no execution-level suspension,
checkpoint, rehydration, or mid-stage recovery machinery**. What exists is (1) an
in-memory, mutable `RuntimeState` that is unconditionally reset at loop entry, (2)
deterministic replay via identical event-id re-execution — explicitly *not* state
restoration (ADR-0113 Principle 3; RATIFIED, `docs/adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md`),
and (3) memory persistence via boundary-routed backends (opt-in SQLite). Recovery is
therefore a **future architecture concern**, recorded as RC-WS3D-1 (H1-D6) with an
allocated ADR candidate CAND-0162.

## D1. Stage-boundary suspension — **Requires bounded extension**

- The stage boundary is a natural hook: `DefaultRuntimeLoop.run`
  (`chorais/runtime/runtime_loop.py:198–778`) iterates the frozen transition graph,
  publishing `stage_execution_start` / `stage_execution_end` events (~L447, ~L503) and
  re-routing via `transition_router.route()` (L580).
- The state to preserve is a small, slots dataclass — `RuntimeState`
  (`chorais/runtime/runtime_classes.py:468–490`) — serialisable in principle, though
  `accumulated_outputs: dict[str, Any]` (L475) may hold non-JSON-native values produced
  by tool calls.
- **Blocker:** the loop unconditionally resets state at entry —
  `state.current_stage_id = entry_stage_id; state.stage_counter = 0; state.logical_time
  = 0; state.terminated = False` (`chorais/runtime/runtime_loop.py:274–277`). A
  resume-mode entrypoint that skips the reset and validates the checkpoint against the
  plan's frozen stages (`runtime_classes.py:462–463`) is the bounded extension.
- No notion of persistent or checkpointable state exists anywhere in the loop today.

## D2. Mid-stage interruption behaviour — **Unsupported**

- Stages execute synchronously inside `stage_executor.execute`; there is no suspension
  or exception protocol preserving partial stage state. On error, only `__last_error__`
  is recorded in `accumulated_outputs` (reserved key, `chorais/runtime/stage_executor.py:75–84`)
  and consumed by `error`-predicate transitions (`ExecutableTransition`,
  `chorais/runtime/executable_plan.py:18–24`; predicate normalisation L131–146 — `goto`
  lowers to `always`).
- `stage_locals` is stage-scoped mutable working state — anything mid-stage is lost on
  process death.

## D3. Execution checkpoint — **Requires bounded extension** (state fields) / **Requires new architecture** (identity, completed/pending ledger)

| Checkpoint element | Classification | Where it lives today |
|---|---|---|
| Current stage | Bounded extension | `RuntimeState.current_stage_id` (`runtime_classes.py:470`) |
| Completed stages | **New architecture** | No ledger exists — only in-memory `stage_execution_end` trace events (`runtime_loop.py:~503`) and `stage_counter` (L472) |
| Pending stages | **New architecture** | Derivable only from `plan.transition_graph` plus a completed-set that does not exist |
| Accumulated outputs (incl. reserved keys) | Bounded extension | `RuntimeState.accumulated_outputs` (L475); reserved keys `stage_executor.py:75–84` |
| Join evidence | Bounded extension | `__ws3b_join_results__` (`stage_executor.py:94`; eligibility from coordinator join evidence — `merge_order` / `decision.winner`, L87–94) and `__ws4_join_evidence__` (`stage_executor.py:82`); join-flush metadata rides in `stage_execution_end` events (`runtime_loop.py:~499–502`) |
| Deferred-participant buffer | **New architecture** | `deferred_stage_ids` is a **local variable** in `run()` (`runtime_loop.py:291`) — not in `RuntimeState`; lost on process death |
| Execution identity | **New architecture** | `ExecutionIdentity` exists (`chorais/natos/execution_identity.py:24–38` — hash-derived replay-stable `execution_id`, UUID `run_id`, per-replay `play_id`) but is natos-side and **unwired into the runtime loop**; `from_existing()` (L91–107) is docstring-motivated for resume but has no consumer |
| Memory references | Component-supported | `RuntimeState.memory_deltas` (L476); durable memory behind `MemoryBackendProtocol` (`chorais/runtime/memory_adapter.py`) and the boundary (`chorais/memory/boundary.py`) |
| Governance context | Contract-supported (see D8) | Per-execution `PersonaRuntimeContext.governanceMetadata` — **not** stored in `RuntimeState`; `_policy_state` in `accumulated_outputs` is circuit-breaker state only (`stage_executor.py:3243–3284`) |
| Replay info | Contract-supported | Digest chain binds loop-entry state snapshot + lossless transition records (`runtime_loop.py:280–282`; `_snapshot_runtime_state` L1514–1532; `_record_state_transition` L1534+) → `StateTransitionSnapshot`; `RuntimeResult` assembly `_result()` (`runtime_loop.py:1482–1512`) |

## D4. Rehydration in a new process — **Unsupported** (execution state) / **Component-supported** (memory, identity)

- Execution state: nothing persists `RuntimeState` outside the process; re-entering the
  loop always resets it (`runtime_loop.py:274–277`).
- Memory: `SQLiteMemoryBackend` (`chorais/memory/backends/sqlite_memory.py:15–22`) is
  durable across executions when opted in — tables `memory_entries` + `memory_kv`,
  commit-per-write (L87, L125; cf. test `test_value_persists_across_backend_reopen`).
  The in-process default (`DefaultMemoryAdapter`'s `InMemoryBackend`,
  `chorais/runtime/memory_adapter.py:69–113, 117`) does not survive.
- Identity: `ExecutionIdentity.from_existing()` (`chorais/natos/execution_identity.py:91–107`)
  is the only existing rehydration-shaped primitive; it is not consumed by any recovery path.
- Boundary doctrine already reserves the vocabulary: continuity classes
  `EXECUTION_ONLY ⊂ RESTART_SURVIVABLE ⊂ DEPLOYMENT_SURVIVABLE`, with
  "Replay-Survivable deliberately absent" (`chorais/memory/boundary.py:208–218`).

## D5. Restart semantics for a partially-completed stage — **Unsupported**

No partial-stage state is retained or restorable. The error path records only
`__last_error__` and routes via `error`-predicate transitions; there is no
restart-from-offset, no tool-invocation cursor, no stage-locals preservation. The only
"restart" machinery found is `RuntimeAdmissibilityEngine.restart_from_stasis`
(`chorais/runtime/admissibility.py:1324+`) — an **audit-event-gated re-admission, not
state restoration** — plus provenance `restart_chain` schemas
(`chorais/execution/canonical_registry_contract.py:149–159`) and `RestartEventChain`
in `cli/runtime_cli.py`, all of which operate on event/audit lineage, not execution state.

## D6. Side-effect safety on repeated tool invocation — **Unsupported** (runtime) / **Contract-supported** (replay only)

Every `ToolInvocationRequest` carries `stage_id`, `invocation_index`, `call_kind`,
`persona_id` (`chorais/runtime/runtime_classes.py:493–500`; constructed at
`stage_executor.py:576–586, 746–756, 1248`), and trace events `tool_invocation` /
`tool_result` record tool/provider/status (`stage_executor.py:2078–2085, 2091–2098`).
But there is **no idempotency key and no dedup ledger**; duplicates are detectable only
by comparing event-id sequences across replays (identical event ids — see D8/D7 of H1-D2
and CAND-0162 §Replay). A mid-stage crash followed by restart would re-invoke tools: no
at-least-once record persists outside the process. Detail: H1-D2 §4.

## D7. Concurrent participant recovery — **Unsupported**

WS-4 deferred participants fork per-participant `RuntimeState`
(`runtime_loop.py:1040–1049`) and merge via `ParallelCoordinator().join()` (L1086) into
`state.accumulated_outputs` (L1124–1125). The deferral queue (`deferred_stage_ids`,
L291) and forked states are ephemeral locals. On normal termination a
crossed-deferral-limit is loudly reported (`runtime.join.deferral_crossed_termination`),
but process death during deferral loses all deferred work silently — no journal, no
participant checkpoint. Join eligibility derives exclusively from coordinator evidence
(`stage_executor.py:87–94`), which exists only in-memory at join time.

## D8. Governance reauthorisation on resume — **Contract-supported**

Memory governance is per-request, not stored: `DefaultMemoryGovernanceEnforcer.validate_request`
mediates every read/write/search/delete (`chorais/runtime/memory_adapter.py:245–262`),
with policy from `context.governanceMetadata` (allowlist/denylist
`chorais/runtime/memory_governance.py:74–79`, op permissions L81–85, sensitive patterns
L92, retention L96–98) and a per-stage rate limit via
`state.stage_locals["__memory_ops__"]` (`memory_governance.py:100–106`). Because
governance context is reconstructed per-execution from the runtime context rather than
persisted in `RuntimeState`, a resumed execution would naturally re-derive it — which is
exactly what ADR-0113 P4 mandates (attribution + governance validation + valid space +
reachable substrate, realised at `chorais/memory/boundary.py`). The
`__memory_ops__` per-stage counter resets each stage by design, so resumed stages start
with fresh budgets — a semantic a checkpoint design must decide whether to preserve or
reset (REC-AD-10, UNRESOLVED aspects recorded in CAND-0162 §Open questions).

## Summary matrix

| # | Question | Classification |
|---|---|---|
| D1 | Stage-boundary suspension | Requires bounded extension |
| D2 | Mid-stage interruption behaviour | Unsupported |
| D3 | Execution checkpoint | Bounded extension (state) / New architecture (identity, ledger) |
| D4 | Rehydration in a new process | Unsupported (execution) / Component-supported (memory, identity) |
| D5 | Restart semantics for partially-completed stage | Unsupported |
| D6 | Side-effect safety on repeated tool invocation | Unsupported (runtime) / Contract-supported (replay) |
| D7 | Concurrent participant recovery | Unsupported |
| D8 | Governance reauthorisation on resume | Contract-supported |

---

*Investigation and records only. No recovery implementation is authorised by this
deliverable. Allocation of the future architecture decision: CAND-0162
(H1-D5 pointer; H1-D4 allocation report).*

# H1 D2 — Checkpoint and Rehydration Boundary Assessment (Addendum WS3-D-H1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H1)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Classification: INVESTIGATION AND RECORDS ONLY — NO RECOVERY IMPLEMENTATION AUTHORISED

## 1. Purpose

Enumerates the exact runtime state a stage-boundary checkpoint would need to capture,
and assesses the boundary between what exists today and what a future checkpoint /
rehydration mechanism must add. Companion to H1-D1 (capability classification) and
CAND-0162 (allocated ADR candidate, REC-AD-02).

## 2. Core `RuntimeState` fields (all would enter a stage-boundary checkpoint)

`chorais/runtime/runtime_classes.py:468–490` — `@dataclass(slots=True)`, mutable:

| # | Field | Line | Checkpoint note |
|---|---|---|---|
| 1 | `current_stage_id: str` | L470 | Direct capture; validated non-empty (`__post_init__` L480–482) |
| 2 | `logical_time: int` | L471 | Direct capture; must be ≥ 0 (L483–484) |
| 3 | `stage_counter: int` | L472 | Direct capture (L485–486) |
| 4 | `tool_invocation_counter: int` | L473 | Direct capture (L487–488) |
| 5 | `recursion_depth: int` | L474 | Direct capture (L489–490) |
| 6 | `accumulated_outputs: dict[str, Any]` | L475 | Includes reserved keys (§3); may hold non-JSON-native tool-produced values — serialisation contract required |
| 7 | `memory_deltas: dict[str, list[dict[str, Any]]]` | L476 | Per-stage memory-operation record; retention semantics on resume are an open decision (REC-AD-10) |
| 8 | `stage_locals: dict[str, Any]` | L477 | Stage-scoped working state; at a stage boundary this is the *next* stage's fresh locals, so capture is well-defined |
| 9 | `terminated: bool` | L478 | Direct capture |

## 3. Reserved keys inside `accumulated_outputs`

`chorais/runtime/stage_executor.py:75–84` (`WS3A_RESERVED_KEYS`, B-G-1: never
author-accessible) plus L94 (`WS3B_JOIN_RESULTS_KEY`):

| Key | Source | Checkpoint role |
|---|---|---|
| `_policy_state` | circuit-breaker state (`stage_executor.py:3243–3284`) | Runtime-internal policy state — **not** governance context (see §5) |
| `__last_error__` | error-path record | Carries last canonical error; feeds `error`-predicate transitions (`executable_plan.py:18–24`) |
| `__memory_ops__` | per-stage memory-op budget (`memory_governance.py:100–106`) | Budget resets per stage by design; resume semantics open (REC-AD-10) |
| `__binding_error__` | binding failure record | Capture for faithful continuation |
| `__tool_call_count__` | per-stage tool counter (`stage_executor.py:362, 2125–2127`) | Basis for invocation idempotency keys (REC-AD-07) |
| `__ws4_join_evidence__` | parallel join evidence | Capture to preserve coordinator evidence on resume |
| `__ws3b_join_results__` | completed parallel joins (`stage_executor.py:87–94`) | Eligibility derives exclusively from coordinator join evidence (`merge_order` / `decision.winner`) — never from scanning accumulated outputs; join-flush metadata rides in `stage_execution_end` events (`runtime_loop.py:~499–502`) |

## 4. Beyond-state needs (not in `RuntimeState`, required for a faithful checkpoint)

1. **Deferred-participant queue** — `deferred_stage_ids` is a local variable in `run()`
   (`chorais/runtime/runtime_loop.py:291`); forked per-participant `RuntimeState`
   instances (L1040–1049) merged via `ParallelCoordinator().join()` (L1086) into
   `state.accumulated_outputs` (L1124–1125). A checkpoint during deferral must journal
   the queue and any in-flight participant states, or declare parallel recovery
   out-of-scope fail-closed (REC-AD-08).
2. **Completed-stage ledger** — does not exist. Completed/pending sets must be derived
   from a new ledger or reconstructed from `stage_execution_end` trace events
   (`runtime_loop.py:~503`) — the latter are in-memory only (REC-AD-05).
3. **Execution identity** — `ExecutionIdentity` (`chorais/natos/execution_identity.py:24–38`):
   hash-derived replay-stable `execution_id`, UUID `run_id`, per-replay `play_id`;
   `from_existing()` (L91–107) exists but is unwired (REC-AD-04).
4. **Governance context reference** — per-execution `PersonaRuntimeContext.governanceMetadata`
   (`memory_governance.py:74–98`), enforced per-request (`memory_adapter.py:245–262`);
   a checkpoint must record enough to re-resolve or re-authorise it, never to resurrect
   it as authority (REC-AD-10; REC-P4).
5. **Replay/digest anchors** — the digest chain binds the loop-entry state snapshot plus
   lossless transition records (`runtime_loop.py:280–282`;
   `_snapshot_runtime_state` L1514–1532 — explicit comment: mutable state "never appears
   in the chain"; `_record_state_transition` L1534+ → `StateTransitionSnapshot`); plus
   `RuntimeLoopConfig.enforcement_mode`. A recovered run must enter this chain without
   breaking replay determinism for non-recovered runs (REC-AD-12).
6. **Plan binding** — which executable plan / `CanonicalScena` the state belongs to;
   the loop validates the frozen `plan.transition_graph` / `stages_by_id`
   (`runtime_classes.py:462–463`). Basis for compatibility validation (REC-AD-11).

## 5. Boundary assessment: exists vs missing

### Exists today

- Mutable in-memory `RuntimeState` with validated integer invariants
  (`runtime_classes.py:468–490`).
- Deterministic loop with published stage events and a stable transition model
  (`runtime_loop.py:198–778`; `executable_plan.py:18–24, 131–146`).
- Digest-chain entry-state snapshot and lossless transition records
  (`runtime_loop.py:1514–1532, 1534+`).
- Governance-mediated memory access per request (`memory_adapter.py:245–262`) with a
  per-stage budget (`memory_governance.py:100–106`).
- Durable memory opt-in (`chorais/memory/backends/sqlite_memory.py:15–22`; commit-per-write
  L87, L125; persistence across reopen verified by test).
- Boundary realisation of ADR-0110/0111/0113 (`chorais/memory/boundary.py`; doctrine
  L24–26: replay = "deterministic reconstruction by selection — never private-state
  resume, never checkpoint resurrection"; continuity classes L208–218 omit
  "Replay-Survivable" deliberately).
- Replay determinism: `test_abs_12_replay_identical_event_ids`
  (`chorais/tests/unit/test_ws3d_memory_absence_realisation.py:422–430`) — identical
  event-id lists and resolved metadata across runs; chains:
  `test_int_08_replay_identical_event_ids_with_chain`
  (`tests/unit/test_ws3c_interpolator_realisation.py:301`).
- Identity primitive: `ExecutionIdentity` + `from_existing()` (`natos/execution_identity.py`).
- Re-admission precedent: `RuntimeAdmissibilityEngine.restart_from_stasis`
  (`chorais/runtime/admissibility.py:1324+`) — audit-event gate, not restoration.

### Missing (what a checkpoint mechanism must add)

- Any persistence of `RuntimeState` (§2 fields + §3 reserved keys) — none exists; the
  loop resets state on every entry (`runtime_loop.py:274–277`).
- A resume-mode entrypoint (reset-skipping, plan-validated).
- Completed/pending-stage ledger (no in-memory or persisted population).
- Deferred-participant and parallel-state journaling (`deferred_stage_ids` L291 is
  process-local).
- Tool-invocation idempotency or an invocation journal — `ToolInvocationRequest`
  attribution exists (`runtime_classes.py:493–500`; `stage_executor.py:576–586, 746–756,
  1248`) and `tool_invocation` / `tool_result` events are recorded
  (`stage_executor.py:2078–2085, 2091–2098`), but nothing persists outside the process,
  so duplicate invocation after mid-stage crash is undetectable at runtime (REC-AD-07).
- Execution-identity wiring into the loop (REC-AD-04).
- Checkpoint persistence location and schema (REC-AD-03 — proposed Provider Memory via
  the boundary per ADR-0113 P4; substrate choice UNRESOLVED).
- Compatibility validation (plan-binding digest + schema version, fail-closed — REC-AD-11).
- Recovery/replay interaction contract (REC-AD-12).

## 6. Serialization caution

`accumulated_outputs: dict[str, Any]` (L475) and `stage_locals: dict[str, Any]` (L477)
are untyped value maps that may hold tool-produced objects. Any checkpoint format must
either constrain captured values to a serialisable profile or fail closed on
unserialisable state — compatible with REC-P6 (incompatible/unverifiable checkpoints
fail closed). This is a design obligation recorded in CAND-0162, not a decision made
here.

---

*Investigation and records only. No checkpoint, persistence or recovery mechanism was
implemented, and none is authorised by this deliverable.*

# WS4-D2-PARALLEL-EXECUTION-DESIGN-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D2)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§7 runtime priority; §14 zero-language-change outcome)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-PRIMITIVE-INVENTORY-01, WS4-D1-RUNTIME-SCHEDULING-ASSESSMENT-01 (+ dated addendum), WS4-D11 baseline matrix, WS4-D12-STRATEGY-CAPABILITY-MATRIX-01, `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`, `strategy-samples/`, concurrency fixture corpus (`tests/fixtures/concurrency/`), runtime source inspection 2026-12-13.
**Status:** COMPLETE — design recommendation for Authority review; implementation follows only within the Authorised Runtime Scope (Commission Addendum "Runtime Boundaries").
**Carried concerns visible:** RC-I11-1 (OPEN, ECOS-J), RC-P4-1 (OPEN, ECOS-J). Neither is created, concealed, or affected by this design.

---

## 1. Purpose

D2 specifies the runtime architecture that consumes the Chord scheduling semantics already represented in grammar → AST → EffectiveIR, per the strategy determination's preferred outcome: **zero parser, grammar, AST and EffectiveIR changes; runtime-only realisation**.

The design realises the Commission's scope (§2): scheduling semantics (sequential preserved, parallel fan-out, deterministic join), coordination semantics (ALL/ANY/NAMED/QUORUM per the strategy contract in D3), runtime behaviour (context isolation, timeout handling, cancellation posture, partial failures, failure propagation, coordination evidence) — with no second runtime, no second scheduler, no parallel governance pathway, and no alternate admission/provenance/replay pathway.

## 2. The authored execution model (fixture-grounded)

The concurrency fixture corpus determines the authoring model this design must consume:

| Fixture | Authored form | Model element |
|---|---|---|
| `parallel_fanout.chord` | `stage ResearcherA/B/C > parallel {}` | **Stage-level fan-out**: a `> parallel` stage is a fan-out participant |
| `wait_join.chord` | `stage JoinResults > wait ResearcherA, ResearcherB, ResearcherC { tool ProcessResults }` | **Stage-level join**: `> wait` names the required participant stages (NAMED join, P4-05) |
| `aggregate.chord` | `stage AggregateResults > aggregate { tool Normalize; tool Summarize }` | **Aggregation join**: `> aggregate` stage joins upstream participants and merges results |
| `parallel_actions.chord` | invocations inside a `> parallel { … }` block | **Invocation-level fan-out**: block invocations are within-stage participants (`StageIR.parallel_actions`, builder.py pinned: "invocations in a parallel block belong exclusively to parallel_actions") |
| `parallel_timeout.chord` | `timeout 30s continue` / `timeout 10s partial` / `timeout 750ms freeze` | **Timeout modes**: continue / partial / freeze (grammar tokens; `StageIR.timeout_ms`/`timeout_mode`) |
| `deterministic.chord` | `> deterministic` | Determinism assertion qualifier |
| `barrier.chord` | `> barrier <stage>` | Barrier qualifier (dispositioned §9) |
| `parallel_strategy.chord` / D12 samples | `> parallel strategy <name>` | Completion strategy (`StageIR.parallel_strategy: str`) |

Consequence: the WS-4 coordination model is **two-level**, with one shared participant abstraction and one coordinator implementation:

- **Level-S (stage participants)** — deferred `> parallel` stages executed concurrently; joined by a stage declaring `> wait` (required set) and/or `> aggregate` (merge), with an optional `> parallel strategy` refining completion.
- **Level-I (invocation participants)** — the invocations of a `> parallel { … }` block executed concurrently within their stage; the stage's own strategy governs completion.

Both levels use identical join machinery. Level-S is required by the language's join surface (`wait_for` names stages — linkage validation lives in the pinned IR builder and is **not** modified, so NAMED cannot be re-targeted at invocation names; D3 §6 records the Level-I NAMED deferral).

## 3. Realisation loci (complete and exhaustive)

Runtime inspection (2026-12-13) confirms the realisation surface is exactly four loci, all within the Authorised Runtime Scope:

| Locus | File | Current behaviour | WS-4 change |
|---|---|---|---|
| **L-ADMIT** (Locus B gate) | `chorais/chorais/scena/ast.py:381–420` (refusal), `:459–496` (config build) | Blanket loud refusal of every scheduling qualifier (`scena.materialisation.unsupported_scheduling_qualifier`); tool-stage config defaults `sequential_only: True` | Admit the **realised qualifier subset** (see §4) and carry the qualifier fields into `stage_config`; keep loud refusal for anything not realised (with-blocks, barrier, unrecognised strategies — per D3 §5) |
| **L-FANOUT-I** | `chorais/chorais/runtime/stage_executor.py:280–351` (`_execute_tool_stage`) | `sequential_only=False` → loud `runtime.stage.parallel_tools_unsupported` | When the stage carries an admitted parallel block, dispatch block participants through the coordinator instead of the sequential row loop; the refusal code remains for any un-admitted parallel posture (fail-closed default preserved) |
| **L-FANOUT-S** | `chorais/chorais/runtime/runtime_loop.py` (`DefaultRuntimeLoop.run`) | Strictly sequential transition-driven stage progression ("no implicit parallelism", contract docs `:60–64, 196–216`) | **Authored-explicit deferral**: a `> parallel`-marked stage is buffered (not executed); the flow advances via the existing transition router; on reaching a non-deferrable stage (join or ordinary stage), all buffered participants are dispatched concurrently through the coordinator, and the joining stage executes after the coordinator returns its join decision |
| **L-JOIN** | new `chorais/chorais/runtime/parallel_coordinator.py` | (does not exist) | Strategy registry, fan-out/fan-in execution, context isolation, timeout enforcement, cancellation posture, aggregation, join evidence (§5–§8) |

**Not touched:** pinned `chord/ir/builder.py` and `chord/ir/effective_builder.py` (qualifier extraction and carriage are already complete — the WS-4 problem has never been carriage); all WS-1 excluded surfaces (`tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `provider_backed_tools.py`, `admission_security_gate.py`, `providers/registry.py`, `provider/backend/interface.py`, `provider_runtime.py`, `delegated_provider.py`, `cli/provider_transport.py`, `chorais/execution/hub.py`, frozen tool vocabulary, probe distribution sources). The coordinator calls the existing `ToolInvokerProtocol` and `StageExecutor` paths unchanged; it wraps them, it does not reimplement or fork them.

## 4. L-ADMIT admission set (narrow, paired with consumption)

The gate moves from blanket refusal to **closed-vocabulary admission**, admitting only qualifiers whose runtime consumption lands in the same authorised change (determination §7 order: consumption first, admission in the same change — admission without consumption is the EBC-1 silent-discard anti-pattern):

| Qualifier | Admitted | Carriage into `stage_config` |
|---|---|---|
| `parallel` (stage marker) | YES | `execution_parallel: true` (drives L-FANOUT-S deferral) |
| `parallel-strategy` | YES, closed vocabulary only | `parallel_strategy: <normalised name>`; **unknown names fail loudly** (`scena.materialisation.unknown_parallel_strategy`, naming stage + authored name) — D3 §5 |
| `parallel-actions` (block invocations) | YES | block invocations carried as Level-I participants |
| `timeout` | YES | `timeout_ms: int`, `timeout_mode: "continue"\|"partial"\|"freeze"` (values validated against the authored vocabulary; any other value fails loudly) |
| `wait` | YES, on join stages | `wait_for: [<stage names>]` (names must resolve to stages — existing linkage semantics preserved; no pinned-surface change) |
| `aggregate` | YES | `aggregate_mode: true` (join + merge behaviour, D3 §8) |
| `deterministic` | YES | `deterministic: true` (determinism assertion, D3 §9) |
| `barrier` | **NO — remains REJECTED-LOUD** | Dispositioned §9 (DEFERRED-EXPLICIT) |
| with-blocks (persona-scoped) | **NO — remains REJECTED-LOUD** | Unchanged WS-1 posture; persona execution is WS-5 scope (Commission §3 non-goal) |
| persona/cluster/memory stage anchors | **NO — remain REJECTED-LOUD** | Unchanged dispatch posture; WS-5/WS-6 scope |

The existing WS-1 refusal text and conformance dispositions (`chord/conformance/dispositions.py:233–416`) receive a **dated conformance-register update** in the implementation change (registered fates move from REJECTED-LOUD to CONSUMED for the admitted set) — a records update, not a historical rewrite.

## 5. Coordinator architecture (L-JOIN)

### 5.1 Concurrency mechanism

- **`concurrent.futures.ThreadPoolExecutor`, scoped per coordination scope** (one pool per join event, created and shut down within the join). Participants are I/O-bound (System Probe `delayed_echo` shells out and waits on a subprocess); threads are the smallest mechanism that produces real temporal overlap (Gate WS4-I: behaviour measurably different from sequential) without introducing a second scheduler, an event loop, or process supervision.
- Participants execute **existing code paths unchanged**: Level-I participants run the same `_invoke_tool` governance→provider→subprocess chain used sequentially today; Level-S participants run the existing `DefaultStageExecutor.execute` against a forked state (§6).
- **No dispatch decisions during execution.** All scheduling decisions happen at the join point (barrier semantics): the coordinator is deterministic in its decisions; only wall-clock overlap varies. This is what makes replay (P4-10) and stable selection (P4-12) achievable without nondeterminism leakage.

### 5.2 Participant abstraction

```text
Participant:
  identity        participant key (D3 §2): "stage:<name>" | "tool:<target>#<index>"
  work            Level-S: full stage execution (existing executor)
                  Level-I: single tool invocation row (existing invoker chain)
  forked_state    isolated RuntimeState view (§6)
  status          pending → running → succeeded | failed | timeout | refused | abandoned
  evidence        per-participant events, outputs, terminal status, attribution
```

Participant statuses are a closed vocabulary; `refused` denotes governance refusal (subprocess never started — SP-08 posture preserved under concurrency, P4-11), `timeout` a join-side deadline expiry, `abandoned` a post-join straggler (§7).

### 5.3 Strategy registry

A closed registry keyed by the D3 strategy vocabulary (`all`, `first`, `any`, `named`, `quorum_<n>`). Each strategy implements one pure function over participant terminal states:

```text
decide(participant_statuses, required_set, quorum_n) ->
  COMPLETED(result_selection) | CONTINUE | FAILED(cause)
```

The coordinator owns all execution, isolation, timeout and evidence concerns; strategies own only completion policy. Unknown/malformed strategy names never reach the registry — they fail loudly at L-ADMIT (D3 §5), closing the open-vocabulary risk D12 §4.3 identified.

## 6. Context isolation design (Commission §7; validated by D4)

`RuntimeState` (`runtime_classes.py:464–486`) is mutated in place by the sequential executor and is not concurrency-safe. The coordinator therefore never shares mutable state across participants:

| State element | Isolation contract |
|---|---|
| `stage_locals` | Per-participant forked dict. Tool argument staging (`tool:<target>`) stays participant-local; merge per D3 §8 result-selection rules |
| `accumulated_outputs` | Participants write into forked state; coordinator merges at join in **authored source order** (never completion order) |
| `tool_invocation_counter` / `invocation_index` | **Pre-assigned at dispatch in authored source order** — each participant's `invocation_index` is allocated sequentially by the coordinator's single dispatching thread before any concurrent work begins. Deterministic, lock-free, collision-free |
| `stage_counter` | Owned by the loop; participants do not increment it (forked states carry read-only inheritance) |
| `current_stage_id` | Coordinator sets it once per coordination scope; forked participant states carry their own participant id |
| Trace events / `logical_time` | Participants buffer events into forked states with **participant-local** `logical_time`. At merge, the coordinator renumbers into the global logical-time sequence deterministically (merge order = authored source order; within-participant order preserved). Original local times are preserved in event metadata (`participant_logical_time`, `participant_key`) so no provenance is destroyed |
| `memory_deltas` | Tool participants perform no memory operations (tool-kind invocations only — non-tool kinds already fail loudly, `stage_executor.py:296–326`). A participant attempting a memory operation is refused loudly before execution; memory-in-participant execution is not authorised in WS-4 |
| Governance / provider bindings | Read-only inheritance from `PersonaRuntimeContext` (frozen dataclass); no participant can mutate context |

**D4 dependency (gate WS4-D):** the invoker/governance/adapter chain (excluded surfaces) must be callable concurrently. D4 will audit for shared mutable state in those surfaces. If an excluded surface proves non-reentrant, the coordinator narrows parallelism (serialises the unsafe segment) or the Executor returns to the Authority with evidence — no excluded-surface modification is contemplated.

## 7. Timeout and cancellation model (D5 direction, Commission §6)

Empirical fact recorded: `StagePolicy.timeout_ms` is built by `ExecutablePlanBuilder._build_stage_policies` (`executable_plan.py:348–360`) but **consumed by nothing** — carriage-without-consumption, exactly the WS-4 pattern. WS-4 makes it real.

**Recommended minimum coherent model — join-side deadline enforcement with deferred cancellation.** The coordinator enforces timeouts via `future.result(timeout=remaining)` against per-participant and per-scope deadlines; Python threads cannot be forcibly terminated, so:

| Authored mode | Realised semantics |
|---|---|
| `freeze` | On scope-deadline expiry the join stops waiting and the stage fails loudly (`runtime.join.timeout_freeze`); unfinished participants continue to natural completion but are **excluded from aggregation** (deferred cancellation) and recorded as `abandoned` stragglers with post-join evidence |
| `partial` | On scope-deadline expiry the join completes with the successful subset aggregated (`runtime.join.timeout_partial`, stage status records partial completion); timed-out participants recorded `timeout` |
| `continue` | Per-participant deadline: a timed-out participant is recorded `timeout` (a participant failure); the join continues per its strategy until strategy completion or scope deadline. Under `all`, participant timeouts therefore fail the stage with timeout-attributed participant failures |

- **Bounded straggler drain:** after the join decision, the coordinator waits a bounded grace (capped by outstanding participant deadlines) to record straggler terminal states as post-join evidence — never aggregated, never allowed to change the join result. This gives P4-04/P4-05 complete evidence (what happened to the losers) without weakening determinism.
- **Forced termination is out of scope.** Killing subprocesses would require process-group supervision inside excluded provider surfaces. Recorded as a standing limitation; escalation to the Authority only if a future commission requires hard cancellation.
- The two timeout layers (host `execution_limits.timeout_ms`, Chord-authored `timeout Ns MODE`) are reconciled: the authored per-stage scope deadline is min-ed with the host limit; the host limit cannot be loosened by authoring.

## 8. Governance, evidence and replay under concurrency

- **Governance parity (Gate WS4-E):** each participant independently traverses the unchanged governance path. A refused participant's subprocess never starts (refusal precedes invocation — P4-11); the refusal is recorded as participant status `refused` with full attribution; strategies treat refusal as participant failure (under `all` the stage fails; under `any` the join continues, etc.). No parallel governance pathway exists — one invoker, concurrent calls.
- **Join evidence (new, consumed by replay):** the coordinator emits a deterministic join-evidence record into stage events: strategy (normalised), participant keys in authored order, per-participant terminal status + attribution, completion order **as observed** (recorded, never used for decisions or merge order), timeout/cancellation actions, result selection. Replay reconstructs join semantics from this record; determinism assertions (P4-12) compare merge order, selected content and refusal attribution across runs while tolerating wall-clock variation.
- **`concurrency_determinism` / `seq` / `canonical_order` (J.2 metadata):** the deterministic merge order IS the enforcement — participants merge in authored source order, so the existing IR-internal sequence numbers become consumed-by-behaviour for the first time (primitive #16 moves from COMPONENT-REALISED toward RUNTIME-REALISED).
- **`> deterministic` assertion:** when authored, the coordinator additionally asserts and records that no completion-order information influenced result selection or merge order; violation is a loud runtime error.

## 9. Explicit dispositions (no speculative semantics)

| Construct | Disposition | Rationale |
|---|---|---|
| `> barrier <stage>` | DEFERRED-EXPLICIT (remains loud) | Its semantics (join point that waits for named stages and their transitive waits) are subsumed by `> wait` + default `all` strategy. Realising it in v1 adds no unique behaviour; inventing semantics for an unreached construct is the prohibited inverse posture (Addendum: Runtime Shall Serve the Language) |
| `stage_order` | DEFERRED-EXPLICIT (remains recorded, enforced only where it agrees with the sequential plan) | Concurrent reordering authority is not granted; deferral mirrors the WS-1 recorded-materialisation fate until a commission authorises ordering semantics |
| Level-I NAMED join | DEFERRED-EXPLICIT | `wait_for` names stages; invocation naming is not authorable without pinned-surface change (D3 §6) |
| Retry / backoff | NOT LANGUAGE-EXPRESSED (inventory #8/#9) | No realisation target without Authority input (WS4-PC-4); untouched |
| Persona/cluster/memory in parallel scopes | REMAIN LOUD | WS-5/WS-6 scope |

## 10. Implementation order (Determination §7)

1. **L-JOIN coordinator** (new module) — strategies, fan-out/fan-in, isolation, timeout, evidence; unit-tested against in-memory participant fakes.
2. **L-FANOUT-I** — `_execute_tool_stage` block dispatch through the coordinator.
3. **L-FANOUT-S** — loop deferral + concurrent dispatch of `> parallel` stages at join points.
4. **L-ADMIT** — gate admission of the realised subset **in the same change-set** as steps 1–3 land and their behaviour tests pass; conformance-register dated update.
5. System Probe conformance: P4-01..P4-12 via `delayed_echo` staggered delays (A=6s, B=2s, C=4s per Commission WS4-B); STG-01..STG-07 per strategy; D4 isolation assessment; D6–D10 evidence.

Standing pauses, R-17-6, and WS-1 exclusions are unaffected; no step touches a pinned or excluded surface. XM8: the modified files (`scena/ast.py`, `runtime_loop.py`, `stage_executor.py`, new `parallel_coordinator.py`) are outside the pinned manifest; any manifest impact discovered is recorded in the freeze ledger for Authority action — none is executed unilaterally.

## 11. Risks and open dependencies

| Risk | Mitigation |
|---|---|
| Excluded-surface thread-safety unknown (governance/adapters) | D4 audit gate before default-on; serialise-unsafe-segment fallback or Authority return |
| Wall-clock variance in completion order | Barriers at decision points; authored-order merges; observed order recorded but never decision-bearing |
| Straggler subprocesses outliving the run | Bounded drain for evidence; OS-level completion is natural; forced termination out of scope (§7) |
| Loop deferral interacting with decision/error/terminal stages | Non-deferrable stage kinds (decision, error, terminal, non-parallel ordinary stages) always flush the deferral set first; a deferral set crossing a termination boundary fails loudly rather than silently discarding participants (EBC-1) |
| `sequential_only` legacy config paths | Refusal code retained for un-admitted parallel postures; regression corpus (G.3/G.4/G.5, `tests/test_g3_parallel_aggregate.py` etc.) re-run to prove no silent semantic change to sequential compositions |

---

*Prepared under the WS-4 commission and strategy-semantics determination. D2 recommends; the Authority disposes. All source references verified 2026-12-13. Pinned and excluded surfaces untouched by this document.*

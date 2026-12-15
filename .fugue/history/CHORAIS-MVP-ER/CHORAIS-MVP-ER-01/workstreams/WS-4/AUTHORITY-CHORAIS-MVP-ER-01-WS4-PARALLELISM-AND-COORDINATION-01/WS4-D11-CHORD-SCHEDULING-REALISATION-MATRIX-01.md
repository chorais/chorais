# WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Addendum WS4-A §3, §7)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Deliverable:** D11 — Chord Scheduling and Coordination Realisation Matrix
**Status:** PRE-IMPLEMENTATION BASELINE (statuses reflect the state at WS-4 opening; updated at WS-4 completion with execution evidence)

Required statuses: DESIGN-REALISED · CONTRACT-REALISED · COMPONENT-REALISED · RUNTIME-REALISED · END-USER-REALISED · DEFERRED · REJECTED-LOUD.
Every row carries source references; execution evidence is added as realisation proceeds (currently: none for unrealised rows).

Columns: **Grammar** (authored form exists) · **AST** (parser represents) · **EffectiveIR** (survives lowering) · **Runtime Consumer** (materialiser/runtime receives) · **Runtime Behaviour** (behaviour changes) · **Evidence** · **Status**.

## Matrix

| Construct | Grammar | AST | EffectiveIR | Runtime Consumer | Runtime Behaviour | Evidence | Status |
|---|---|---|---|---|---|---|---|
| Sequential execution | ✓ default stage flow | ✓ StageAST/TransitionAST | ✓ StageIR.transitions | ✓ DefaultStageExecutor dispatch (`stage_executor.py:152–180`) | ✓ deterministic order | WS-1 Phase 3/4/5 execution records | **END-USER-REALISED** (WS-1) |
| Parallel (`> parallel`) | ✓ `Chord.g4:472–475` | ✓ `ParallelQualifierAST` (`parser/ast.py:581–594`) | ✓ `StageIR.parallel_mode` (`types.py:773`) | ✗ Locus B loud refusal (`chorais/scena/ast.py:392–409`) | ✗ | `parallel_fanout.chord`; dispositions `scena.parallel_mode` | **REJECTED-LOUD** (WS-1 posture; WS-4 target → RUNTIME-REALISED) |
| Fan-out (`> parallel { inv }`) | ✓ block form | ✓ `ParallelQualifierAST.invocations` | ✓ `StageIR.parallel_actions` (`types.py:774`) | ✗ Locus B (token `parallel-actions`) | ✗ | `parallel_actions.chord`, probe_6b `Fanout` fixture | **REJECTED-LOUD** (WS-4 target) |
| Fan-in | ◐ via `> aggregate` + `> wait` | ✓ | ✓ | ✗ | ✗ | derived composition | **CONTRACT-REALISED** |
| Aggregation (`> aggregate`) | ✓ `Chord.g4:502–505` | ✓ | ✓ `StageIR.aggregate_mode` | ✗ Locus B | ✗ | `aggregate.chord`; dispositions `scena.aggregate_mode` | **REJECTED-LOUD** (WS-4 target) |
| With-blocks (persona-scoped) | ✓ G.4 | ✓ | ✓ `WithBlockIR` | ✗ separate loud token (`scena/ast.py:441–450`) | ✗ | `test_g4_with_blocks.py` | **REJECTED-LOUD — REMAINS** (persona execution = WS-5 scope; WS-4 non-goal) |
| Timeout (`timeout Ns MODE`) | ✓ `Chord.g4:476–485` | ✓ | ✓ `timeout_ms`/`timeout_mode` | ✗ Locus B (token `timeout`) | ✗ | `parallel_timeout.chord` (continue/partial/freeze); dispositions `scena.timeout_ms` | **REJECTED-LOUD** (WS-4 target) |
| Timeout modes (continue/partial/freeze) | ✓ | ✓ | ✓ | ✗ | ✗ | same | **REJECTED-LOUD** (WS-4 target) |
| ALL join (derived) | ◐ derived | ◐ | ✓ edges | ✗ | ✗ | D3 to fix mapping | **CONTRACT-REALISED** (derived; WS-4 target) |
| ANY join (first-success) | ✗ | ✗ | ✗ | ✗ | ✗ | none — not expressible | **DESIGN-REALISED only** — WS4-PC-4 Authority decision input (SC-1) |
| NAMED join (`> wait A, B`) | ✓ `Chord.g4:498–501` | ✓ | ✓ `wait_for` + `DependencyEdgeIR` (ORD-13) | ✗ Locus B (token `wait`) | ✗ | `wait_join.chord`; dispositions `scena.wait_for` | **REJECTED-LOUD** (WS-4 target — maps to Commission P4-05) |
| QUORUM join (N-of-M) | ✗ | ✗ | ✗ | ✗ | ✗ | none — not expressible | **DESIGN-REALISED only** — WS4-PC-4 Authority decision input (SC-2) |
| Barrier (`> barrier <stage>`) | ✓ `Chord.g4:490–493` | ✓ | ✓ `barrier_stages`, `DependencyEdgeIR.barrier` (ORD-14) | ✗ Locus B | ✗ | `barrier.chord`; dispositions `scena.barrier_stages` | **REJECTED-LOUD** |
| Determinism assertion (`> deterministic`) | ✓ `Chord.g4:494–497` | ✓ | ✓ `StageIR.deterministic` | ✗ Locus B | ✗ | `deterministic.chord` | **REJECTED-LOUD** |
| Parallel strategy (`> parallel strategy <name>`) | ✓ `Chord.g4:486–489` | ✓ | ✓ `StageIR.parallel_strategy` | ✗ Locus B | ✗ | `parallel_strategy.chord` | **REJECTED-LOUD** |
| Dependency edges (derived) | ◐ derived from wait+barrier | ◐ | ✓ `dependency_edges` (`builder.py:1199–1213`) | ✗ loud via linkage | ✗ | dispositions `scena.dependency_edges` | **REJECTED-LOUD (via linkage)** |
| Explicit stage order (`stage_order`) | ✓ scena-level | ✓ | ✓ recorded | ◐ recorded-only (`recorded_materialisation`) | ✗ | dispositions `effectiveir.stage_order` | **DEFERRED** (→ WS-4 by dispositions register) |
| Concurrency determinism (scena) | ✓ scena-level | ✓ | ✓ | ◐ provenance projection (`scena_provenance.py:91–97`) | ✗ no enforcement | dispositions `effectiveir.concurrency_determinism` | **DEFERRED** (→ WS-4) |
| Determinism metadata (seq/canonical_order/logical_tick) | ✗ IR-internal (not source syntax) | ✗ | ✓ `StageIR.seq/canonical_order/logical_tick` (J.2) | ◐ | ✗ enforcement | ORD-1/ORD-20/TS-1 | **COMPONENT-REALISED** (WS-4 target: enforcement) |
| Replay metadata (RPL-1…8) | ✗ IR-internal | ✗ | ✓ `StageIR.replay_metadata` | ◐ provenance projection | ✗ | WS-1 Phase 4 replay evidence (invocation-level) | **COMPONENT-REALISED** (WS-4 target: join-level replay) |
| Failure handling (`on_error`, error stage) | ✓ | ✓ | ✓ | ✓ dispatch | ✓ | WS-1 Phase 4 failure propagation | **RUNTIME-REALISED** (preserve) |
| Cancellation | ✗ (freeze mode nearest) | ◐ | ◐ | ✗ | ✗ | D5 to determine minimum model (SC-3) | **DESIGN-REALISED only** |
| Partial completion (`timeout partial`) | ✓ | ✓ | ✓ | ✗ | ✗ | `parallel_timeout.chord` PartialWorker | **REJECTED-LOUD** (WS-4 target) |
| Retry | ✗ (implicit self-loop note only, `builder.py:1496–1501`) | ✗ | ◐ flag | ✗ | ✗ | none | **NOT-CLASSIFIED** (recorded per WS4-I; Authority input if required) |
| Backoff | ✗ | ✗ | ✗ | ✗ | ✗ | none | **NOT-CLASSIFIED** (recorded per WS4-I) |
| Stage coordination (composite/entry/transitions) | ✓ | ✓ | ✓ | ✓ | ✓ | WS-1 composite execution evidence | **END-USER-REALISED** (WS-1, sequential) |
| In-stage parallel tool calls | ✗ (not authored; runtime rejects) | ✗ | ✗ | ✓ `runtime.stage.parallel_tools_unsupported` (`stage_executor.py:345–350`) | ✗ loud | dispositions | **REJECTED-LOUD — preserve until WS-4 coordinator exists** |
| Host execution limits (timeout_ms/max_stages/max_tool_calls; concurrency_limit/rate_limit) | ✗ host config | ✗ | n/a | ✓ `run_chord.py:488–492, ~120` | ✓ | WS-1 governance evidence | **RUNTIME-REALISED** (host-level; D5 reconciles with Chord timeout) |
| Stage-kind anchors persona/cluster/memory | ✓ | ✓ | ✓ `stage_type` | ✓ loud at dispatch | ✗ (refusal) | dispositions `scenastageanchor.*` | **REJECTED-LOUD — REMAINS** (WS-5/WS-6 scope) |

## Notes

- The WS-4 realisation surface is concentrated in rows marked "WS-4 target": all are currently REJECTED-LOUD or CONTRACT-REALISED with no runtime consumer. Realisation = admit at Locus B **only together with** implemented runtime consumption, then extend Status to RUNTIME-REALISED with execution evidence, then END-USER-REALISED via the five WS-1 entry points.
- Rows marked REMAINS stay loud throughout WS-4 (persona/cluster/memory anchors, with-blocks) — their semantics depend on persona execution, which is out of WS-4 scope.
- SC-1 (ANY) and SC-2 (QUORUM) rows cannot progress without Authority decision input (WS4-PC-4); they are recorded here so no primitive silently disappears (WS4-I).
- Post-implementation, each updated row must link: Chord source → EffectiveIR representation → runtime consumer → execution evidence (WS4-K end-to-end traceability).

---

*Pre-implementation baseline under AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01. No implementation performed; no status advanced.*

## Addendum (2026-12-13): AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01

Per the binding strategy-first determination and its empirical validation (D12 matrix, parse probe), the following matrix rows are updated as dated corrections (original baseline rows above preserved):

| Construct | Grammar (updated) | AST | EffectiveIR | Runtime Consumer | Behaviour | Evidence | Status (updated) |
|---|---|---|---|---|---|---|---|
| ANY join | ✓ via `> parallel strategy any` (parses; probe-verified) | ✓ | ✓ `parallel_strategy` | ✗ Locus B refusal | ✗ | `strategy-samples/strategy_any.chord`; D12 | **CONTRACT-REALISED (strategy-based)** — Authority decision input SC-1 withdrawn; runtime realisation target |
| QUORUM join | ✓ via `> parallel strategy quorum_2` (convention-encoded N; parses; probe-verified). Parenthesised `QUORUM(2)` does NOT parse (grammar has no strategy-argument production) | ✓ (encoded form) | ✓ `parallel_strategy` str | ✗ Locus B refusal | ✗ | `strategy-samples/strategy_quorum_underscore.chord`; D12 | **CONTRACT-REALISED (strategy-based, encoded form)** — Authority decision input SC-2 withdrawn for encoded form; parenthesised form available only via WS4-PC-6 |
| FIRST strategy (new row) | ✓ `> parallel strategy first` | ✓ | ✓ | ✗ | ✗ | D12 probe | **CONTRACT-REALISED** |
| ALL strategy (new row) | ✓ uppercase `strategy ALL` only — lowercase `all` is a reserved lexer token and fails | ✓ | ✓ | ✗ | ✗ | D12 probe | **CONTRACT-REALISED** (authoring asymmetry flagged) |
| NAMED strategy (new row) | ✓ `> parallel strategy named` (complements `> wait` participant naming) | ✓ | ✓ | ✗ | ✗ | D12 probe | **CONTRACT-REALISED** |
| Strategy registry (runtime) (new row) | n/a | n/a | n/a | ✗ absent — D2/D3 design target | ✗ | D12 §5–7 | **NOT-CLASSIFIED → design target** (must fail closed on unknown strategy names) |

---

## Addendum 2 (2026-12-13): WS-4 execution evidence — status flips per the realised subset

Original baseline rows and Addendum 1 are preserved above; no baseline row rewritten. This addendum records the post-implementation state. Source refs: `chorais/runtime/stage_executor.py` (F2, Level-I dispatch), `chorais/runtime/runtime_loop.py` (F3, Level-S deferral/join-locus flush/deadlines), `chorais/runtime/parallel_coordinator.py` (strategy registry + join decisions), `chorais/scena/ast.py` (F4/F4b, Locus B admission). Evidence: `tests/unit/test_ws4_probe_conformance.py` (P4-01..P4-12, STG chains; D7), `tests/unit/test_ws4_stage_executor_parallel.py`, `tests/unit/test_ws4_runtime_loop_parallel.py`, `tests/unit/test_ws4_parallel_coordinator.py`.

| Construct | Runtime Consumer (now) | Runtime Behaviour | Evidence | Status (updated) |
|---|---|---|---|---|
| Parallel (`> parallel`) | ✓ loop posture detection (Level-S) + executor block dispatch (Level-I); admitted at Locus B | ✓ stages defer / block invocations fan out concurrently | P4-02, P4-03 (Level-S aggregate locus) | **RUNTIME-REALISED** |
| Fan-out (`> parallel { inv }`) | ✓ executor fork per participant, context isolated | ✓ concurrent, distinct identities, no overwrites | P4-02; executor barrier-concurrency + keying tests | **RUNTIME-REALISED** |
| Fan-in | ✓ join loci (executor locus + loop `join_flush` locus) | ✓ participants flush at declared join points | P4-03..P4-07 | **RUNTIME-REALISED** |
| Aggregation (`> aggregate`) | ✓ join-locus merge, authored-order keys | ✓ deterministic merge; own invocations after join | P4-03 Level-S | **RUNTIME-REALISED** |
| Timeout (`timeout Ns MODE`) | ✓ `resolve_join_deadlines` (loop) + participant deadlines (executor); host clamp min-ed | ✓ per-participant deadline enforced | P4-07; executor host-clamp test | **RUNTIME-REALISED for `continue`; `partial`/`freeze` CONTRACT-REALISED (admitted, consumption pending — AI-6/RC-WS4-3)** |
| Timeout modes (continue/partial/freeze) | ✓ carried and admitted; only `continue` consumed | ✓ continue verified; partial/freeze semantics defined in D3 §7 | P4-07; D5 | **SPLIT — see timeout row** |
| ALL join (derived default) | ✓ coordinator `all` decision | ✓ completes after all; failures aggregated | P4-03, P4-08 | **RUNTIME-REALISED** |
| ANY join | ✓ coordinator `any` decision | ✓ first success decides; losers drained | P4-04, P4-12 | **RUNTIME-REALISED** |
| NAMED join | ✓ Level-S `wait_for` required set honoured; Level-I `named` → loud `runtime.join.named_required_set_unresolvable` | ✓ declared dependencies honoured | P4-05 | **Level-S RUNTIME-REALISED; Level-I DEFERRED-EXPLICIT (AI-3)** |
| QUORUM join (`quorum_<n>`) | ✓ coordinator quorum(n); n from convention-encoded identifier; impossible quorum loud at materialisation | ✓ completion after n successes; surplus abandoned | P4-06, P4-09 | **RUNTIME-REALISED** |
| Barrier (`> barrier`) | ✗ loud `scena.materialisation.unsupported_barrier_qualifier` | ✗ unchanged | ledger §5 | **REJECTED-LOUD — REMAINS** (WS-5/WS-6 scope) |
| Determinism assertion (`> deterministic`) | ◐ admitted and carried; **unreachable on parallel stages by grammar (one qualifier per stage)** — deterministic join evidence produced by default | ✓ join evidence deterministic core (P4-10); assertion pathway not separately authorable with parallel | P4-10; executor stability test; D10 AI-7 | **RUNTIME-REALISED (behaviour); authoring gap recorded → RC-WS4-1** |
| Concurrency determinism (scena) | ✓ enforcement real: merge order = authored order; completion order recorded, never decision-bearing | ✓ | P4-10/P4-12; coordinator pure-decision tests | **RUNTIME-REALISED** (was DEFERRED) |
| Determinism metadata (seq/canonical_order/logical_tick) | ✓ enforcement (contiguous logical time, unique event ids) | ✓ | executor continuity test | **RUNTIME-REALISED** (was COMPONENT-REALISED) |
| Replay metadata (RPL-1…8) | ✓ join-level replay evidence stable | ✓ | P4-10/P4-12; D9 | **RUNTIME-REALISED** (join level; golden-digest surface → RC-WS4-5) |
| Cancellation | ✓ deferred cancellation with bounded drain (D3 §4) | ✓ losers continue to natural completion, excluded, recorded `abandoned` | P4-04/P4-06/P4-07 drain records | **RUNTIME-REALISED (deferred model)** (was DESIGN-REALISED only) |
| Partial completion (`timeout partial`) | ✓ admitted | ✗ consumption pending | D5 | **CONTRACT-REALISED** |
| Retry / Backoff | ✗ | ✗ | — | **NOT-CLASSIFIED** (unchanged, recorded per WS4-I) |
| Explicit stage order (`stage_order`) | ◐ recorded-only | ✗ | — | **DEFERRED** (unchanged) |
| Strategy registry (runtime) | ✓ closed loud vocabulary; case-insensitive normalisation; unknown names fail loud pre-dispatch | ✓ | `test_unknown_strategy_fails_loud`; coordinator parametrised parse tests | **RUNTIME-REALISED** |
| With-blocks, persona/cluster/memory anchors | ✗ loud (unchanged) | ✗ | — | **REJECTED-LOUD — REMAINS** |

### Findings recorded this addendum (not status flips; visible per WS4-I)

| Finding | Disposition |
|---|---|
| `> deterministic` unreachable on parallel stages (grammar: one qualifier per stage) | Authority decision input AI-7; RC-WS4-1 |
| `strategy all` lowercase unauthorable (reserved token); `ALL` parses; runtime normalises case-insensitively | D12 §2 asymmetry; AI-1 |
| Level-I NAMED deferred with loud refusal | AI-3 / RC table (D10 §6) |
| Level-S `> wait X` over zero deferred participants silently no-ops (loudness only with deferred markers present) | Flagged, not enshrined as passing test; RC-WS4-2 |
| Level-S markers cannot carry work — any body invocation elevates the stage to Level-I | Recorded limitation; the language's authored join surface remains Level-S |
| `sequential_only` always true in materialised stage config | Dead carriage field recorded; no behavioural effect; noted for re-freeze hygiene review |

---

## Addendum 3 (2026-12-13): corrective phase — RC-WS4-2 and RC-WS4-3 resolution evidence (Addenda WS4-B/C/D)

Addenda WS4-B/C/D (binding, priority IMMEDIATE, PRE-CLOSURE) executed. Prior baseline rows and Addenda 1–2 preserved above; no row rewritten. Every corrective change stayed within the permitted surfaces (`parallel_coordinator.py`, `runtime_loop.py`, `stage_executor.py`); **zero grammar, parser, AST or EffectiveIR modification** (WS4-M, WS4-PC-5). Freeze digest chains in `WS4-FREEZE-DIGEST-LEDGER-01.md` §7.

### Corrective status flips

| Construct | Runtime Consumer (now) | Runtime Behaviour (now) | Evidence | Status (updated) |
|---|---|---|---|---|
| Timeout modes — `partial` | ✓ scope deadline enforced at the coordinator join (`parallel_coordinator.py` join loop, partial branch); flush-locus partial outcome carriage in `runtime_loop.py` | ✓ scope expiry → completed successes aggregated per strategy, distinguishable partial outcome (`timeout_partial` metadata + `runtime.join.timeout_partial` warning in canonical_errors, stage SUCCESS), unfinished excluded + bounded-drain attributable, late results never alter the join | T3-02, T3-03, T3-04, T3-08, T3-09 (host clamp), T3-12, T3-13, T3-14a, T3-14c, T3-15 | **RUNTIME-REALISED** (was CONTRACT-REALISED) |
| Timeout modes — `freeze` | ✓ scope deadline enforced at the coordinator join (freeze branch); explicit stage failure via loop flush | ✓ scope expiry → stop waiting, explicit `runtime.join.timeout_freeze` stage failure attributed to the authored timeout, unfinished drained post-join, late results cannot convert failure to success, no forced subprocess termination | T3-05, T3-06, T3-07, T3-14b, T3-15 | **RUNTIME-REALISED** (was CONTRACT-REALISED) |
| Timeout modes — `continue` | unchanged | unchanged | T3-01 (preserved), T3-16 (no regression) | **RUNTIME-REALISED** (preserved) |
| Host-limit precedence | ✓ `resolve_join_deadlines` clamps authored scope/participant deadlines to the host ceiling (never loosens) for all three modes | ✓ authored timeout may tighten only | T3-09 (Level-S host stage policy); executor host-clamp tests | **RUNTIME-REALISED — verified for all three modes** (was continue-only verified) |
| Invalid timeout mode | ✓ loud `runtime.join.invalid_timeout_mode` before dispatch (loop flush locus, `StrategyError` handlers corrected to `message=str(exc)` — four latent AttributeError crash sites fixed) | ✓ explicit failure, never silent admission | T3-10 | **RUNTIME-REALISED (loud refusal)** |
| Wait semantics (`> wait X`) | ✓ wait-target validation in `runtime_loop.py` against the actual coordination scope: valid-pending / valid-completed (outputs or trace evidence) / invalid-unavailable / empty scope | ✓ zero-deferral and unknown-target waits fail loudly with typed diagnostic `runtime.join.wait_without_participants`; completed dependencies succeed only with valid completion evidence; no synthetic completion | W2-01..W2-12 (13 tests) | **RUNTIME-REALISED** (was COMPONENT-REALISED with loudness gap; resolves RC-WS4-2) |
| Drain-evidence integrity (post-join attribution) | ✓ `parallel_coordinator.py` `_drain_stragglers` no longer skips futures completed between join decision and drain pass | ✓ every undecided/timeout straggler receives a drain record with post-join attribution; late results remain excluded from aggregation | T3-04, T3-08 (drain-evidence assertions); T3-12 determinism | **RUNTIME-REALISED** (corrective fix; closes D3 §7 evidence gap) |

### Findings recorded this addendum (dated corrections; original findings preserved)

| Finding (Addendum 2) | Corrective disposition |
|---|---|
| Level-S `> wait X` over zero deferred participants silently no-ops | **RESOLVED** — W2-03/W2-04: explicit `runtime.join.wait_without_participants`; RC-WS4-2 recommended RESOLVED (closure reserved to Authority) |
| `partial`/`freeze` CONTRACT-REALISED (admitted, consumption pending — AI-6/RC-WS4-3) | **RESOLVED** — full consumption evidenced (rows above); RC-WS4-3 recommended RESOLVED (closure reserved to Authority) |

### New findings recorded this addendum (WS4-I visibility)

| Finding | Disposition |
|---|---|
| **Level-S timeout authoring gap**: `ScenaWaitQualifier`/`ScenaAggregateQualifier` carry no `TimeoutClause` production — a Level-S join stage cannot author a timeout in Chord; Level-S timeout behaviour is reachable only by payload injection (T3-09/T3-14). Level-I `> parallel timeout …` is fully authorable. | Grammar-gap record; language-evolution destination (RC-WS4-1 lineage). NOT implemented (WS4-M). See Grammar Blast-Radius Report (session report). |
| **Entry-stage selection rule**: declared entry → metadata hint → unique graph root → **lexicographic-min root** (deterministic tie-break when the stage graph has multiple roots). | Recorded runtime rule; evidence: probe-conformance fixture naming (`Fan` unique root) and loop tests. |
| Latent `StrategyError` handlers used `exc.message` (attribute does not exist) — any strategy/timeout error at the loop flush locus would have crashed with `AttributeError` | **FIXED** (4 sites, runtime_loop.py flush locus); found by T3-10; recorded as a corrective digest-chain entry F3c (ledger §7.2) |

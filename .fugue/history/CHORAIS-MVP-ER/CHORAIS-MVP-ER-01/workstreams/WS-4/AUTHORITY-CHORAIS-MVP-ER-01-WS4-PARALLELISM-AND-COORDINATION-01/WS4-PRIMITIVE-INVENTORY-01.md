# WS4-PRIMITIVE-INVENTORY-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (incl. Addendum WS4-A)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-4
**Date:** 2026-12-13
**Fulfils:** Commission §4 Mandatory Primitive Inventory; Addendum WS4-A §4 (inventory), §5 (primitive realisation tests A–F), WS4-PC-3 (EffectiveIR priority)
**Status:** COMPLETE (pre-implementation inventory; statuses are pre-WS-4-realisation)

---

## 1. Purpose and method

This inventory locates and assesses every scheduling, concurrency and coordination primitive currently represented in the Chord language, its EffectiveIR, and the Chorais runtime, as required by Commission §4 and Addendum WS4-A §4. No primitive is omitted because it is currently non-functional; every primitive receives an A–F realisation classification (WS4-A §5).

The full chain was traced stage-by-stage before classification (WS4-PC-3 EffectiveIR priority):

```
Chord grammar (Chord.g4 / spec/chord.ebnf)
  → Parser AST (chorais/chord/parser/ast.py)
    → IR build (chorais/chord/ir/builder.py — XM8-pinned, preserved unchanged for WS-4)
      → EffectiveIR (chorais/chord/ir/types.py StageIR / DependencyEdgeIR / WithBlockIR)
        → Materialisation gate (chorais/chorais/scena/ast.py ScenaAST.from_effective_ir, Locus B)
          → Runtime dispatch (chorais/chorais/runtime/stage_executor.py DefaultStageExecutor)
```

Plus the inverse round-trip: `chorais/chord/ir/raising.py::_raise_stage_to_chord` re-emits `> parallel [timeout Ns MODE] [strategy NAME] { invocations }` with lossless canonical duration syntax (`_format_duration_ms`), proving the IR form round-trips to source.

### Structural coverage already in place (inherited, not created by WS-4)

The materialisation-gate comment (`chorais/chorais/scena/ast.py:381–391`) deliberately preserves the parse/lower/raise corpus for WS-4's structural coverage:

- `chorais/tests/test_g3_parallel_aggregate.py`
- `chorais/tests/test_g4_with_blocks.py`
- `chorais/tests/test_g5_timeout_semantics.py`
- `chorais/tests/fixtures/concurrency/` — `aggregate.chord`, `barrier.chord`, `deterministic.chord`, `full.chord`, `parallel_actions.chord`, `parallel_fanout.chord`, `parallel_strategy.chord`, `parallel_timeout.chord`, `wait_join.chord`
- WS-1 probe fixture `probe_6b.py` (`.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/`) includes a `parallel-fanout` source with `stage Fanout > parallel { ... }`

These confirm **A (Language Presence)** and **B (Structural Preservation)** for the qualifier family without any new fixture authoring.

---

## 2. The chain map (source references)

| Chain stage | Artefact | Reference |
|---|---|---|
| Grammar | `scenaStageQualifier` → parallel \| wait \| aggregate \| barrier \| deterministic; `scenaParallelQualifier: GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)?`; `timeoutClause: TIMEOUT DURATION_LITERAL timeoutMode`; `timeoutMode: CONTINUE \| PARTIAL \| FREEZE`; `scenaWaitQualifier: GT WAIT IDENTIFIER (COMMA IDENTIFIER)*`; `scenaAggregateQualifier: GT AGGREGATE`; `scenaBarrierQualifier: GT BARRIER IDENTIFIER`; `scenaDeterministicQualifier: GT DETERMINISTIC`; `scenaStrategyQualifier: STRATEGY IDENTIFIER` | `chorais/chord/grammar/Chord.g4:465–505`, keywords at `:1142–1152`; mirrored verbatim in `chorais/spec/chord.ebnf:455–486` |
| Parser AST | `ParallelQualifierAST { invocations, timeout_ms, timeout_mode, strategy }`; duration parsing `_duration_literal_to_ms` (ms/s/m/h) | `chorais/chord/parser/ast.py:581–594, 876–879` |
| IR build | `_extract_parallel_qualifier` (G.3/G.5/J.3: parallel_mode, parallel_actions, timeout_ms, timeout_mode, strategy); `_extract_wait_qualifier`; `_extract_aggregate_qualifier`; `_extract_barrier_qualifier`; `_extract_deterministic_qualifier`; dependency edges derived exclusively from wait_for + barrier_stages | `chorais/chord/ir/builder.py:1135–1167, 1199–1213, 1496–1566` (builder is XM8-pinned; preserved unchanged for WS-4) |
| EffectiveIR | `StageIR`: `parallel_mode`, `parallel_actions: list[InvocationIR]`, `wait_for: list[str]`, `aggregate_mode`, `with_blocks: list[WithBlockIR]`, `timeout_ms`, `timeout_mode`, `seq`, `canonical_order`, `logical_tick`, `parallel_strategy`, `deterministic`, `barrier_stages`, `dependency_edges: list[DependencyEdgeIR]`, `replay_metadata: dict[str, ValueIR]`, `stage_type` (persona\|cluster\|custom\|memory\|tool) | `chorais/chord/ir/types.py:757–794` |
| EffectiveIR aux | `DependencyEdgeIR { target_stage, seq, barrier: bool }` (ORD-13…16; wait_for retained as derived convenience view); `WithBlockIR { target, invocations }` (persona-scoped, `_all` supported); `InvocationIR.kind ∈ {tool, persona, cluster, memory, custom}` | `chorais/chord/ir/types.py:696–744, 721–725, 734–744` |
| EffectiveIR copy | `EffectiveIRBuilder._copy_scena_stages` deep-copies `with_blocks`, `timeout_ms`, `timeout_mode`, `seq` | `chorais/chord/ir/effective_builder.py:3348–3351` |
| Raising (round-trip) | `_raise_stage_to_chord`: `> parallel [timeout Ns MODE] [strategy NAME] { invocations }`, canonical duration re-parse | `chorais/chord/ir/raising.py:316–328, 356–377` |
| Materialisation gate (Locus B) | Any of `parallel` / `parallel-actions` / `timeout` / `parallel-strategy` / `wait` / `aggregate` / `barrier` / `deterministic` → raise `scena.materialisation.unsupported_scheduling_qualifier`; with-blocks → `scena.materialisation.unsupported_with_blocks` | `chorais/chorais/scena/ast.py:381–460` (checks at `:392–409`, raises at `:411–420`, `:441–450`) |
| Recorded-only carriage | `_RECORDED_MATERIALISATION_FIELDS` incl. `stage_order`, `concurrency_determinism`, `replay_metadata` — carried into `ScenaAST.recorded_materialisation`, never executed | `chorais/chorais/scena/ast.py:21–32, 254–257` |
| Provenance projection | `build_canonical_provenance` projects `concurrency_determinism` and `replay_metadata` as `CanonicalProjectionRecord` (recorded, digest-pinned, no enforcement consumer) | `chorais/chord/lowering/scena_provenance.py:79–98` |
| Runtime dispatch | `DefaultStageExecutor._execute_stage`: prompt \| tool \| decision \| composite \| terminal \| error \| custom → else loud `runtime.stage.unsupported_stage_type`; tool stage rejects parallel invocation: `runtime.stage.parallel_tools_unsupported` ("ToolStage only supports sequential execution"); composite recursion governance `max_composite_recursion_depth` | `chorais/chorais/runtime/stage_executor.py:152–180, 345–350, 502–525` |
| Host governance limits | `execution_limits` consumes `timeout_ms`, `max_stages`, `max_tool_calls` (host-level, not Chord-authored); governor `concurrency_limit` / `rate_limit` | `chorais/chord/bootstrap/run_chord.py:488–492, ~120, ~526–533` |
| Conformance dispositions | Machine-checkable register: scheduling qualifiers REJECTED-LOUD; `stage_order`, `concurrency_determinism`, `probe.sp13_parallel_readiness` DEFERRED-AUTHORISED → WS-4; `stage_type` dispatch CONSUMED; decision/composite/terminal kinds CONSUMED; persona/cluster/memory anchors REJECTED-LOUD at dispatch | `chorais/chord/conformance/dispositions.py:233–416, 425–489, 657–664` |

---

## 3. Primitive inventory (A–F classification)

Classification per Addendum WS4-A §5:
**A** Language presence (authored?) · **B** Structural preservation (survives to EffectiveIR?) · **C** Runtime materialisation (does the runtime receive it?) · **D** Runtime consumption (does it change runtime behaviour?) · **E** Observable execution · **F** Replay evidence.

✓ = present/behaves · ✗ = absent/does not · ◐ = partial (explained).

### 3.1 Commission §4 minimum list

| # | Primitive | A | B | C | D | E | F | Status (R-framework) |
|---|---|---|---|---|---|---|---|---|
| 1 | Sequential execution | ✓ (default stage flow, transitions) | ✓ | ✓ | ✓ (DefaultStageExecutor sequential dispatch) | ✓ (entire WS-1/Phase 4/5 evidence) | ✓ | **RUNTIME-REALISED** (existing; WS4-A gate must preserve) |
| 2 | Parallel execution (`> parallel` qualifier) | ✓ (`stage X > parallel`; `Chord.g4:472–475`) | ✓ (`StageIR.parallel_mode`) | ✗ (Locus B loud refusal `scena.materialisation.unsupported_scheduling_qualifier`) | ✗ | ✗ | ◐ (round-trip raising proves structural determinism; no execution replay) | **CONTRACT-REALISED, RUNTIME-UNREALISED** (REJECTED-LOUD at materialisation per WS-1 dispositions `scena.parallel_mode`) |
| 3 | Fan-out (`> parallel { invocations }` block) | ✓ (`ParallelQualifierAST.invocations`; fixture `parallel_fanout.chord`; probe_6b `Fanout > parallel`) | ✓ (`StageIR.parallel_actions`) | ✗ (same Locus B refusal, token `parallel-actions`) | ✗ | ✗ | ◐ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.parallel_actions`) |
| 4 | Fan-in | ◐ (expressible only as `> aggregate` + `> wait` composition; no explicit fan-in construct) | ✓ (via `aggregate_mode` + `wait_for`) | ✗ | ✗ | ✗ | ✗ | **CONTRACT-REALISED, RUNTIME-UNREALISED** |
| 5 | Aggregation (`> aggregate`) | ✓ (`scenaAggregateQualifier`) | ✓ (`StageIR.aggregate_mode`) | ✗ (Locus B refusal) | ✗ | ✗ | ✗ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.aggregate_mode`) |
| 5a | Aggregation with-blocks (`with <persona> {...}`) | ✓ (G.4) | ✓ (`WithBlockIR`) | ✗ (separate loud token `scena.materialisation.unsupported_with_blocks`) | ✗ | ✗ | ✗ | **CONTRACT-REALISED, RUNTIME-UNREALISED — REMAINS LOUD**: persona-scoped execution is a WS-4 non-goal (Commission §3; persona cognition belongs to WS-5). Not a WS-4 realisation target. |
| 6 | Timeout (`timeout DURATION MODE`) | ✓ (`Chord.g4:476–482`; fixture `parallel_timeout.chord`: `timeout 30s continue`, `timeout 10s partial`, `timeout 750ms freeze`) | ✓ (`StageIR.timeout_ms`, `timeout_mode`) | ✗ (Locus B refusal token `timeout`) | ✗ | ✗ | ◐ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.timeout_ms`) |
| 7 | Completion mode (timeout modes: continue/partial/freeze) | ✓ (same clause) | ✓ (`timeout_mode`) | ✗ | ✗ | ✗ | ✗ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.timeout_mode`) |
| 8 | Retry | ✗ (no grammar token; only an IR note that implicit self-loops "typically indicate a retry loop", `builder.py:1496–1501`) | ◐ (implicit_self_loop flag) | n/a | ✗ | ✗ | ✗ | **NOT LANGUAGE-EXPRESSED** — no realisation target without Authority input (WS4-PC-4) |
| 9 | Backoff | ✗ (no grammar token, no AST/IR field) | ✗ | ✗ | ✗ | ✗ | ✗ | **NOT LANGUAGE-EXPRESSED** — Authority input required if ever realised |
| 10 | Failure handling | ✓ (`on_error` transitions; `error` stage kind; canonical errors) | ✓ | ✓ | ✓ (dispatch + `_result_from_error`) | ✓ (WS-1 Phase 4 failure-propagation evidence) | ✓ | **RUNTIME-REALISED** (existing; preserved) |
| 11 | Cancellation | ✗ (no construct; `timeout_mode freeze` is the nearest authored semantics — stop work on expiry) | ◐ (via timeout_mode) | ✗ | ✗ | ✗ | ✗ | **NOT LANGUAGE-EXPRESSED as first-class** — D5 must determine whether freeze/continue/partial constitute the minimum viable cancellation model (Commission §6) |
| 12 | Partial completion | ✓ (`timeout Ns partial`) | ✓ | ✗ | ✗ | ✗ | ✗ | **CONTRACT-REALISED, RUNTIME-UNREALISED** |
| 13 | Dependency ordering | ◐ (transitions goto/when are sequential-flow; parallel dependency ordering only via `> wait`/`> barrier`) | ✓ (transitions + `dependency_edges`) | ◐ (transitions ✓; edges ✗) | ◐ (sequential flow only) | ✓ (sequential) | ✓ (sequential) | **Split**: sequential-flow ordering RUNTIME-REALISED; parallel dependency ordering CONTRACT-REALISED, RUNTIME-UNREALISED (`scena.dependency_edges` loud via linkage) |
| 14 | Stage coordination | ◐ (composite stages, entry_stage, dispatch — consumed; concurrent coordination — refused) | ✓ | ◐ | ◐ | ✓ (sequential) | ✓ (sequential) | **Split**: sequential coordination RUNTIME-REALISED; concurrent coordination CONTRACT-REALISED |
| 15 | Scheduling qualifiers (family) | ✓ (five grammar alternatives, `Chord.g4:465–471`) | ✓ (StageIR fields) | ✗ (blanket Locus B refusal) | ✗ | ✗ | ◐ | **CONTRACT-REALISED, RUNTIME-UNREALISED** — the single WS-4 realisation surface |
| 16 | Runtime coordination metadata | ◐ (IR-internal, not source syntax: `seq`, `canonical_order`, `logical_tick` — J.2 ORD-1/ORD-20/TS-1) | ✓ | ◐ (projected to `CanonicalProvenance`) | ✗ (no enforcement consumer) | ✗ | ◐ (digest-pinned projection) | **COMPONENT-REALISED, ENFORCEMENT-UNREALISED** (dispositions `effectiveir.concurrency_determinism`: DEFERRED-AUTHORISED → WS-4) |

### 3.2 Additional primitives discovered in current structures (WS4-A §4 requires completeness)

| # | Primitive | A | B | C | D | E | F | Status |
|---|---|---|---|---|---|---|---|---|
| 17 | Barrier (`> barrier <stage>`) | ✓ | ✓ (`barrier_stages`, `DependencyEdgeIR.barrier=True`, ORD-14) | ✗ | ✗ | ✗ | ◐ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.barrier_stages`) |
| 18 | Determinism assertion (`> deterministic`) | ✓ | ✓ (`StageIR.deterministic`) | ✗ | ✗ | ✗ | ◐ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.deterministic`) |
| 19 | Parallel strategy (`> parallel strategy <name>`, J.3) | ✓ | ✓ (`StageIR.parallel_strategy`) | ✗ | ✗ | ✗ | ◐ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.parallel_strategy`) |
| 20 | Named join (`> wait A, B, C` — wait-list to named stages) | ✓ (fixture `wait_join.chord`: `stage JoinResults > wait ResearcherA, ResearcherB, ResearcherC`) | ✓ (`wait_for` + `DependencyEdgeIR` wait-list, ORD-13) | ✗ | ✗ | ✗ | ◐ | **CONTRACT-REALISED, RUNTIME-UNREALISED** (dispositions `scena.wait_for`) — **maps directly to Commission NAMED join (P4-05)** |
| 21 | ALL join (all participants complete) | ◐ (derivable: parallel-participant completion + barrier/wait linkage; no dedicated keyword) | ✓ (derivable from `parallel_mode` + edges) | ✗ | ✗ | ✗ | ◐ | **DERIVABLE, NOT FIRST-CLASS** — D2/D3 must define the derived mapping (Commission D11 "Present/Derived") |
| 22 | ANY join (first success) | ✗ (no construct expresses first-success completion) | ✗ | ✗ | ✗ | ✗ | ✗ | **NOT LANGUAGE-EXPRESSED** — WS4-PC-4 stop condition; Authority decision input required (see §4) |
| 23 | QUORUM join (N-of-M) | ✗ (no construct; `timeout Ns partial` accepts a time-bounded partial result, which overlaps quorum semantics but is not count-based) | ✗ | ✗ | ✗ | ✗ | ✗ | **NOT LANGUAGE-EXPRESSED** — WS4-PC-4 stop condition (see §4) |
| 24 | Explicit stage order (`stage_order`) | ✓ (scena-level declaration) | ✓ (recorded) | ◐ (recorded into `recorded_materialisation`, not executed) | ✗ | ✗ | ◐ | **DEFERRED-AUTHORISED → WS-4** (dispositions `effectiveir.stage_order`): consumed only where it agrees with the sequential plan; WS-4 must define its enforcement under concurrency |
| 25 | Concurrency determinism declaration (scena-level) | ✓ | ✓ | ◐ (provenance projection only) | ✗ | ✗ | ◐ | **DEFERRED-AUTHORISED → WS-4** (dispositions `effectiveir.concurrency_determinism`; `scena_provenance.py:91–97`) |
| 26 | Replay metadata (RPL-1…RPL-8, StageIR) | ◐ (IR-internal) | ✓ (`StageIR.replay_metadata`) | ◐ (provenance projection) | ✗ | ✗ | ◐ | **COMPONENT-REALISED**; WS-4 gate WS4-F requires join-evidence replay to extend this |
| 27 | Stage typing anchors (persona/cluster/memory/tool/custom) | ✓ | ✓ (`stage_type`) | ✓ | ◐ (tool/custom/decision/composite/terminal/error dispatched; persona/cluster/memory REJECTED-LOUD `runtime.stage.unsupported_stage_type`) | ✓ (consumed kinds) | ✓ | **Split**: consumed kinds RUNTIME-REALISED; persona/cluster/memory anchors remain loud — **correctly so**: persona/cluster execution are WS-5/WS-6 scope and WS-4 non-goals |
| 28 | Host execution limits (`timeout_ms`, `max_stages`, `max_tool_calls`; governor `concurrency_limit`, `rate_limit`) | ✗ (host/governance config, not Chord syntax) | n/a | ✓ | ✓ (runtime enforcement) | ✓ | ✓ | **RUNTIME-REALISED** (host-level) — distinct from Chord-authored per-stage timeout; D5 must reconcile the two timeout layers |
| 29 | Composite recursion governance (`max_composite_recursion_depth`) | ✗ (governance config) | n/a | ✓ | ✓ | ✓ | ✓ | **RUNTIME-REALISED** (host-level) |
| 30 | Explicit stage typing for dispatch (`stage_type` consumed by executor) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **RUNTIME-REALISED** (dispositions `scenastage.stage_type`: CONSUMED/CONSUMED) |

---

## 4. WS4-PC-4 stop-condition items (Authority decision inputs, pre-identified)

Per WS4-PC-4, implementation must stop where a proposed runtime capability cannot map to existing Chord syntax, AST, or EffectiveIR structures. The inventory pre-identifies the following candidates for Authority decision input rather than runtime invention:

1. **ANY join (first-success completion)** — no grammar construct expresses it. `timeout Ns continue` is a temporal cut, not a first-success predicate. Unless D2/D3 can derive ANY from existing constructs without semantic distortion, realising P4-04 requires either (a) a derived mapping the Authority accepts, or (b) a grammar extension governed by WS4-L2's burden-of-proof test.
2. **QUORUM join (N-of-M)** — no count-based completion construct exists. `timeout partial` is time-bounded, not count-bounded. Same disposition path as ANY.
3. **Retry / backoff** — no constructs. Not required by Commission P4-01..P4-12; recorded so they cannot silently disappear (WS4-I).
4. **Explicit cancellation** — no construct; `freeze` mode is the nearest authored semantics. Commission §6 directs the Executor to *recommend the smallest coherent model*; D5 will propose whether freeze/continue/partial suffice as the minimum viable cancellation model.

None of these four may be realised by runtime-only invention (prohibited anti-pattern, Addendum "Conformance Principle").

## 5. What is already realisable with zero grammar change

The following Commission acceptance targets map to **existing** language constructs, satisfying WS4-L1/WS4-L2/WS4-H (zero-grammar-change preferred outcome):

| Commission target | Existing construct | Evidence path |
|---|---|---|
| P4-01 Sequential A→B→C | Default sequential stage flow | Already RUNTIME-REALISED; regression-preserve |
| P4-02 Parallel A,B,C (WS4-B) | `> parallel` stages / `> parallel { tools }` fan-out | `StageIR.parallel_mode`/`parallel_actions`; Locus B gate must admit once runtime consumes |
| P4-03 ALL join (WS4-C) | Parallel-participant completion (derived) | Derived mapping defined in D3 |
| P4-05 NAMED join (WS4-E) | `> wait A, B` | `StageIR.wait_for` / `DependencyEdgeIR` |
| P4-07 Participant timeout | `timeout Ns MODE` (all three modes have authored fixtures) | `StageIR.timeout_ms`/`timeout_mode` |
| P4-09 Impossible quorum | Only if QUORUM is realised (§4 item 2) | Authority input |
| P4-10 Replay | `replay_metadata` + `concurrency_determinism` projections | Extend with join evidence |
| WS4-D isolation | `seq`/`canonical_order`/`logical_tick` determinism metadata | Existing J.2 infrastructure |

The ONLY structural change WS-4 requires is at **one locus**: `chorais/chorais/scena/ast.py::from_effective_ir` (the Locus B materialisation gate) plus runtime consumption in `chorais/chorais/runtime/stage_executor.py` and coordination machinery — both within the commission's Authorised Runtime Scope ("scheduling machinery, execution coordinators, runtime dispatch, execution orchestration, join handling, timeout handling, cancellation handling, aggregation coordination, execution evidence"). The pinned `chorais/chord/ir/builder.py` remains untouched: it already extracts every qualifier (G.3/G.4/G.5/J.3).

## 6. Source-reference index

See §2 chain map. Primary sources:

- `chorais/chord/grammar/Chord.g4:465–505, 1026–1032, 1142–1152`
- `chorais/spec/chord.ebnf:27–29, 55–58, 425–486`
- `chorais/chord/parser/ast.py:581–594, 876–879`
- `chorais/chord/ir/builder.py:1135–1167, 1199–1213, 1496–1566` (XM8-pinned)
- `chorais/chord/ir/types.py:696–744, 757–794`
- `chorais/chord/ir/effective_builder.py:3348–3351` (XM8-pinned)
- `chorais/chord/ir/raising.py:316–328, 356–377`
- `chorais/chorais/scena/ast.py:21–32, 254–257, 301–460`
- `chorais/chord/lowering/scena_provenance.py:79–98`
- `chorais/chorais/runtime/stage_executor.py:152–180, 345–350, 502–525`
- `chorais/chord/bootstrap/run_chord.py:488–492, 526–533, 561–580`
- `chorais/chord/conformance/dispositions.py:233–489, 657–664`
- `chorais/tests/fixtures/concurrency/*.chord` (9 fixtures)
- `chorais/tests/test_g3_parallel_aggregate.py`, `test_g4_with_blocks.py`, `test_g5_timeout_semantics.py`

---

*Prepared under AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01. No grammar, parser, AST or EffectiveIR change has been made. Inventory only; no realisation claimed.*

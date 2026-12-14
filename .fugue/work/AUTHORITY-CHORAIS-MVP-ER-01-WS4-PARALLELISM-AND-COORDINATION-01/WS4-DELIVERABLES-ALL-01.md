# WS4-DELIVERABLES-ALL-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-13
**Purpose:** single concatenated evidence file covering every WS-4 deliverable and ledger record, in deliverable order. Individual files in this directory remain the authoritative sources; this concatenation is a convenience digest with byte-faithful contents.

**Corrective-phase note (2026-12-13, Addenda WS4-B/C/D):** the concatenation below reflects the acceptance-phase snapshot. The corrective phase (RC-WS4-2/RC-WS4-3 execution, drain-evidence fix, CD1–CD7 package, XM8 re-freeze preparation) is recorded in dated addenda on the authoritative individual files (D5, D7, D8, D11, D12, freeze ledger §7, residual register) and in the new CD reports `WS4-CD1…CD7` plus `WS4-D7-XM8-REFREEZE-PREPARATION-01.md`. See the Corrective-Phase Record appended at the end of this file.

---



<!-- ===== BEGIN: WS4-D1-RUNTIME-SCHEDULING-ASSESSMENT-01.md ===== -->

# WS4-D1-RUNTIME-SCHEDULING-ASSESSMENT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-4
**Date:** 2026-12-13
**Deliverable:** D1 — Runtime Scheduling Assessment (Commission §9)
**Inputs:** WS4-PRIMITIVE-INVENTORY-01.md (this work dir); WS-1 conformance dispositions register (`chorais/chord/conformance/dispositions.py`); AUDIT-PACKAGE line 344 (scheduling RETAIN WITH LIMITATION, REALISE WS-4)
**Status:** COMPLETE (assessment; recommends, does not authorise)

---

## 1. Executive summary

**The drift between the Chord language and the runtime engine, for scheduling and coordination, is real, precisely bounded, and narrower than the assessment's "largely contractual" characterisation suggests — because the language and compiler side is complete.**

Findings:

1. **Every scheduling and coordination primitive the Commission requires for P4-01..P4-10 already exists end-to-end through grammar → parser AST → EffectiveIR, with structural round-trip proof.** The authoring surface (`> parallel`, `> wait`, `> aggregate`, `> barrier`, `> deterministic`, `timeout DURATION MODE`, `strategy NAME`) has pinned grammar in both `Chord.g4` and `spec/chord.ebnf`, an XM8-pinned IR builder that extracts every qualifier, `StageIR` fields that preserve all of it, and lossless IR→source raising.
2. **The runtime consumes none of it — by deliberate, recorded decision.** A single materialisation gate at `chorais/chorais/scena/ast.py::from_effective_ir` (WS-1 "Locus B", audit line 344 sanction) fails loudly with `scena.materialisation.unsupported_scheduling_qualifier` rather than silently executing qualifier-bearing stages sequentially. The runtime's tool executor additionally rejects parallel invocation within a stage (`runtime.stage.parallel_tools_unsupported`).
3. **The gap is therefore implementation, not representation.** WS-4's realisation work is concentrated at exactly two loci: the Locus B materialisation gate (admit qualifiers once runtime can honour them) and the runtime coordinator (execute them). The pinned IR builder requires no change. **No grammar change is required** for parallel fan-out, ALL join (derived), NAMED join (`> wait`), timeout and its three modes — satisfying the WS4-L2/WS4-H zero-grammar-change preferred outcome.
4. **Two Commission join semantics are NOT expressible in the existing language**: ANY join (first-success) and QUORUM join (N-of-M). No construct exists at any stage of the chain. These are pre-identified WS4-PC-4 stop-condition items requiring Authority decision input, not runtime invention (see §5).
5. Retry, backoff, and explicit cancellation have no language presence and are not required by the acceptance matrix; they are recorded (WS4-I: no primitive silently disappears) and dispositioned in §5.

**Overall pre-realisation classification of the WS-4 scope: CONTRACT-REALISED / COMPONENT-REALISED at the language-and-compiler stages; RUNTIME-UNREALISED at materialisation and execution.**

## 2. Chain-state assessment (per stage)

| Stage | State | Evidence |
|---|---|---|
| Chord grammar | Complete for the qualifier family; five alternatives + timeout clause + modes + strategy. Any/Quorum/Retry/Backoff/Cancellation absent | `Chord.g4:465–505, 1142–1152`; `chord.ebnf:455–486` |
| Parser AST | Complete for what grammar expresses (`ParallelQualifierAST` incl. invocations/timeout/strategy; duration parsing) | `parser/ast.py:581–594, 876–879` |
| IR build | Complete; all qualifiers extracted; dependency edges derived from wait+barrier. **XM8-pinned — must remain unchanged** | `ir/builder.py:1135–1167, 1199–1213, 1496–1566` |
| EffectiveIR | Complete: `parallel_mode`, `parallel_actions`, `wait_for`, `aggregate_mode`, `with_blocks`, `timeout_ms`, `timeout_mode`, `parallel_strategy`, `deterministic`, `barrier_stages`, `dependency_edges`, `replay_metadata`, determinism metadata (`seq`, `canonical_order`, `logical_tick`) | `ir/types.py:696–744, 757–794` |
| Raising / round-trip | Lossless (`_format_duration_ms` guarantees re-parse; parallel+timeout+strategy re-emitted) | `ir/raising.py:316–328, 356–377` |
| Materialisation | **Deliberate loud refusal** — blanket gate over all eight qualifier signatures + with-blocks | `chorais/scena/ast.py:381–460` |
| Runtime | Sequential-only dispatch; no parallel/join/quorum executor; loud `parallel_tools_unsupported` for in-stage parallel tool calls | `runtime/stage_executor.py:152–180, 345–350` |
| Conformance ledger | Machine-checkable dispositions already classify every primitive: REJECTED-LOUD (qualifiers), DEFERRED-AUTHORISED→WS-4 (`stage_order`, `concurrency_determinism`, `sp13_parallel_readiness`), CONSUMED (stage kinds) | `conformance/dispositions.py:233–489, 657–664` |

## 3. R-level assessment (R1–R5 framework, ratified model)

| Capability | R-level (pre-WS-4) | Basis |
|---|---|---|
| Sequential execution | **R5 END-USER-REALISED** | WS-1 closure evidence (five entry points, canonical governance) |
| Parallel execution (`> parallel`, fan-out) | **R2 CONTRACT-REALISED** | Grammar + EffectiveIR + round-trip; loud refusal at materialisation; no runtime consumer |
| ALL join (derived) | **R2 CONTRACT-REALISED (derived mapping TBD)** | Derivable from parallel-participant completion + wait/barrier edges; D3 must fix the mapping |
| NAMED join | **R2 CONTRACT-REALISED** | `> wait A, B` authored, parsed, IR-preserved |
| ANY join | **R1 DESIGN-REALISED only** | Named in the Commission/audit design intent; no language representation anywhere |
| QUORUM join | **R1 DESIGN-REALISED only** | Same |
| Timeout + modes (continue/partial/freeze) | **R2 CONTRACT-REALISED** | Full authored fixtures (`parallel_timeout.chord`) |
| Aggregation (`> aggregate`) | **R2 CONTRACT-REALISED** | Grammar + IR; persona-scoped with-blocks additionally blocked by WS-5 scope, not WS-4 |
| Barrier / deterministic / strategy qualifiers | **R2 CONTRACT-REALISED** | Grammar + IR |
| Determinism metadata (seq/canonical_order/logical_tick) | **R3 COMPONENT-REALISED** | Computed in IR, projected to provenance; no runtime enforcement |
| Cancellation / retry / backoff | **NOT CLASSIFIED** (no language presence) | Recorded per WS4-I; Authority input if ever required |

## 4. Realisation requirements WS-4 must satisfy

1. **Single-gate modification.** The Locus B gate (`chorais/scena/ast.py:392–409`) currently refuses all eight qualifier signatures. WS-4 must convert refusals into admissions **only for qualifiers whose runtime consumption is implemented in the same change** — partial admission (admitting carriage without consumption) would recreate the silent-discard anti-pattern EBC-1 exists to prevent. Qualifiers without runtime consumers must remain loud.
2. **Runtime coordinator.** Parallel fan-out with context isolation (Commission §7), join semantics (ALL, NAMED first; ANY/QUORUM pending Authority input §5), timeout enforcement per mode, evidence generation — within the Authorised Runtime Scope (scheduling machinery, execution coordinators, dispatch, join/timeout/cancellation handling, aggregation coordination, execution evidence). No second scheduler, no second runtime, no parallel governance pathway (Restricted Scope).
3. **Preserved loudness.** `runtime.stage.parallel_tools_unsupported` within ToolStage, persona/cluster/memory stage-kind refusal, and with-block refusal must remain: persona execution is a WS-4 non-goal (Commission §3) and belongs to WS-5.
4. **`stage_order` and `concurrency_determinism`.** Both are DEFERRED-AUTHORISED to WS-4 by the dispositions register — WS-4 must either consume them (recorded-only carriage currently) or return an explicit disposition for Authority review.
5. **Isolation before concurrency** (Commission §7): no execution-state corruption, identity collisions, result overwrites, trace corruption, or governance leakage may be demonstrable before parallel execution is accepted (WS4-D gate). The determinism metadata (`seq`, `canonical_order`, `logical_tick`) and the per-invocation provenance established in WS-1 are the foundation.
6. **Governance parity.** Refusal-before-execution ordering and refusal attribution (RC-I11-2 posture) must survive concurrent execution (P4-11) — governance evaluation must precede every participant dispatch, not the stage as a whole.
7. **System Probe sufficiency** (WS4-L/WS4-SP-3): all realised semantics must first be demonstrated with `delayed_echo` (overlap timing via staggered delays: e.g. A=6s, B=2s, C=4s per Commission WS4-B) plus `greet`/`system_name`/`read_fixture` for attribution and fidelity. No probe extension without separate Authority approval (WS4-SP-2).

## 5. Authority decision inputs (stop conditions, pre-identified)

Per WS4-PC-4 and Commission §15, the following cannot be realised from existing language structures and must not be invented runtime-only:

| # | Item | Gap | Proposed disposition |
|---|---|---|---|
| SC-1 | ANY join (P4-04) | No construct expresses first-success completion; `timeout continue` is a temporal cut, not a success predicate | Executor will first attempt a derived mapping in D2/D3 (e.g. first-success as a runtime completion policy over `> parallel` participants). If no faithful derivation exists, return Authority decision input: grammar extension (subject to WS4-L2 burden-of-proof) or explicit DEFERRED with P4-04 dispositioned |
| SC-2 | QUORUM join (P4-06/P4-09) | No count-based completion construct; `timeout partial` is time-bounded, not count-bounded | Same path as SC-1 |
| SC-3 | Explicit cancellation | No construct; `freeze` mode is the nearest authored semantics | D5 to recommend the smallest coherent model: expected recommendation is that freeze/continue/partial constitute the minimum viable cancellation semantics, with no new syntax |
| SC-4 | Retry / backoff | No constructs; not required by P4-01..P4-12 | Record as NOT-CLASSIFIED with rationale; revisit only on separate Authority direction |

These are recorded now so that implementation cannot drift into runtime-only invention (prohibited posture, Addendum Conformance Principle).

## 6. Language-impact table (WS4-H)

| Capability | Existing Chord representation | New grammar required? | Evidence |
|---|---|---|---|
| Parallel execution / fan-out | `> parallel [timeout Ns MODE] [strategy NAME] { invocations }` | **No** | `Chord.g4:472–475`; fixtures `parallel_fanout.chord`, `parallel_actions.chord` |
| ALL join | Derived from parallel-participant completion + `> barrier`/`> wait` | **No** (derived mapping in D3) | `DependencyEdgeIR` ORD-13…16 |
| NAMED join | `> wait A, B, C` | **No** | `wait_join.chord` |
| ANY join | — | **Under review (SC-1)** | Not expressible today |
| QUORUM join | — | **Under review (SC-2)** | Not expressible today |
| Timeout | `timeout DURATION MODE` | **No** | `parallel_timeout.chord` (all three modes) |
| Cancellation | `freeze` mode (nearest) | **No under SC-3 proposal** | `Chord.g4:480–485` |
| Retry / backoff | — | Not proposed | WS4-I recorded |
| Determinism assertion | `> deterministic` | **No** | `deterministic.chord` |
| Aggregation | `> aggregate` | **No** | `aggregate.chord` |

**Preferred outcome status: zero grammar modifications required for the WS4-B/C/E realisation core.** The preferred WS-4 result per Addendum §8 is achievable: existing Chord constructs unchanged, existing EffectiveIR unchanged, runtime support becomes real, System Probe demonstrates it, end-user evidence proves it.

## 7. Assessment posture

This assessment recommends only; it does not self-authorise. The ANY/QUORUM determination (SC-1/SC-2) will be returned to the Authority with the D2/D3 design package unless a faithful derived mapping is demonstrable within existing structures. The next deliverables are D2 (Parallel Execution Design) and D3 (Join Semantics Contract), which must resolve the derived mappings for ALL join and attempt SC-1/SC-2 before any implementation begins.

---

*Prepared under AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01. Evidence: WS4-PRIMITIVE-INVENTORY-01.md. No implementation performed. No standing pause lifted. Grammar, parser, AST and pinned IR surfaces untouched.*

## Addendum (2026-12-13): AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01

The Authority's binding strategy-first determination supersedes §5 SC-1/SC-2 as recorded here (original §5 text above is preserved unchanged; this addendum is dated, not a rewrite):

- **SC-1 (ANY join) and SC-2 (QUORUM join) are reclassified from "not language-expressed" to STRATEGY-REPRESENTABLE.** Determination §2–4 directs strategy-based realisation before any language-gap determination. Empirical validation (`WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md`, `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`): `> parallel strategy any`, `> parallel strategy first`, `> parallel strategy named`, `> parallel strategy ALL` (uppercase), and `> parallel strategy quorum_2` (convention-encoded quorum value) **all parse and survive to EffectiveIR today**. Runtime-only realisation (strategy registry + coordinator + Locus B admission) is sufficient; zero parser/grammar/AST/EffectiveIR changes required.
- **QUORUM(2) parenthesised form cannot be authored** (decisive parse failure at `(`; grammar has no strategy-argument production). A parser change would be required only for that literal surface form — available via a dedicated WS4-PC-6 Authority decision input, not recommended while the convention-encoded form suffices.
- **New finding:** lowercase `all` is a reserved lexer token and cannot follow `strategy`; the ALL strategy authors as uppercase `strategy ALL`. Recorded as an authoring-surface asymmetry, no grammar change proposed.
- §5 SC-3 (cancellation → D5) and SC-4 (retry/backoff NOT-CLASSIFIED) are unchanged by the determination.
- D12 Strategy Capability Matrix is now the controlling representation-evidence artefact for strategy rows; STG-01..STG-07 family added per Determination §10.


<!-- ===== END: WS4-D1-RUNTIME-SCHEDULING-ASSESSMENT-01.md ===== -->


<!-- ===== BEGIN: WS4-D2-PARALLEL-EXECUTION-DESIGN-01.md ===== -->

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


<!-- ===== END: WS4-D2-PARALLEL-EXECUTION-DESIGN-01.md ===== -->


<!-- ===== BEGIN: WS4-D3-JOIN-SEMANTICS-CONTRACT-01.md ===== -->

# WS4-D3-JOIN-SEMANTICS-CONTRACT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D3)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§3 strategy-first; §4 ANY/QUORUM; §5 QUORUM evidence; §14 zero-language-change)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-D2-PARALLEL-EXECUTION-DESIGN-01, WS4-D12-STRATEGY-CAPABILITY-MATRIX-01 (parse-probe evidence), WS4-PRIMITIVE-INVENTORY-01, concurrency fixture corpus, `strategy-samples/`.
**Status:** COMPLETE — contract recommendation for Authority review; binding on implementation only upon Authority issue.
**Carried concerns visible:** RC-I11-1 (OPEN, ECOS-J), RC-P4-1 (OPEN, ECOS-J). Unaffected by this contract.

---

## 1. Purpose

D3 formalises the completion, aggregation, failure and determinism semantics of the WS-4 coordination model defined in D2. Every semantics below is expressed **using existing authored language** (`> parallel`, `> parallel { … }`, `> parallel strategy <name>`, `> wait`, `> aggregate`, `> deterministic`, `timeout <dur> <mode>`) — zero grammar, parser, AST or EffectiveIR change (Determination §14).

## 2. Participant model and identity

A **participant** is one unit of concurrent work inside a coordination scope (D2 §5.2):

| Level | Participant | Identity (deterministic key) | Authored by |
|---|---|---|---|
| **Level-S** | a deferred `> parallel` stage | `stage:<name>` | `stage X > parallel { … }` (or `> parallel` marker + body) |
| **Level-I** | one invocation of a `> parallel { … }` block | `tool:<target>#<invocation_index>` (index = authored source order, pre-assigned by the coordinator) | invocations inside a stage's parallel block |

A **coordination scope** is one join event: for Level-I, the parallel-block stage; for Level-S, the set of deferred `> parallel` stages flushed at a join stage.

Participant status vocabulary (closed): `pending → running → succeeded | failed | timeout | refused | abandoned`.
- `refused` — governance refusal; the participant's subprocess **never started** (SP-08 posture under concurrency; P4-11).
- `timeout` — participant or scope deadline expired under mode `continue`.
- `abandoned` — post-join straggler under deferred cancellation (§4); excluded from aggregation, outcome recorded as post-join evidence.

## 3. Strategy vocabulary (closed, fail-closed)

The grammar accepts any identifier after `strategy` (`STRATEGY IDENTIFIER`, `Chord.g4:486–489` — D12 §2 open-vocabulary finding). This contract closes the vocabulary at admission: **recognised names receive semantics; every other name fails loudly at materialisation** (`scena.materialisation.unknown_parallel_strategy`, naming stage and authored name). No silent default, no silent ignore (EBC-1).

| Strategy (authored) | Runtime-normalised | Completion condition | On participant failure | Result selection |
|---|---|---|---|---|
| `ALL` | `all` | Every participant reaches terminal status | Stage **fails** at join completion; all failures attributable | All participant results, merged in authored source order |
| `first` | `first` | **First participant to reach terminal status** (success or failure) completes the join | The completing participant's own terminal status decides the stage outcome | That participant's result (or failure); winner recorded explicitly |
| `any` | `any` | **First participant to succeed** | Participant failure does **not** complete the join; join continues | First success; winner recorded explicitly. All participants failed → stage fails with the aggregated participant failures (explicit, no fallback execution) |
| `named` | `named` | **Every required participant succeeds** (required set = §6) | Stage fails when a required participant fails | Results of required participants (and any non-required successes, per §8 merge) |
| `quorum_<n>` | `quorum(n)` | **n participants succeed** | Join continues while ≥1 participant can still succeed; when remaining-possible successes < n, stage fails `runtime.join.quorum_unattainable` | All successful participants' results (set-valued), merged in authored source order; n recorded in evidence |

Default when `> parallel` is authored **without** a strategy: **`all`** (derived default; Commission D11 "Present/Derived"; P4-03's "complete after A, B and C finish" is the default posture, not new syntax).

### 3.1 Case handling for `all` (Authority decision input AI-1)

Empirical asymmetry (D12 §2): lowercase `all` **cannot** be authored (reserved lexer token `ALL : 'all'`, `Chord.g4:1150`); uppercase `ALL` parses. Recommended contract: the runtime **normalises case-insensitively** (`"ALL"`, `"All"`, `"all"` → `all` — moot for lowercase since unauthorable, but the normalisation makes the vocabulary total over the identifier space and future-proof), and the **documented authoring form is uppercase `strategy ALL`**. The lowercase form is recorded as unauthorable-by-lexer (authoring asymmetry, not a functional gap; no grammar change requested).

### 3.2 QUORUM value carriage (Determination §5 resolved)

The value n is carried by the **convention-encoded identifier** (`strategy quorum_2` — parses, survives AST and EffectiveIR as `parallel_strategy = "quorum_2"`, probe-proven). The runtime parses the `_`-separated numeric suffix. Malformed forms fail loudly at admission:

| Authored | Admission result |
|---|---|
| `quorum_2` … `quorum_<n>`, n ≥ 1 | Admitted; n parsed |
| `quorum` (bare) | **Loud** `scena.materialisation.malformed_parallel_strategy` (no N carrier) |
| `quorum_0`, `quorum_<n>` with n < 1 | **Loud** (non-positive quorum) |
| `quorum_<non-numeric>` | **Loud** (malformed quorum suffix) |
| `QUORUM(2)` | **Cannot be authored** (grammar has no strategy-argument production — D12 §3); parenthesised form available only via a future WS4-PC-6 Authority decision input; **not requested** |

**Impossible quorum (P4-09):** n is validated against the statically known participant count at admission (Level-I: block invocation count; Level-S: the `wait_for` set). n > participant count → **loud at materialisation** (`scena.materialisation.impossible_quorum`, naming stage, n, participant count). No runtime surprise is possible.

## 4. Cancellation policy (Commission §6 / D5 — the minimum coherent model)

All strategies that complete before all participants finish (`first`, `any`, `named` for non-required participants, `quorum_<n>` after the n-th success, and timeout modes) apply the **deferred cancellation with bounded drain** posture (D2 §7):

1. The join **decides** at the strategy completion point; remaining participants are excluded from aggregation from that instant.
2. Participants continue to natural completion (threads/subprocesses cannot be forcibly terminated); the coordinator performs a **bounded drain** (capped by outstanding participant deadlines) to record their terminal outcomes as post-join evidence, status `abandoned`, never aggregated, never decision-bearing.
3. Forced termination is out of scope (would require supervision inside excluded provider surfaces). Recorded as a standing limitation; hard cancellation requires a future Authority act.

This is the recommended smallest coherent cancellation model: it uses only the three authored timeout modes, adds no cancellation syntax, and produces complete evidence for the losers — which is what P4-04/P4-05 actually require to be *proven*.

## 5. Failure classification and propagation (P4-08)

Participant failure types and their canonical attribution:

| Participant terminal status | Cause | Canonical evidence |
|---|---|---|
| `failed` | Tool/provider error or explicit failure result | Existing canonical error chain (unchanged WS-1 failure typing) + participant key |
| `refused` | Governance refusal (prohibited operation, unadmitted, unknown capability) | Refusal error unchanged from the sequential path; subprocess-start count for that participant = 0 |
| `timeout` | Deadline expired under `continue` | `runtime.join.participant_timeout` with deadline, mode, participant key |
| `abandoned` | Post-join straggler | Post-join evidence record; excluded from aggregation |

Stage failure aggregation: under `all`, all participant failures are aggregated (none hidden); under `any`/`first`, the completing failure is primary and the rest recorded as concurrent failures; under `named`, required-participant failures are primary. Error precedence matches the existing `on_error` transition semantics (unchanged).

## 6. Join composition rules (Level-S and Level-I)

| Authored shape | Semantics |
|---|---|
| Stage with `> parallel { … }` block + strategy | **Level-I scope**: block invocations are the participants; the strategy governs the stage's completion; stage result per §3/§8 |
| Stage(s) `> parallel` (marker) + join stage with `> wait A, B, C` | **Level-S scope**: the parallel stages are participants; the join stage waits for the `wait_for` set; the join stage's strategy (default `all`) governs completion |
| Join stage with `> wait …` + `> aggregate` | Wait semantics + result merge (§8); the join stage's own invocations execute after the join decision |
| Join stage `> aggregate` without `> wait` | Joins **all** participants currently deferred at that flow point (the complete deferral set flushes — D2 §11); default `all` strategy |
| `> parallel` stage + `> wait` on the **same** stage | **Loud ambiguity failure** at admission (`scena.materialisation.ambiguous_join_composition`): one stage cannot be both fan-out participant and join point in WS-4 v1. Recorded as a v1 restriction, not a language judgment |
| `> wait` names that do not resolve to stages | Existing linkage behaviour (pinned builder) — unchanged; no re-targeting of wait names at invocation identities |

**NAMED required set:** the `wait_for` list, exactly as authored (P4-05: `stage J > wait B` completes only after B succeeds, while non-required participants A and C follow deferred cancellation). Missing/unresolvable names fail via existing linkage; a required name resolving to a stage that is not a deferred parallel participant is a loud admission failure (`scena.materialisation.wait_target_not_parallel`).

**Level-I NAMED — DEFERRED-EXPLICIT:** invocation participants cannot be named (`wait_for` resolves against stages; renaming the resolution surface would require a pinned `chord/ir/builder.py` change). Level-I named-join is recorded as deferred with this rationale; Commission P4-05 is satisfied at Level-S, which is the language's authored join surface.

## 7. Timeout semantics (formal; P4-07)

Authored `timeout <duration> <mode>` (modes `continue | partial | freeze`, grammar-proven; `StageIR.timeout_ms`/`timeout_mode`) becomes consumed for the first time:

| Mode | Deadline level | On expiry |
|---|---|---|
| `continue` | **Participant** deadline (each participant bounded by the authored duration from its dispatch) | Timed-out participant → status `timeout`; join continues per strategy. Under default `all`: stage fails at join completion with timeout-attributed participant failures |
| `partial` | **Scope** deadline (whole join bounded) | Join completes immediately with the successful subset aggregated (stage records partial completion `runtime.join.timeout_partial`); unfinished participants → `abandoned` per §4 |
| `freeze` | **Scope** deadline (whole join bounded) | Join stops waiting and the **stage fails loudly** (`runtime.join.timeout_freeze`); unfinished participants continue to natural completion, excluded from aggregation, recorded as post-join evidence |

Reconciliation with host limits: the authored scope deadline is min-ed with the host `execution_limits.timeout_ms`; authoring can never loosen the host limit (D2 §7). Timeout evidence records mode, deadlines, expired participants and the join decision.

## 8. Aggregation and result selection (P4-12: stable selection)

- **Merge order is authored source order — always.** Completion order is recorded as observed evidence but is **never decision-bearing** (not for merge order, not for selection content, not for `stage_locals` precedence). This is the enforcement of the J.2 determinism metadata (`seq`, `canonical_order`) and the replay anchor.
- **Keying:** participant results merge under their identity keys (`stage:<name>` / `tool:<target>#<index>`); duplicate targets are disambiguated by index, so identical tool invocations never overwrite each other (Commission §7 "no result overwrites").
- **`> aggregate` join stage:** merges upstream participant outputs into the join stage's outputs under the same keys and order, then executes its own invocations; its own results follow the existing sequential output contract.
- **Single-winner strategies (`first`, `any`):** the stage's primary output is the winner's result; the winner is recorded explicitly (`join_winner: <participant key>`) — "result selection is explicit and attributable" (WS4-D).
- **Set-valued strategies (`quorum_<n>`):** all successes merge (§3); membership is a set-valued result; per-run provenance records which participants contributed.
- `> deterministic` assertion (when authored): the coordinator asserts source-order merging and no completion-order influence; violation is a loud runtime error. Repeated execution of deterministic compositions yields identical selection and merge order (P4-12).

## 9. Determinism and replay contract (WS4-F, P4-10)

May vary between runs (recorded, non-authoritative): completion order, wall-clock timing, straggler post-join timing.
May **not** vary: strategy decision (given the same participant terminal statuses), merge order, selected result content, refusal attribution, participant keys, join-evidence structure. Replay reconstructs join semantics from the deterministic join-evidence record (D2 §8); refused/failed/abandoned participants remain attributable in replay evidence (Determination-consistent failure replay; replay never bypasses current governance).

## 10. Acceptance mapping

| Contract element | Commission tests | Gates |
|---|---|---|
| Default `all` (derived) | P4-03 | WS4-C |
| `any` | P4-04 | WS4-C, STG-01..07 (`any`) |
| `named` + `wait` | P4-05 | WS4-C |
| `quorum_<n>` + impossible quorum | P4-06, P4-09 | WS4-C |
| `first` | (Commission-adjacent; determination §3 row) | STG family |
| Timeout modes | P4-07 | D5 |
| Participant failure / refusal | P4-08, P4-11 | WS4-E |
| Stable selection / replay | P4-12, P4-10 | WS4-F |
| Sequential preservation | P4-01 | WS4-A |
| Isolation | — (D4 evidence) | WS4-D |

Each strategy row completes STG-01..STG-07 (parse → AST → EffectiveIR → materialisation → runtime consumption → replay → user evidence) before it may be classified RUNTIME-REALISED (Determination §10); D11/D12 matrices receive dated addenda with the execution evidence.

## 11. Authority decision inputs (explicit; none self-authorised)

| ID | Decision | Recommendation |
|---|---|---|
| **AI-1** | `all` case convention | Runtime normalises case-insensitively; documented authoring form uppercase `strategy ALL`; lowercase form remains unauthorable by lexer (no grammar change requested) |
| **AI-2** | Deferred cancellation with bounded drain as the WS-4 cancellation model | Adopt (§4); forced termination out of scope |
| **AI-3** | Level-I NAMED deferral | Confirm deferral (§6); NAMED satisfied at Level-S, the language's authored join surface |
| **AI-4** | Same-stage parallel+wait ambiguity → loud failure (v1) | Confirm (§6) |
| **AI-5** | `barrier` / `stage_order` remain REJECTED-LOUD / recorded-only (D2 §9) | Confirm DEFERRED-EXPLICIT dispositions |

No decision above requires grammar, parser, AST or EffectiveIR modification. Any Authority preference contrary to a recommendation will be implemented only upon separate issue.

---

*Prepared under the WS-4 commission and strategy-semantics determination. D3 recommends; the Authority disposes. All semantics trace to authored language constructs; source references verified 2026-12-13.*


<!-- ===== END: WS4-D3-JOIN-SEMANTICS-CONTRACT-01.md ===== -->


<!-- ===== BEGIN: WS4-D4-CONTEXT-ISOLATION-ASSESSMENT-01.md ===== -->

# WS4-D4-CONTEXT-ISOLATION-ASSESSMENT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D4; Commission §7)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-D2-PARALLEL-EXECUTION-DESIGN-01, WS4-D3-JOIN-SEMANTICS-CONTRACT-01, `tests/unit/test_ws4_stage_executor_parallel.py`, `tests/unit/test_ws4_runtime_loop_parallel.py`, `tests/unit/test_ws4_parallel_coordinator.py`, `tests/unit/test_ws4_probe_conformance.py` (child-process P4-02/P4-06/P4-11/P4-12).
**Status:** COMPLETE — isolation demonstrated at both coordination levels before concurrency acceptance (Commission §7 precondition).

---

## 1. Purpose

Commission §7: isolation "must be demonstrated before concurrency can be accepted". D4 records, per required property, the mechanism and the evidence that concurrent participant execution does not corrupt execution state, identities, results, traces or governance at either coordination level (D3 §2):

- **Level-I** — invocations inside a `> parallel { … }` block, dispatched by the stage executor (F2, `chorais/runtime/stage_executor.py`).
- **Level-S** — deferred `> parallel` stages flushed at a join locus by the runtime loop (F3, `chorais/runtime/runtime_loop.py`).

## 2. Mechanism

| Level | Mechanism |
|---|---|
| Level-I | The executor **forks per-participant execution state** from the stage's context; each participant resolves bindings and records outputs against its own participant key (`tool:<target>#<index>`); the parent's stage state is **restored after the join** with counters advanced only once for the whole block. Memory operations inside participants are **refused** (no persona-memory side-channel under concurrency). |
| Level-S | The runtime loop defers `> parallel` stages without executing them; stage counters and loop state are accounted per deferred stage; the join locus flushes participants under loop-owned logical-time continuity; merge happens once, at the locus. |
| Both | All participants execute under the **single** canonical governance, provenance, trace and replay pathway. No second pathway exists (Commission Addendum "Runtime Boundaries"). |

## 3. Required-property evidence (Commission §7)

| Required property | Evidence | Result |
|---|---|---|
| No execution-state corruption | `test_parent_state_restored_and_counters_advanced` (parent stage-locals empty after join; counters advanced exactly once); Level-S counter accounting + termination guards (F3 chain, ledger §3-F3); P4-12 repeated execution identical outputs | **DEMONSTRATED** |
| No identity collisions | Distinct deterministic participant keys `tool:delayed_echo#N` per invocation index (P4-02/P4-06 assertion: identity sets distinct and index-ordered); duplicate-target keying test (`test_duplicate_target_output_keying`) proves identical targets disambiguate by index | **DEMONSTRATED** |
| No result overwrites | Same keying test: two invocations of the same target produce two rows under distinct keys; ANY merges only the winner row; merge order authored source order (D3 §8); P4-12 stable outputs across runs | **DEMONSTRATED** |
| No trace corruption | `test_logical_time_and_event_ids_are_contiguous_and_unique` (logical time and event ids contiguous/unique across a concurrent block); merge-path logical-time continuity (F3); child-process trace extraction of `stage_execution_end`/`join_flush`/`join_evidence` from real runs (P4-02..P4-11) | **DEMONSTRATED** |
| No governance leakage between participants | P4-11 (child): a tool-denylist refusal inside the parallel block refuses **only** the denied participant with attribution and **zero subprocess starts** for it, while the permitted participant executes normally; unit mirror `test_refused_participant_fails_join_with_attributable_events`; memory-op refusal in participants (F2 chain) | **DEMONSTRATED** |

## 4. Supporting observations

- Participant context isolation was implemented **within** the existing execution context objects — no parallel context class, no alternate state store (Runtime Boundaries respected).
- Governance evaluation happens per participant **before** subprocess dispatch under concurrency (SP-08 posture preserved); refusals are attributable to the participant key (P4-11 evidence rows).
- Isolation tests are part of the pinned-file change chains F2/F3 and are cited in the freeze ledger as their associated tests — preservation and isolation evidence are linked.

## 5. Verdict

Isolation is demonstrated at both coordination levels with unit and end-to-end (child-process, canonical entry) evidence. Commission §7 is satisfied: concurrency acceptance is no longer blocked by mutable-context concerns. Residual isolation observations, if any, are limited to deferred items already dispositioned (Level-I NAMED deferral, AI-3) and do not involve state sharing.

---

*Prepared under the WS-4 commission. All cited tests executed 2026-12-13. No runtime behaviour beyond the authorised WS-4 surfaces is implicated.*


<!-- ===== END: WS4-D4-CONTEXT-ISOLATION-ASSESSMENT-01.md ===== -->


<!-- ===== BEGIN: WS4-D5-TIMEOUT-CANCELLATION-MODEL-01.md ===== -->

# WS4-D5-TIMEOUT-CANCELLATION-MODEL-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D5; Commission §6)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§14 zero language change)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-D3-JOIN-SEMANTICS-CONTRACT-01 (§4, §7), `tests/unit/test_ws4_stage_executor_parallel.py` (timeout unit family), `tests/unit/test_ws4_probe_conformance.py` (P4-07), `tests/unit/test_ws4_runtime_loop_parallel.py` (Level-S deadlines).
**Status:** COMPLETE — smallest coherent model realised and recommended for Authority confirmation (D3 AI-2).

---

## 1. Purpose

Commission §6 directs the Executor to investigate execution timeout, stage timeout, cancellation and deferred cancellation, and to **recommend the smallest coherent model**. D5 records what was investigated, what was realised, and the recommendation. No distributed scheduler is authorised or proposed.

## 2. Investigation outcomes

| Commission §6 concept | Authored surface | Realised? | Evidence |
|---|---|---|---|
| **Execution timeout** (an invocation terminates independently) | `timeout <dur> continue` — participant-level deadline (each participant bounded from its dispatch) | **YES** — per-participant deadline | P4-07 (child-process): `timeout 500ms continue` over a 1.5 s participant — deadline enforced, participant recorded `timeout`, stage fails explicitly, unfinished work drains; unit: `test_timeout_continue_defaults_and_host_clamp_causes_participant_timeout` |
| **Stage timeout** (a stage terminates while constituent work continues) | `timeout <dur> partial` (scope deadline; successful subset aggregated) and `timeout <dur> freeze` (scope deadline; stage fails loudly) | **PARTIALLY** — admitted, not yet consumed | `partial`/`freeze` parse, survive EffectiveIR and are admitted at Locus B (L-ADMIT); runtime consumption is CONTRACT-REALISED (D3 §7) and **not yet demonstrated end-to-end** — recorded honestly as the remaining D5 gap |
| **Cancellation** (unused work stopped) | No cancellation keyword exists in the grammar | **NO hard cancellation** | Forced termination would require supervision inside excluded provider surfaces (`tool_invoker.py`, `provider_adapter.py` — WS-1 excluded). Standing limitation; hard cancellation requires a future Authority act |
| **Deferred cancellation** (unfinished work continues but is excluded from aggregation) | Emergent behaviour of early-completing strategies + drain | **YES** | Deferred cancellation with bounded drain (D3 §4): join decides at the strategy completion point; remaining participants are excluded from aggregation immediately and drained to record their natural outcomes as post-join evidence (`abandoned`); drain records (`drain`, `cancelled_keys`, participant `post_join` flags) present in join evidence (P4-04/P4-06/P4-07) |

## 3. The recommended smallest coherent model

1. **One authored deadline clause, three modes** (`continue | partial | freeze`) — all already in the grammar; no new syntax.
2. **`continue` = participant deadline** (realised, P4-07). The authored duration is **min-ed with the host `execution_limits.timeout_ms`**; authoring can never loosen the host limit (unit-verified via host-clamp test).
3. **`partial`/`freeze` = scope deadlines** (contract defined, D3 §7; consumption pending — first candidate for a narrow follow-on validation act).
4. **No cancellation primitive.** Early-completing strategies and timeouts apply **deferred cancellation with bounded drain**: excluded work continues to natural completion, is never aggregated, never decision-bearing, and is fully recorded as post-join evidence — which is exactly what P4-04/P4-05/P4-06 require to be *proven*.
5. **No distributed scheduler, no second timeout pathway.** Deadlines resolve in the single canonical coordinator (`parallel_coordinator.py` + `resolve_join_deadlines` in the loop); invalid modes fail loud **before dispatch** (`test_invalid_timeout_mode_fails_loud_before_dispatch`).

## 4. Why this is the smallest coherent model

- Every element is either existing authored language (timeout clause + modes) or emergent coordinator behaviour (drain); zero grammar/AST/EffectiveIR change (Determination §14).
- It covers all four Commission §6 concepts with explicit semantics or explicit, recorded limitations — nothing silently absent.
- Alternative models considered and rejected: forcibly terminating participant subprocesses (requires excluded-surface modification — prohibited); silent abandonment without drain records (violates WS4-I/E evidence requirements — abandoned participants must remain attributable).

## 5. Authority decision inputs

| ID | Decision | Recommendation |
|---|---|---|
| **AI-2** | Adopt deferred cancellation with bounded drain as the WS-4 cancellation model; hard cancellation out of scope | **Adopt** |
| **AI-6** (new) | `partial`/`freeze` runtime consumption remains pending; record as a bounded residual follow-up, not a WS-4 gate failure | **Record as residual** |

---

*Prepared under the WS-4 commission. Evidence cited executed 2026-12-13. No excluded provider surface was touched; no distributed scheduler introduced.*


<!-- ===== END: WS4-D5-TIMEOUT-CANCELLATION-MODEL-01.md ===== -->


<!-- ===== BEGIN: WS4-D6-SYSTEM-PROBE-PARALLELISM-EVIDENCE-01.md ===== -->

# WS4-D6-SYSTEM-PROBE-PARALLELISM-EVIDENCE-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D6)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§12 System Probe preservation)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Instrument:** System Probe `distributions/chorais-probe/` (unchanged — four canonical operations only; WS4-SP-3 satisfied, no extension proposed)
**Status:** COMPLETE — runtime coordination proven through observable execution behaviour of real probe subprocesses.

---

## 1. Method

All evidence was gathered through the canonical pathway, not test doubles: child-process execution of `run_chord_source` over real Chord compositions (harness pattern preserved from WS-1 Phase 4), with a `Popen` observer recording actual probe subprocess starts and timestamps. The probe distribution itself was **not modified** (WS4-SP-1/SP-2/SP-3). Primary operations: `delayed_echo(identifier, delay)` — the Commission-designated conformance instrument; `greet` used as the permitted control in the governance scenario.

## 2. Concurrency evidence (WS4-B)

**P4-02** (`test_p402_concurrent_execution_overlap`): three participants with 0.5 s / 0.4 s / 0.3 s `delayed_echo` sleeps inside one `> parallel { … }` block.

- Timestamped per-participant starts (`at_ms`) recorded from the observer.
- Pass condition: **earliest printf start < first-sleep start + 800 ms** — observed ≈ **727 ms**; the sequential floor for the same composition is ≈ **900 ms**. Execution overlaps in time.

## 3. Subprocess shapes observed

| Operation | argv sequence |
|---|---|
| `delayed_echo` | `["sleep", "<delay>"]` then `["printf", "%s", "<identifier>"]` |
| `greet` | `["printf", "Hello %s", "Calum"]` |

Starts are recorded individually per participant; refused participants contribute **zero** start rows (§5).

## 4. Join evidence shape (STG-06 surface)

Join evidence extracted from real execution traces (`stage_execution_end` + `join_flush` → loop locus; `stage_end` + `join_evidence` → executor locus). Observed deterministic shape:

- `join_strategy` ∈ {`all`, `any`, `quorum`, `named`}; `quorum_n` where applicable;
- `decision` `{kind, stage_status, winner, metadata{quorum_n, success_count}}`;
- `merge_order` (authored source order); `cancelled_keys`;
- `drain` per participant `{abandoned_outcome, post_join}`;
- `participant_deadline_s`, `timeout_mode`;
- participants `[{key: "tool:delayed_echo#N" | "stage:stage_X", terminal_status: succeeded|abandoned|timeout|failed|refused, attribution_codes, authored_order, post_join}]`.

## 5. Governance refusal and non-start evidence (WS4-E under concurrency)

| Scenario | Evidence |
|---|---|
| Tool-denylist refusal inside a parallel block (P4-11) | The denied `delayed_echo` row is refused with attribution, **zero subprocess starts** for that participant, while the permitted `greet` participant executes normally — governance preserved under concurrency |
| Impossible quorum, `quorum_5` of 3 (P4-09) | Loud materialisation failure `scena.materialisation.impossible_quorum`, status `error`, **zero probe subprocess starts** — detected before execution |
| Bare `> wait B` (P4-05) | Loud `scena.materialisation.wait_target_not_parallel`, zero starts |
| Level-I `strategy named` (P4-05) | Materialises (STG-04) then loud runtime refusal `runtime.join.named_required_set_unresolvable`, zero starts — never silently degraded |

## 6. Provenance (WS4-F support)

Every participant row carries `plugin_identity: probe@0.1.0` provenance and bridge invocation attribution (EBC-1B provider-carriage correction made this possible on parallel rows — ledger §3-F4b). Invocation identities are stable and distinct (`tool:delayed_echo#N`); see D9 for replay treatment.

## 7. Result propagation (STG-07 surface)

- Level-I multi-row outputs: `outputs["stage_<name>"]["delayed_echo#N"]["output_text"]`.
- ANY merges **only the winner row**; ALL/QUORUM merge in authored order.
- Sequential stages keep the plain key `"delayed_echo"` (no index) — unchanged WS-1 behaviour (P4-01).

## 8. System Probe sufficiency (WS4-L, Outcome A)

All demonstrated scheduling/coordination primitives were exercised with the **existing four operations** — `delayed_echo` (fan-out, joins, timeout, failure injection via out-of-bounds delay `99.0`), `greet` (permitted governance control), `system_name`/`read_fixture` (retained for sequential baseline). **No probe extension was required or proposed.** Gap documentation (D12 findings) concerns language expressiveness, not probe capability.

---

*Prepared under the WS-4 commission. All child-process runs executed 2026-12-13 via the canonical entry path; probe distribution unchanged.*


<!-- ===== END: WS4-D6-SYSTEM-PROBE-PARALLELISM-EVIDENCE-01.md ===== -->


<!-- ===== BEGIN: WS4-D7-ACCEPTANCE-TEST-RESULTS-01.md ===== -->

# WS4-D7-ACCEPTANCE-TEST-RESULTS-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D7; Commission §8 matrix, Gates WS4-A..WS4-G)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§10 STG-01..07 family)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Test population:** `tests/unit/test_ws4_probe_conformance.py` — **24 passed, 0 failed** (~22 s)
**Status:** COMPLETE — Commission §8 acceptance-test matrix fully executed.

---

## 1. Result summary

| Family | Tests | Result |
|---|---|---|
| STG-01..04 strategy carriage (in-process chain: parse → AST → EffectiveIR → materialised canonical stage config) | 8 | **8/8 PASS** |
| Commission P4-01..P4-12 (child-process, canonical `run_chord_source`, real probe subprocesses) | 16 | **16/16 PASS** |

Plus the supporting WS-4 unit families (already green at the L-ADMIT regression): `test_ws4_stage_executor_parallel.py`, `test_ws4_runtime_loop_parallel.py` (14), `test_ws4_parallel_coordinator.py`, and the dated WS-4 admission/fidelity classes.

## 2. Commission §8 matrix mapping

| Test | Scenario | Test id | Outcome highlights |
|---|---|---|---|
| **P4-01** | Sequential A→B→C unchanged | `TestP401SequentialExecution.test_p401_sequential_ordering_unchanged` | Starts strictly in declaration order, each ≥ one delay after the previous start — WS4-A preserved |
| **P4-02** | Parallel A,B,C | `TestP402ParallelFanOut.test_p402_concurrent_execution_overlap` | Overlap proven (earliest printf < first-sleep start + 800 ms; ≈727 ms vs ≈900 ms sequential); distinct identities; individual attribution |
| **P4-03** | ALL join | `test_p403_all_join_completes_after_all_participants`; Level-S mirror `test_p403_all_join_level_s_aggregate_locus` | Completes after every participant; `join_flush` evidence at the aggregate locus shows the same ALL semantics at the loop locus |
| **P4-04** | ANY join | `TestP404AnyJoin.test_p404_any_join_first_success_wins` | First success decides; remaining participants excluded post-join and drained (`abandoned`, post-join outcomes recorded); winner explicit |
| **P4-05** | NAMED | `test_p405_named_join_via_wait_completes_after_required`; guards `test_p405_bare_wait_name_refused_loudly`, `test_p405_level_i_named_strategy_refused_loudly` | `> wait stage_B` completes only after B; bare names and Level-I named refuse loudly with zero starts |
| **P4-06** | QUORUM(2) | `TestP406QuorumJoin.test_p406_quorum_two_of_three` | Completion after any two successes; surplus abandoned post-join; `decision.metadata{quorum_n, success_count}` recorded |
| **P4-07** | Participant timeout | `TestP407ParticipantTimeout.test_p407_timeout_continue_deadline_enforced` | `timeout 500ms continue`: deadline enforced per participant, timed-out participant recorded loudly, stage fails explicitly, drain lets unfinished work finish excluded |
| **P4-08** | Participant failure | `TestP408ParticipantFailure.test_p408_participant_failure_explicit_and_attributed` | Out-of-bounds delay (`99.0`) → explicit failure typing + attribution; healthy participant still completes; stage fails explicitly |
| **P4-09** | Impossible quorum | `TestP409ImpossibleQuorum.test_p409_impossible_quorum_detected_at_materialisation` | `quorum_5` of 3 → loud materialisation failure, zero subprocess starts |
| **P4-10** | Replay | `TestP410ReplayDeterminism.test_p410_replay_join_evidence_stable` | Deterministic join-evidence core identical across repeated runs after stripping environmental values (see D9) |
| **P4-11** | Refusal in parallel | `TestP411GovernanceRefusalInParallel.test_p411_refusal_pre_subprocess_in_parallel_block` | Denied row refused pre-subprocess with attribution; permitted row executes — governance preserved under concurrency |
| **P4-12** | Repeated execution | `test_p412_repeated_any_winner_stability`, `test_p412_repeated_any_winner_stability_outputs` | Stable ANY winner (`tool:delayed_echo#1`) and identical merged user-visible output across runs |

## 3. STG family mapping (Determination §10)

| STG | Carriage tests (in-process) | Runtime/replay/user tests |
|---|---|---|
| STG-01 Parse | `test_stg_default_all_join_chain`, `test_stg_any_strategy_chain`, `test_stg_first_strategy_chain`, `test_stg_quorum_strategy_chain`, `test_stg_timeout_chain`, `test_stg_named_wait_chain`, `test_stg_level_i_named_materialises_strategy` | `test_stg_strategy_all_is_unauthorable_parse_gap` (loud gap recorded) |
| STG-02 AST | same tests (qualifier dict asserted) | — |
| STG-03 EffectiveIR | same tests (`parallel_mode/parallel_strategy/timeout_ms/timeout_mode/wait_for`) | — |
| STG-04 Materialisation | same tests (materialised stage config; `wait_for` tuple normalised) | L-ADMIT admission (`chorais/scena/ast.py`, F4/F4b) |
| STG-05 Runtime consumption | — | P4-02..P4-11 (behaviour changes per strategy) |
| STG-06 Replay | — | P4-10 |
| STG-07 User evidence | — | P4-12 (merged outputs) |

## 4. Gate coverage

| Gate | Evidence |
|---|---|
| WS4-A sequential preserved | P4-01 |
| WS4-B parallel demonstrated | P4-02 (+ executor barrier-concurrency unit) |
| WS4-C ALL/ANY/NAMED/QUORUM | P4-03..P4-06 (+ P4-09 loud quorum guard) |
| WS4-D isolation | D4 (unit + child evidence) |
| WS4-E governance | P4-11, P4-05 guards, P4-09 |
| WS4-F replay | P4-10, P4-12 (D9) |
| WS4-G full matrix executed | this document — 24/24 |

## 5. Notes

- All P4 child-process tests execute through the **canonical** entry (`run_chord_source`) — no test-only invocation route (WS-1 posture maintained).
- The only non-passing authored forms are the two recorded grammar gaps (`strategy all` lowercase; `QUORUM(2)` parenthesised) — both are loud parse failures documented in D12, not test failures.
- WS4-L Outcome A satisfied: no probe extension needed.

---

*Executed 2026-12-13 from the repository root with `.venv/bin/python -m pytest tests/unit/test_ws4_probe_conformance.py -q`. Full-suite regression in D8.*


<!-- ===== END: WS4-D7-ACCEPTANCE-TEST-RESULTS-01.md ===== -->


<!-- ===== BEGIN: WS4-D8-REGRESSION-ASSESSMENT-01.md ===== -->

# WS4-D8-REGRESSION-ASSESSMENT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D8)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** COMPLETE — full suite green; every delta attributed; no silent fixture rewriting.

---

## 1. Full unit suite

| Point in time | Result | Runtime |
|---|---|---|
| Pre-L-ADMIT WS-4 baseline | 10,083 passed, 12 skipped, 0 failures | — |
| Post L-ADMIT (ledger §4) | 10,082 passed, 12 skipped, 0 failures | 216 s |
| **Post conformance-evidence phase (current)** | **10,106 passed, 12 skipped, 0 failures** | **238 s** |

## 2. Delta attribution (mandatory per Commission §8.1)

Post-L-ADMIT → current delta = **+24**, fully attributed to one new file:

- `tests/unit/test_ws4_probe_conformance.py` — 24 tests (8 in-process STG-01..04 strategy-carriage tests + 16 child-process P4-matrix tests).

No other test file changed count. No existing test was weakened, skipped, or removed to obtain passing results.

## 3. XM8 lockdown status

- **3 subfailures, all accounted**: F2 (`stage_executor.py`), F3 (`runtime_loop.py`), F4 (`scena/ast.py`) drift versus the manifest — all authorised WS-4 implementation chains recorded in the freeze ledger (§3-F2, §3-F3, §3-F4/F4b). Manifest digest row remains green (`6e132f69…` unchanged).
- Pre-existing stale-manifest rows remain distinguishable from WS-4 changes (ledger discipline preserved; no drift retrospectively attributed to WS-4).
- Re-pinning remains a separate Authority act — no manifest edit performed.

## 4. Pre-existing populations

- The **61 pre-existing batch/integration failures** remain under M-1 attribution (WS-1 closure disposition). WS-4 made no changes to registry/version-resolution, persona resolution, batch, documentation, or tooling populations; their counts are unchanged.
- These failures are not attributable to WS-4 and are unaffected by it.

## 5. Fixture integrity

- No golden or certified fixture was rewritten during the conformance-evidence phase.
- The only fixture-adjacent WS-4 impact is the admission-disposition register updates (`chord/conformance/dispositions.py`, ledger §5) — recorded, attributable, and covered by the dated disposition-flip test classes.
- Note: the drift-affected pinned files (F2/F3/F4) mean the on-disk golden expectations were produced by the WS-4-authorised runtime; the freeze ledger is the authoritative reconciliation record pending re-freeze.

## 6. Verdict

Regression results are complete, attributable, and consistent with the accepted implementation baseline (Commission Gate P5-D discipline carried into WS-4): **zero unattributed failures**, zero fixture rewrites, XM8 drift fully reconciled in the ledger.

---

*Full suite executed 2026-12-13: `.venv/bin/python -m pytest tests/unit -q` (238 s). Ledger §4 updated with the same figures.*


<!-- ===== END: WS4-D8-REGRESSION-ASSESSMENT-01.md ===== -->


<!-- ===== BEGIN: WS4-D9-REPLAY-ASSESSMENT-01.md ===== -->

# WS4-D9-REPLAY-ASSESSMENT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D9; Gates WS4-F)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§8 traceability chain terminates in replay evidence)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Inputs consumed:** WS4-D3-JOIN-SEMANTICS-CONTRACT-01 §9; `tests/unit/test_ws4_probe_conformance.py` (P4-10, P4-12); `tests/unit/test_ws4_stage_executor_parallel.py::test_deterministic_join_evidence_stable_across_runs`; `tests/unit/test_ws4_parallel_coordinator.py` (deterministic decision tests).
**Status:** COMPLETE — deterministic join semantics demonstrated at the join-evidence level under the D3 §9 contract.

---

## 1. Contract under test (D3 §9)

May vary between runs (recorded, non-authoritative): completion order, wall-clock timing, straggler post-join timing, latency measurements, environmental values (e.g. OS-dependent `system_name` results).
May **not** vary: strategy decision (given the same participant terminal statuses), winner selection, merge order, selected result content, refusal attribution, participant keys, join-evidence structure.

## 2. Evidence

### 2.1 Join-evidence stability (P4-10)

`test_p410_replay_join_evidence_stable` executes an equivalent ALL composition **twice** in separate child processes and compares canonicalised join evidence:

- The canonicalisation (`_canonical_evidence`) strips environmental values: `completion_order_observed`, drain timing, participant `completion_order`, latency/invocation-id environmental fields.
- After stripping, the deterministic core is **identical across runs**: strategy, decision (`kind`, `stage_status`), `merge_order`, participant keys, terminal statuses, attribution codes.
- In-process mirror: `test_deterministic_join_evidence_stable_across_runs` fingerprints join evidence over repeated executions (deterministic-flagged stage).

### 2.2 Winner and selection stability (P4-12)

- `test_p412_repeated_any_winner_stability`: repeated ANY composition selects the same winner (`tool:delayed_echo#1`) in both runs — completion order does not influence selection because the composition's timing separation makes the winner deterministic, and the coordinator records the winner explicitly rather than re-deriving it from observed order.
- `test_p412_repeated_any_winner_stability_outputs`: the **merged user-visible output** is identical across runs (row keys + `output_text` compared; latency-bearing fields excluded).

### 2.3 Merge-order determinism (coordinator unit level)

`test_ws4_parallel_coordinator.py` proves the decision functions are pure over terminal-status sets: `first` resolves by authored-order tie-break; `any` completes only on first success; quorum counts successes deterministically. Merge order is authored source order everywhere (D3 §8); completion order is recorded as evidence only and is never decision-bearing.

### 2.4 Failure and refusal replay

- Refused participants remain attributable in join evidence (P4-11: denied row recorded `refused` with attribution codes and zero subprocess starts).
- Failed participants remain attributable (P4-08: explicit failure typing per participant).
- Abandoned (drained) participants remain attributable post-join (P4-04/P4-06/P4-07 drain records).
- Replay does **not** bypass current governance: replay reconstructs the join semantics from evidence; it is not an execution bypass (D3 §9).

## 3. Scope limitation (honest recording)

Join-level replay is demonstrated at the **join-evidence and merged-output level** through the canonical entry path. WS-1's invocation-level replay contract is unchanged. A dedicated replay-digest surface for concurrent compositions (e.g. golden replay digest files for parallel compositions) was **not** created — replay evidence is currently extracted from live trace evidence in tests. Any golden replay-digest extension for parallel compositions is an Authority decision (candidate residual follow-up, D10).

## 4. Verdict

WS4-F satisfied within Phase scope: deterministic join identity, decision, merge order, selection and attribution are stable under repeated execution; environmental variation is cleanly separated; failures and refusals remain replay-attributable.

---

*All cited executions 2026-12-13. Environmental-value stripping applied identically to both runs (P4-10).*


<!-- ===== END: WS4-D9-REPLAY-ASSESSMENT-01.md ===== -->


<!-- ===== BEGIN: WS4-D10-EXECUTIVE-RECOMMENDATION-01.md ===== -->

# WS4-D10-EXECUTIVE-RECOMMENDATION-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 (Deliverable D10; Commission §16)
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** COMPLETE — Executor recommendation only. **The Executor does not self-certify acceptance or closure; final determination is reserved to the Authority.**

---

## 1. Recommendation (Commission §16)

**PASS WITH RESIDUAL CONCERNS**

All mandatory WS-4 acceptance criteria within the authorised envelope are satisfied, with bounded residual concerns preserved below. No stop condition (Commission §15) was triggered: no excluded certified surface was modified, no pathway bypasses canonical governance, no refusal is represented as success, no identity/provenance/replay guarantee was weakened, no frozen API was broken, no unauthorised pinned-file modification occurred beyond the ledgered chains, and no standing pause was violated.

## 2. Headline determination

Existing Chord concurrency semantics — previously CONTRACT-REALISED only — are now **RUNTIME-REALISED through the canonical runtime with zero grammar, parser, AST or EffectiveIR changes** (Determination §14 preferred outcome achieved). Parallel fan-out, the ALL/ANY/NAMED-S/QUORUM join family, participant timeouts (`continue`) and deferred cancellation with bounded drain are demonstrated through real Chord compositions and real System Probe subprocesses (D6/D7). The original MVP assessment's "parallel constructs are contractual rather than operational" finding is thereby resolved for the realised subset.

## 3. Acceptance gates

| Gate | Determination | Evidence |
|---|---|---|
| WS4-A Sequential preserved | **SATISFIED** | P4-01; D11 sequential row unchanged |
| WS4-B Parallel demonstrated | **SATISFIED** | P4-02 (measurable overlap 727 ms vs ~900 ms floor) |
| WS4-C Joins implemented or dispositioned | **SATISFIED** | ALL/ANY/QUORUM runtime-realised (P4-03/04/06/09); NAMED Level-S realised (P4-05), Level-I DEFERRED-EXPLICIT (AI-3); `partial`/`freeze` timeout modes admitted, consumption recorded pending (AI-6) |
| WS4-D Isolation | **SATISFIED** | D4 (all five §7 properties) |
| WS4-E Governance preserved | **SATISFIED** | P4-11 refusal pre-subprocess under concurrency; zero-start evidence; single pathway |
| WS4-F Replay preserved | **SATISFIED** | P4-10/P4-12; D9 (golden-digest surface flagged as follow-up) |
| WS4-G Full matrix executed | **SATISFIED** | D7 — 24/24 conformance + full suite 10,106/12/0 |
| WS4-H Language fidelity | **SATISFIED** | Every realised capability maps to authored Chord → EffectiveIR → runtime consumer → evidence (D11 addendum rows) |
| WS4-I Primitive coverage | **SATISFIED** | WS4-PRIMITIVE-INVENTORY-01 + D11 addendum — every primitive has a status; none silently disappeared |
| WS4-J Runtime consumption | **SATISFIED** | STG-05 demonstrated per strategy (P4-02..P4-11), not carriage alone |
| WS4-K End-to-end traceability | **SATISFIED** | D11 addendum links source → IR → consumer → test ids per row |
| WS4-L System Probe sufficiency | **SATISFIED — Outcome A** | All primitives exercised via the existing four operations; no extension proposed |
| WS4-M No grammar modification | **SATISFIED** | Zero parser/grammar/AST/EffectiveIR changes (ledger §2; pinned chord-side surfaces untouched) |

## 4. Realisation assessment (R1–R5)

| Capability | Level | Basis |
|---|---|---|
| Sequential execution | END-USER-REALISED | WS-1 closure (five entry points) |
| Parallel fan-out; ALL/ANY/QUORUM joins; NAMED (Level-S); timeout `continue`; deferred cancellation + drain; determinism enforcement; join-level replay | **RUNTIME-REALISED** | Canonical `run_chord_source` child-process evidence (D6/D7). **Entry-point parity for the concurrency surface (CLI/HTTP) has NOT been demonstrated** — an R5 claim for parallel semantics would require WS-1-Phase-5-style parity validation. Flagged as a remaining Authority decision, not asserted |
| Timeout `partial`/`freeze` runtime consumption | CONTRACT-REALISED (admitted) | D5 AI-6 |
| Level-I NAMED join | DEFERRED-EXPLICIT | AI-3; loud refusal, no silent degradation |
| Barrier, with-blocks, persona/cluster/memory anchors | REJECTED-LOUD — REMAINS | WS-5/WS-6 scope |
| Retry, backoff, `stage_order` | NOT-CLASSIFIED / DEFERRED | Recorded per WS4-I |

## 5. Language findings and Authority decision inputs

Zero grammar changes were made. The following gaps/preferences are recorded for Authority disposition (none blocks the recommendation):

| ID | Finding |
|---|---|
| AI-1 | `strategy all` (lowercase) is unauthorable (reserved lexer token); uppercase `ALL` parses; runtime normalises case-insensitively; documented form is uppercase |
| AI-2 | Deferred cancellation with bounded drain adopted as the cancellation model (D5) |
| AI-3 | Level-I NAMED deferral confirmed as explicit (loud refusal) |
| AI-4 | Same-stage parallel+wait ambiguity → loud materialisation failure (v1 restriction) |
| AI-5 | `barrier`/`stage_order` remain REJECTED-LOUD / DEFERRED |
| AI-6 | `timeout partial`/`freeze` runtime consumption pending (D5) |
| AI-7 (new) | The `> deterministic` qualifier is **unreachable on parallel stages** — the grammar permits one qualifier per stage, so a stage cannot author both `> parallel` and `> deterministic`; deterministic join evidence is currently produced by default rather than by authored assertion. Recorded as a language-gap observation (WS4-PC-6 candidate) |
| AI-8 (new) | Level-S `> wait X` over a **zero-deferral** participant set silently no-ops (loudness fires only when deferred markers exist). Flagged as a candidate residual concern, not enshrined as a passing test |

## 6. Residual concerns (proposed identifiers; Authority to adopt)

| Proposed ID | Concern | Status | Destination |
|---|---|---|---|
| RC-WS4-1 | `deterministic` qualifier unreachable on parallel stages (AI-7) | OPEN, routed | Authority decision input; ECOS-J or narrow grammar review if authoring is required |
| RC-WS4-2 | Zero-deferral Level-S wait silently no-ops (AI-8) | OPEN, routed | Narrow runtime-diagnostic follow-up or recorded acceptance |
| RC-WS4-3 | `timeout partial`/`freeze` runtime consumption pending (AI-6) | OPEN, routed | Narrow validation activity under WS-4 authority |
| RC-WS4-4 | Parallel-surface entry-point parity (R5 for concurrency) not demonstrated | OPEN, routed | Potential future parity commission (WS-1 Phase-5 pattern) |
| RC-WS4-5 | Join-level replay currently evidence-extracted, not golden-digest-backed (D9 §3) | OPEN, routed | Replay-surface extension decision |

Carried concerns unaffected: **RC-I11-1 (OPEN, ECOS-J)**, **RC-P4-1 (OPEN, ECOS-J)**. Note: RC-I11-1 (duplicate admitted identity) and RC-P4-1 (admission-refusal attribution) are if anything more salient under concurrency, where participant attribution depends on identity discipline.

## 7. Remaining Authority actions

1. Dispose of the WS-4 acceptance recommendation and gates.
2. Dispose of decision inputs AI-1..AI-8.
3. Adopt or rename proposed residual concerns RC-WS4-1..5.
4. Authorise the consolidated XM8 re-freeze (ledger §3-F2/F3/F4/F4b chains) — separate act; not executed by the Executor.
5. Decide whether a concurrency entry-point parity commission (RC-WS4-4) is required before WS-5, or whether RUNTIME-REALISED suffices as the WS-5 substrate.
6. Confirm the WS-5 opening (per the standing sequence: WS-4 → WS-5 persona execution on the proven coordination substrate).

## 8. Commission §11 closure-recommendation criteria

Parallel execution is operational; join semantics are operational; timeout behaviour is understood (`continue` realised; `partial`/`freeze` contract-pending, explicitly recorded); governance survives concurrent execution (P4-11); replay survives concurrent execution (P4-10/12); no standing pause violated; no unauthorised runtime architecture introduced. The criteria for *recommending* closure are met; the recommendation itself is not closure.

---

*Prepared under AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 and the binding strategy-semantics determination. D10 recommends; the Authority disposes. WS-4 closure is not self-certified.*


<!-- ===== END: WS4-D10-EXECUTIVE-RECOMMENDATION-01.md ===== -->


<!-- ===== BEGIN: WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01.md ===== -->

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


<!-- ===== END: WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01.md ===== -->


<!-- ===== BEGIN: WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md ===== -->

# WS4-D12-STRATEGY-CAPABILITY-MATRIX-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (§9)
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Evidence basis:** `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json` (actual parser-chain execution, 8 samples, `strategy_parse_probe.py`); sample sources in `strategy-samples/` (§11 permanent record)
**Status:** COMPLETE (investigation matrix; recommends; no parser/grammar/AST/EffectiveIR change made)

---

## 1. Method (Determination §5: no inference)

Every row below is grounded in **actual parser behaviour**, executed 2026-12-13 via `strategy_parse_probe.py` against the frozen chain: `parse_chord_text` → AST → `IRBuilder.build_file_ir` → `EffectiveIRBuilder.build_scena_effective_ir` → `ScenaAST.from_effective_ir` (the Locus B materialisation gate). Sample sources are minimal complete Chord files in `strategy-samples/` and form the permanent §11 evidence record.

## 2. D12 Matrix

| Strategy | Example Chord Source | Parses | AST | EffectiveIR | Runtime Consumer Exists | Runtime Realisable | Grammar Change Required |
|---|---|---|---|---|---|---|---|
| **ALL** (uppercase) | `stage J > parallel strategy ALL { tool ProbeGreet }` | **PASS** | **PASS** (`qualifier.strategy = "ALL"`) | **PASS** (`StageIR.parallel_strategy = "ALL"`, `str`) | ✗ — Locus B loud refusal (`scena.materialisation.unsupported_scheduling_qualifier`, names `parallel, parallel-actions, parallel-strategy`) | **YES** — runtime-only: implement strategy registry + coordinator join behaviour; admit at Locus B | **NO** |
| **ALL** (lowercase) | `stage J > parallel strategy all { … }` | **FAIL** — `mismatched input near 'all' expected '>', IDENTIFIER` (lowercase `all` lexes as the reserved `ALL` token, `Chord.g4:1150`) | n/a | n/a | ✗ | Only via uppercase form | Only if lowercase surface form is required — **not required if uppercase accepted** (see §4 asymmetry note) |
| **FIRST** | `stage L > parallel strategy first { … }` | **PASS** | **PASS** (`"first"`) | **PASS** | ✗ — Locus B refusal | **YES** — runtime-only | **NO** |
| **ANY** | `stage A > parallel strategy any { … }` | **PASS** | **PASS** (`"any"`) | **PASS** | ✗ — Locus B refusal | **YES** — runtime-only | **NO** |
| **NAMED** | `stage N > parallel strategy named { … }` | **PASS** | **PASS** (`"named"`) | **PASS** | ✗ — Locus B refusal | **YES** — runtime-only (D3 must define how named participants are declared — complement to `> wait`, see §5) | **NO** |
| **QUORUM** (bare) | `stage Q > parallel strategy quorum { … }` | **PASS** | **PASS** (`"quorum"`) | **PASS** | ✗ — Locus B refusal | **YES**, but bare form carries no N value | **NO** |
| **QUORUM(2)** (parenthesised) | `stage Q > parallel strategy QUORUM(2) { … }` | **FAIL** — `mismatched input '(' expected '{', '}'` | n/a — never parses | n/a | ✗ | Not via this surface form | **YES — only for this surface form** (grammar has no strategy-argument production; §4 of this matrix) |
| **QUORUM(2)** (encoded) | `stage Q > parallel strategy quorum_2 { … }` | **PASS** | **PASS** (`"quorum_2"`) | **PASS** (`parallel_strategy = "quorum_2"`, `str`) | ✗ — Locus B refusal | **YES** — runtime metadata carries the value: `StageIR.parallel_strategy: str \| None` (`types.py:788`); runtime parses the convention | **NO** |

**Additional strategies discovered:** the grammar surface is an **open identifier namespace** — `STRATEGY IDENTIFIER` accepts any identifier (`Chord.g4:486–489`). No strategy vocabulary is enforced anywhere in the chain. Consequence for D3: the runtime coordinator **must fail loudly on unrecognised strategy names** (fail-closed posture) or unknown strategies would be silently accepted-then-ignored — the exact anti-pattern EBC-1 prohibits.

## 3. Determination §5 QUORUM(2) answers (evidence-based)

| §5 question | Answer | Evidence |
|---|---|---|
| Parenthesised strategy arguments authorable today? | **NO** | `strategy_quorum_paren.chord` → `ChordParseError: mismatched input '(' expected '{', '}' at line 18:46` |
| Such forms parse successfully? | **NO** | Same |
| Survive AST construction? | **N/A** — never parses | Same |
| Survive EffectiveIR? | **N/A** — never parses | Same |
| Strategy name alone encodes the semantics? | **YES** | `strategy quorum_2` parses, survives AST (`"quorum_2"`) and EffectiveIR (`parallel_strategy = "quorum_2"`, type `str`) |
| Runtime metadata can carry the quorum value? | **YES** | `StageIR.parallel_strategy: str \| None` (`chorais/chord/ir/types.py:788`); the convention-encoded identifier carries the value through the existing chain with zero schema change |
| Is a parser change genuinely required? | **NO** for the strategy-name-encoded form. **YES only if** the Authority requires the literal `QUORUM(2)` surface form — the grammar (`STRATEGY IDENTIFIER`, `Chord.g4:486–489`; `chord.ebnf:473–474`) has no argument production, so parenthesised arguments cannot be authored without a grammar change. Per WS4-PC-6, that would require a dedicated Authority decision input with the alternatives below recorded | Probe results |

## 4. Findings and honest caveats

1. **The determination's strategy-first hypothesis is CONFIRMED for the realisation core.** ALL (uppercase), FIRST, ANY, NAMED, and QUORUM-as-encoded-identifier all parse and survive to EffectiveIR today. Runtime-only realisation (strategy registry + coordinator join semantics + Locus B admission) is sufficient — **zero parser, grammar, AST, or EffectiveIR changes** for the preferred outcome (Determination §14).
2. **Reserved-word asymmetry (unanticipated).** Lowercase `all` is a reserved lexer token (`ALL : 'all'`, `Chord.g4:1150`) and **cannot** follow `strategy`, while uppercase `ALL` is a plain identifier and parses. The authoring convention for the ALL strategy is therefore `strategy ALL` (or a case-insensitive runtime normalisation decision in D3). This is an authoring-surface asymmetry, not a functional gap; no grammar change is recommended for WS-4. Flagged for Authority visibility.
3. **Open-vocabulary risk.** Because any identifier is accepted as a strategy name, the runtime design (D3) MUST define a closed, loud strategy vocabulary: recognised names (all/first/any/named/quorum-encoded) get semantics; unrecognised names fail loudly at materialisation or dispatch. Otherwise unknown strategies silently degrade to default behaviour — prohibited.
4. **No argument carriage exists.** There is no surface form for strategy parameters (`QUORUM(2)` fails decisively). The two viable representational options for parameterised strategies, both already demonstrated: (a) **convention-encoded identifier** (`quorum_2`) — zero grammar change, value carried in `parallel_strategy` string; (b) **numeric suffix parsing convention** at runtime over the same field. Option (c) — grammar extension for parenthesised arguments — is available only via a separate WS4-PC-6 Authority decision input and is **not recommended** given (a) suffices.
5. **Materialisation gate posture unchanged.** All passing samples currently fail loudly at Locus B naming `parallel, parallel-actions, parallel-strategy` — the recorded WS-1 REJECTED-LOUD posture. Realisation order (Determination §7): implement runtime consumption FIRST, then (and only in the same authorised change) convert the specific qualifier refusals to admissions.

## 5. NAMED strategy and `> wait` relationship (D3 input)

Two authored mechanisms overlap for NAMED join semantics:

- `> wait ResearcherA, ResearcherB, ResearcherC` — stage-level dependency edges (`DependencyEdgeIR`, ORD-13; fixture `wait_join.chord`): *which* participants the join waits on.
- `> parallel strategy named` — completion policy over the fan-out participants: *how* completion is decided.

D3 shall define their compositional contract (e.g. `> wait` names the participants; the coordinator's join policy governs completion). Both forms are already language-expressible; no grammar change is implicated.

## 6. STG-01..STG-07 status (Determination §10 family)

| Test | ALL(upper) | ALL(lower) | FIRST | ANY | NAMED | QUORUM bare | QUORUM(2) paren | QUORUM(2) encoded |
|---|---|---|---|---|---|---|---|---|
| STG-01 Parse | PASS | **FAIL** | PASS | PASS | PASS | PASS | **FAIL** | PASS |
| STG-02 AST | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS |
| STG-03 EffectiveIR | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS |
| STG-04 Materialisation | REJECTED-LOUD (current, expected) | n/a | REJECTED-LOUD | REJECTED-LOUD | REJECTED-LOUD | REJECTED-LOUD | n/a | REJECTED-LOUD |
| STG-05 Runtime consumption | pending realisation | — | pending | pending | pending | pending | — | pending |
| STG-06 Replay | pending | — | pending | pending | pending | pending | — | pending |
| STG-07 User evidence | pending | — | pending | pending | pending | pending | — | pending |

No strategy may be classified REALISED until STG-01..STG-07 all pass (Determination §10). Current classification for every strategy row: **CONTRACT-REALISED (parse → EffectiveIR complete), RUNTIME-UNREALISED (materialisation refuses loudly, no runtime consumer)**.

---

## Addendum (2026-12-13, post-implementation): STG-01..07 execution results

The original §6 table is preserved above; statuses below are dated updates, not rewrites. Admission was realised by L-ADMIT + EBC-1B (`chorais/scena/ast.py`, ledger §3-F4/F4b); runtime consumption by the strategy registry (`chorais/runtime/parallel_coordinator.py`) with Level-I dispatch (`stage_executor.py`, F2) and Level-S join-locus flush (`runtime_loop.py`, F3). Evidence: `tests/unit/test_ws4_probe_conformance.py` (D7), plus the WS-4 unit families.

| Test | ALL(upper) | ALL(lower) | FIRST | ANY | NAMED | QUORUM bare | QUORUM(2) paren | QUORUM(2) encoded | timeout continue |
|---|---|---|---|---|---|---|---|---|---|
| STG-01 Parse | PASS | **FAIL (gap)** | PASS | PASS | PASS | PASS | **FAIL (gap)** | PASS | PASS |
| STG-02 AST | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS | PASS |
| STG-03 EffectiveIR | PASS | n/a | PASS | PASS | PASS | PASS | n/a | PASS | PASS |
| STG-04 Materialisation | **PASS** (was REJECTED-LOUD — L-ADMIT admission) | n/a | **PASS** | **PASS** | **PASS** | PASS carriage; loud at runtime admission (no n carrier, `scena.materialisation.malformed_parallel_strategy`) | n/a | **PASS** | **PASS** |
| STG-05 Runtime consumption | **PASS** (P4-03, P4-08) | n/a | **PASS** (executor `test_first_strategy_wins_on_fast_success`; coordinator `test_join_first_completes_on_first_terminal_and_abandons_rest`) | **PASS** (P4-04) | **Level-S PASS** (P4-05); Level-I loud refusal (`runtime.join.named_required_set_unresolvable`, P4-05) | n/a | n/a | **PASS** (P4-06, P4-09 loud guard) | **PASS** (P4-07) |
| STG-06 Replay | **PASS** (P4-10) | n/a | PASS (coordinator pure-decision tests) | **PASS** (P4-10 class) | PASS (P4-05 flush decision evidence) | n/a | n/a | **PASS** (P4-10 class) | **PASS** (P4-07 drain records) |
| STG-07 User evidence | **PASS** (P4-03/P4-12 merged outputs) | n/a | PASS (executor merged-output test) | **PASS** (P4-12 outputs) | **PASS** (P4-05 join-locus evidence) | n/a | n/a | **PASS** (P4-06 participant rows) | **PASS** (P4-07) |

**Classification update:** ALL (uppercase, and the absent-strategy default), FIRST, ANY, NAMED (Level-S), QUORUM (encoded `quorum_<n>`), and timeout-continue are **RUNTIME-REALISED** for STG-01..07. ALL lowercase and parenthesised `QUORUM(2)` remain recorded parse gaps (loud, no grammar change made — AI-1 / D3 §3.2). Level-I NAMED is DEFERRED-EXPLICIT. Case normalisation at runtime is total over the identifier space (coordinator parametrised test incl. `"ALL"`, `"Named"`, `" quorum_3 "`).

**Determination §14 preferred outcome achieved:** zero parser, grammar, AST and EffectiveIR changes; runtime-only realisation; existing four probe operations sufficed (Outcome A, WS4-L).

## 7. Recommendations to D2/D3

1. Adopt strategy-based realisation per Determination §3: a runtime strategy registry interpreting `StageIR.parallel_strategy` over a common parallel fan-out/fan-in coordinator.
2. Strategy vocabulary (proposed, D3 to formalise): `ALL`, `FIRST`, `ANY`, `NAMED`, `QUORUM<n>` (convention-encoded, e.g. `quorum_2`); case handling decision required for `ALL` vs `all` (recommend: runtime normalises case-insensitively OR documents uppercase-only convention — Authority to confirm preference).
3. Unknown strategy names → loud failure (fail-closed), naming the authored strategy and the stage.
4. No grammar, parser, AST, or EffectiveIR change is requested. The parenthesised-argument form is recorded as available-via-WS4-PC-6 only if the Authority later requires it.

---

*Prepared under AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01. All parse results are actual executed behaviour (probe + samples preserved in this work dir). No parser, grammar, AST or EffectiveIR modification made. XM8-pinned surfaces untouched.*


<!-- ===== END: WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md ===== -->


<!-- ===== BEGIN: WS4-PRIMITIVE-INVENTORY-01.md ===== -->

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


<!-- ===== END: WS4-PRIMITIVE-INVENTORY-01.md ===== -->


<!-- ===== BEGIN: WS4-LADMIT-IMPLEMENTATION-RECORD-01.md ===== -->

# WS4-LADMIT-IMPLEMENTATION-RECORD-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** COMPLETE — dated implementation record referenced by the WS-4 freeze-digest ledger (F4 row) and the active-tranche WS-4 sections.
**Authority basis:** Commission Addendum "WS-4 Runtime Boundaries" (Authorised Runtime Scope: execution coordinators, scheduling machinery, runtime dispatch, join/timeout/cancellation handling, aggregation coordination); Addendum WS4-A §2 (parser/grammar preservation, WS4-PC-1..4); Determination §2 (strategy-first), §6 (parser preservation), §14 (zero grammar/parser/AST/EffectiveIR changes).

---

## 1. Purpose

Record the complete, cumulative WS-4 runtime-realisation implementation delivered under the commission's authorised runtime scope, across the four realisation loci fixed by D2:

| Locus | Surface | File | Freeze row |
|---|---|---|---|
| **L-ADMIT** | Locus B gate admission of the realised scheduling-qualifier subset | `chorais/scena/ast.py` (`from_effective_ir`) | F4 |
| **L-FANOUT-I** | Invocation-level (Level-I) parallel block dispatch | `chorais/runtime/stage_executor.py` | F2 |
| **L-FANOUT-S** | Authored-explicit Level-S stage deferral, join flush, deadlines | `chorais/runtime/runtime_loop.py` | F3 |
| **L-JOIN** | Shared coordinator: strategies, joins, aggregation, merge | `chorais/runtime/parallel_coordinator.py` (new, unpinned) | — (untracked addition) |

No grammar, parser, AST (Chord-side `chord/ir/*`) or EffectiveIR change was made. Pinned chord-side compiler surfaces (`chord/ir/builder.py`, `chord/ir/effective_builder.py`) are untouched. Digest chains are held in `WS4-FREEZE-DIGEST-LEDGER-01.md`; this record carries the behavioural implementation detail the ledger references.

## 2. L-ADMIT — Locus B admission (`chorais/scena/ast.py`)

**Pre-state (WS-1 posture):** `from_effective_ir` refused every authored scheduling qualifier with the blanket loud token `scena.materialisation.unsupported_scheduling_qualifier`. Carriage existed end-to-end (grammar → AST → EffectiveIR) but materialisation was the loud wall — the D1/D11 "CONTRACT-REALISED, materialisation REJECTED-LOUD" posture.

**Implemented change (closed-vocabulary admission):**

1. The blanket refusal is **retired** for the realised subset. Admission is a closed vocabulary, not an open pass-through: any *other* qualifier population still fails loudly (the gate is fail-closed by construction — the admitted set is enumerated in code, everything else retains the refusal pathway).
2. `barrier_stages` **remains REJECTED-LOUD** under the new dedicated token `scena.materialisation.unsupported_barrier_qualifier`, naming the stage and the barrier population in the message. The old retired token is documented here and in the ledger; it is not silently erased (no historical rewrite — the WS-1 loud posture is recorded as superseded, per ledger §6).
3. `with_blocks` remains REJECTED-LOUD unchanged.
4. A `stage_scheduling_keys` map is built and merged into stage config **only when the corresponding qualifier was authored**. Qualifier-free stages receive their exact prior config shape — zero drift for the non-parallel corpus (this is why the full suite held green outside the deliberately updated fidelity/conformance tests).
5. Admitted carriage (D3 §4 vocabulary):
   - `parallel_mode` → `execution_parallel: True`
   - `parallel_actions` → `parallel_invocations` rows built from the EffectiveIR parallel-action population, **same row shape as `invocations`**, sorted by `(source_order, kind, target)` — the sort is the determinism anchor for fan-out identity assignment.
   - `parallel_strategy` / `timeout_ms` / `timeout_mode` / `wait_for` / `aggregate_mode` / `deterministic` → carried verbatim (`wait_for` as a list of names; `aggregate_mode` → `aggregate_mode: True`; `deterministic` → `deterministic: True`).
   - `dependency_edges` reaches the runtime **through the `wait_for` pathway only** (D2 dispositioned barrier edges loud; the loud barrier token above covers that population).

**Pass-through validation posture (binding design rule):** materialisation performs **no** strategy or timeout validation. `parallel_strategy` and `timeout_ms`/`timeout_mode` values are carried verbatim into stage config; the runtime is the single loud validator (`parse_strategy` for the closed strategy vocabulary, `resolve_join_deadlines` for deadline well-formedness). This avoids duplicated, potentially divergent validation between admission and execution and keeps one authority for fail-closed semantics. Correspondingly, admission cannot reject a strategy the runtime would reject — rejection is deferred, not weakened.

**Consequence for admission classification:** the D11/D12 STG-04 status for every admitted qualifier moves from REJECTED-LOUD to CARRIED; loud behaviour now lives solely at the runtime for strategy/timeout domains and solely at admission for the barrier/with-block domains.

## 3. Conformance disposition flips (`chord/conformance/dispositions.py`, unpinned register)

Updated under the same authority as L-ADMIT (the register is a WS-1-established unpinned surface):

| Construct | WS-1 fate | WS-4 fate | Evidence constant |
|---|---|---|---|
| `stage_ir.parallel_mode` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.parallel_actions` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.wait_for` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.aggregate_mode` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.timeout_ms` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.timeout_mode` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.parallel_strategy` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.deterministic` | REJECTED-LOUD | CONSUMED | `_E_WS4_LADMIT` |
| `stage_ir.dependency_edges` | REJECTED-LOUD | CONSUMED (wait_for pathway) | `_E_WS4_LADMIT` |
| `stage_ir.barrier_stages` | REJECTED-LOUD | **REJECTED-LOUD** (new token `…unsupported_barrier_qualifier`) | `_TOKEN_BARRIER` |
| `stage_ir.with_blocks` | REJECTED-LOUD | REJECTED-LOUD (unchanged) | — |

`_TOKEN_QUALIFIER` is retired. Test updates were made under dated WS-4 addenda recorded in-file: `tests/unit/test_ws1_semantic_fidelity_x1a.py` (7 `TestWS4AdmittedQualifierCarriageX1A` tests + `TestWS4BarrierLoudnessX1A` replacing the superseded `TestQualifierLoudnessX1A`; `_BARRIER_SOURCE` added alongside the retained `_QUALIFIER_SOURCES`) and `tests/unit/test_conformance_dispositions_ws1.py` (admitted-set-CONSUMED and barrier/with-blocks-REJECTED-LOUD assertions replacing the superseded all-qualifiers-loud test).

## 4. L-FANOUT-S — authored-explicit deferral (`chorais/runtime/runtime_loop.py`)

**Posture change.** The loop's WS-1 contract "no implicit parallelism" becomes "no **unauthored** parallelism": a stage whose authored config carries `execution_parallel` with no Level-I block population (`parallel_invocations` empty/absent) is a **Level-S marker** — its *body* is not executed inline; it is buffered as a deferred participant awaiting its join flush locus. Stage-level fan-out therefore only ever originates from an authored `> parallel` declaration (WS4-K traceability: runtime behaviour originates from authored language semantics).

**Mechanics (verified against source):**

1. **Deferral buffer.** `deferred_stage_ids` buffers Level-S markers between authoring and their join locus. A join locus is detected by the D3 J.2 rule: `bool(wait_for)` OR `bool(aggregate_mode)` (an empty list plus `aggregate_mode: True` is a valid aggregate join).
2. **Flush-before-ceremony trace ordering.** At a join stage, the buffer drains (`_flush_deferred_participants`) **before** the join stage's own body executes, so participant execution evidence precedes join-stage ceremony evidence in trace order — the observable ordering the D3 contract requires.
3. **Single-execution guarantee.** A Level-S marker's body executes exactly once — at its join flush locus — never at the deferral point. This is the subject of §5 (double-execution regression correction).
4. **Deferral-crossing guards.** Every loop termination pathway (policy termination, invalid transition, max-stage-limit, deferral boundary) first drains or loudly reports any still-buffered markers: `_deferral_boundary_result` emits `runtime.join.deferral_crossed_termination` naming the markers that never reached a join flush. Authored coordination semantics are never silently dropped at termination.
5. **Level-S stage-counter accounting.** Fan-out participants execute against forked `RuntimeState`s that **never advance the parent's `stage_counter`**; the parent advances its `tool_invocation_counter` once, past the whole deferred population, in authored order (fork `i` receives `base_counter + i`). This preserves the parent's accounting invariants (max-stage checks, X.9.x counter semantics) while participants run concurrently.
6. **Failed flush = no body.** A flush that fails (join decision: failure) substitutes a `precomputed_result` carrying the aggregated participant errors/outputs; the join stage's own body does not execute — the failure is the stage's outcome (D2 §3).
7. **Metadata, no new trace kinds.** Deferred markers report `"status": "deferred"` in stage-execution-end metadata; join flushes attach a `join_flush` evidence block to stage ceremony metadata. Zero new trace event kinds (standing exclusion respected).

## 5. Double-execution regression and the `precomputed_result` correction

Mid-implementation, the L-FANOUT-S dispatch initially executed a deferred marker's body **twice**: once at the posture-detection point (as part of the pre-existing execute pathway) and again at the join-flush ceremony. Detected during the WS-4 runtime-loop test family (`test_ws4_runtime_loop_parallel.py`) before any evidence recording.

**Correction:** the deferral point performs posture detection only — it produces no execution and instead substitutes `precomputed_result` for the ambiguous/deferred cases, and execution happens **exactly once at the ceremony locus** via the same `precomputed_result` mechanism (used both for failed-flush substitution per §4.6 and for deferred markers themselves). The corrected invariant — *one authored stage body → at most one execution* — is asserted by the WS-4 loop test family and is load-bearing for replay (P4-10) and determinism (P4-12).

This correction is recorded in the ledger F3 row as part of the authorised L-FANOUT-S change; it is a defect correction within the authorised surface, not a scope widening.

## 6. L-FANOUT-I — invocation-level dispatch (`chorais/runtime/stage_executor.py`)

1. **Block dispatch.** A stage whose config carries a non-empty `parallel_invocations` population fans out its block participants through the shared coordinator. Empty blocks are loud: `runtime.stage.parallel_block_empty` (an authored `> parallel {}` with nothing to run is a composition error, not a silent no-op).
2. **`(list, tuple)` interception.** Participant populations are intercepted as `(list, tuple)`. This is required because the scena `to_dict()` normalisation converts authored lists to tuples (ast.py `_to_python_value`); a list-only check would misroute tuple-normalised populations to the sequential pathway. Both shapes are accepted identically.
3. **Memory-op refusal in participants.** Participants may not perform memory operations (D2 §6 isolation contract): a participant attempting a memory op fails loudly rather than corrupting parent memory deltas. Parent `memory_deltas` are deep-copied per fork (`{key: list(value) for …}`).
4. **Context isolation.** Each participant receives a forked `RuntimeState` with `stage_locals={}`, its own `current_stage_id`, and a pre-assigned invocation index — no identity collisions, no shared mutable stage locals (D4 isolation contract).
5. **Named-set resolution.** Level-I NAMED joins whose required set cannot be resolved to actual participants fail loudly with `runtime.join.named_required_set_unresolvable`.

## 7. L-JOIN — shared coordinator (`chorais/runtime/parallel_coordinator.py`, new)

Serves both Level-S and Level-I fan-out (one coordinator implementation, per D2 §2 — no second scheduler).

1. **Closed strategy vocabulary (D3 §3):** `all` (default when `> parallel` authors no strategy), `first`, `any`, `named`, `quorum_<n>`. `parse_strategy` fails closed: unknown names → `scena.materialisation.unknown_parallel_strategy`; malformed names → `scena.materialisation.malformed_parallel_strategy`. The convention-encoded form `quorum_2` carries the quorum value with zero grammar change (Determination §5 evidence; parse probe `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`).
2. **Join decisions:** ALL — completes after all participants; participant failures aggregate without a join-level code (flush errors are the aggregated participant errors); ANY — completes on first success; all-failed → `runtime.join.all_participants_failed`; NAMED — required set = authored `wait_for` stage list; a required participant failing → `runtime.join.required_participant_failed`; QUORUM — completes at N successes; unattainable quorum detected up front → `runtime.join.quorum_unattainable` (P4-09).
3. **Deadline extraction — `resolve_join_deadlines`.** Extracted as a standalone function so both loci share one validation authority. `timeout_mode` semantics: `continue` bounds participants individually (the default when an authored timeout carries no mode); `partial`/`freeze` bound the join scope. Malformed values fail loudly (`runtime.join.invalid_timeout_ms` / `runtime.join.invalid_timeout_mode`). **Host clamp (D2 §7):** the host stage policy cannot be loosened by authoring — a tighter host limit clamps the authored deadline (under `continue` the clamp lands on the participant deadline; `stage_executor.py` reconciliation reads `StagePolicy.timeout_ms` and passes it as `host_timeout_ms`). This realises the previously inert `StagePolicy.timeout_ms` carriage (D1 finding) as real enforcement.
4. **Deferred cancellation (D5 model).** On scope-deadline modes, unfinished stragglers are excluded from aggregation and drained with a bounded grace (`_drain_grace_s`) — never force-terminated (forced termination is out of scope per commission §6). Statuses `abandoned`/`timeout` are recorded per participant.
5. **Deterministic aggregation.** Merge order is **authored source order, always**; completion order is recorded but never decision-bearing. Merge keys are `merged_participants` (participant identities `stage:<name>` / `tool:<target>#<index>`), not merged outputs — output keys can collide across participants; participant keys cannot. This is the J.2 determinism metadata becoming consumed.
6. **Event merge / renumbering — `merge_participant_events`.** Each aggregated participant's buffered events are renumbered into the parent logical-time continuum in authored order (`base_logical_time` = first merged event exactly; after merge `state.logical_time = next_logical_time − 1`, matching the merge convention). Event identities are rebuilt consistently: where metadata carries a stage id, `event_id` is reconstructed from (stage, renumbered logical time, kind). Local participant times survive in metadata. The first-merged-event convention and renumbering rule make traces deterministic across repeated runs (P4-12) while preserving attributable per-participant ordering.

## 8. Composition ambiguity — loud failure

Two loud tokens guard D3 §6 composition rules, both raised as `scena.materialisation.ambiguous_join_composition` (the runtime's message distinguishes the cases):

1. **Same-stage parallel + wait** (`runtime_loop.py` posture gate): a stage that is both a Level-S parallel participant and its own join locus is a contradiction — substituted loudly via `precomputed_result`, never executed.
2. **`wait_for` + non-named strategy** (`runtime_loop.py:866`): authoring a `wait_for` requirement together with a strategy other than `named` is ambiguous (D3 J-6: required-set semantics belong to NAMED alone). Loud failure; not silently reinterpreted.
3. Related loud token `scena.materialisation.wait_target_not_parallel` (`runtime_loop.py:846`): a `wait_for` naming a stage that never became a parallel participant fails loudly rather than waiting forever or silently ignoring the requirement.

## 9. New failure codes introduced (complete list)

| Code | Locus | Meaning |
|---|---|---|
| `scena.materialisation.unsupported_barrier_qualifier` | L-ADMIT | barrier qualifier remains loud; names stage + barriers |
| `scena.materialisation.unknown_parallel_strategy` | L-JOIN | strategy name outside the closed vocabulary |
| `scena.materialisation.malformed_parallel_strategy` | L-JOIN | strategy name fails the naming convention (e.g. `quorum_` without n) |
| `scena.materialisation.ambiguous_join_composition` | L-FANOUT-S | parallel+wait same stage; or wait_for + non-named strategy |
| `scena.materialisation.wait_target_not_parallel` | L-FANOUT-S | wait_for target is not a parallel participant |
| `runtime.stage.parallel_block_empty` | L-FANOUT-I | authored `> parallel` block with no participants |
| `runtime.join.named_required_set_unresolvable` | L-FANOUT-I | Level-I NAMED required set not resolvable to participants |
| `runtime.join.invalid_timeout_ms` | L-JOIN | malformed authored timeout value |
| `runtime.join.invalid_timeout_mode` | L-JOIN | malformed authored timeout mode |
| `runtime.join.quorum_unattainable` | L-JOIN | quorum N exceeds available participants |
| `runtime.join.all_participants_failed` | L-JOIN | ANY join with zero successes |
| `runtime.join.required_participant_failed` | L-JOIN | NAMED join with a failed required participant |
| `runtime.join.deferral_crossed_termination` | L-FANOUT-S | deferred markers never reached a join flush at loop termination |

No new trace event *kinds*; all new codes surface through existing canonical error/event machinery.

## 10. Regression and lockdown position (as of this record)

- Full unit suite post L-ADMIT: **10,082 passed, 12 skipped, zero failures** (216 s). Delta vs the pre-L-ADMIT baseline (10,083) fully attributed: −9 parametrised REJECTED-LOUD token items (8 qualifier flips + `dependency_edges` flip) + 8 new fidelity/conformance tests − 1 removed superseded loudness test = **net −1**.
- WS-4 regression set (coordinator, stage_executor, runtime_loop, x542a, x546a, lockdown): 111 passed, 3 lockdown subfailures — exactly the F2/F3/F4 drift rows recorded in the ledger; manifest row green (`6e132f69…7e63e` unchanged; `runtime_classes.py` F1 unchanged).
- 61 pre-existing batch/integration failures remain under M-1 attribution (WS-1 closure disposition), untouched by WS-4 changes.

## 11. Standing controls respected

- Zero grammar, parser, Chord-AST or EffectiveIR changes (Determination §14; WS4-PC-1..4).
- `tests/fixtures/mvp/lockdown_manifest.json` untouched; re-pin remains a separate Authority act.
- WS-1 excluded surfaces untouched (`tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `provider_backed_tools.py`, `admission_security_gate.py`, `providers/registry.py`, provider backend surfaces, `cli/provider_transport.py`, `execution/hub.py`, frozen tool vocabulary, probe distribution sources).
- No second scheduler, governance, admission, provenance or replay pathway; no new trace event kinds.
- System Probe surface unchanged: `system_name`, `greet`, `read_fixture`, `delayed_echo` only (WS4-SP-1..3).
- RC-I11-1 and RC-P4-1 remain OPEN, visible, unaffected.

## 12. Evidence linkage

- Freeze digest chains: `WS4-FREEZE-DIGEST-LEDGER-01.md` (F2/F3/F4).
- Design grounding: `WS4-D2-PARALLEL-EXECUTION-DESIGN-01.md` (§2 loci, §3 deferral, §6 isolation, §7 deadlines), `WS4-D3-JOIN-SEMANTICS-CONTRACT-01.md` (§3 vocabulary, §4 carriage, §6 composition, J.2).
- Strategy parse evidence: `WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json`, `WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md`.
- Conformance families (P4-01..P4-12, STG-01..07): to be recorded in `WS4-D7` upon execution — this record predates probe-conformance evidence and does not claim it.


<!-- ===== END: WS4-LADMIT-IMPLEMENTATION-RECORD-01.md ===== -->


<!-- ===== BEGIN: WS4-FREEZE-DIGEST-LEDGER-01.md ===== -->

# WS4-FREEZE-DIGEST-LEDGER-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Determination:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** LIVE LEDGER — updated as WS-4 implementation touches XM8-pinned surfaces. Re-freeze execution remains a separate Authority act (no manifest edit by the Executor).

---

## 1. Purpose

Record every XM8-pinned file modified by authorised WS-4 implementation, with digest chains (manifest baseline → WS-4 result), the authorising instrument for each change, and the required preservation action. This ledger is the WS-4 input to any future consolidated re-freeze request. It extends the WS-1 freeze-digest ledger discipline (`WS1-FREEZE-DIGEST-LEDGER.md`).

**Manifest integrity:** `tests/fixtures/mvp/lockdown_manifest.json` has NOT been modified by the Executor. Manifest digest remains `6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e` (unchanged from the D2/D3 record).

## 2. Pinned-file digest state (as of 2026-12-13, post L-ADMIT)

| # | File | Manifest digest (baseline) | On-disk digest (2026-12-13) | State | Authorising instrument |
|---|------|---------------------------|------------------------------|-------|------------------------|
| F1 | `chorais/runtime/runtime_classes.py` | `9891005acdb9c1215ee901cdefec62806e0fb52997c4e88227a1ca292c1643bc` | `9891005acdb9c1215ee901cdefec62806e0fb52997c4e88227a1ca292c1643bc` | **UNCHANGED** — no WS-4 drift | — |
| F2 | `chorais/runtime/stage_executor.py` | `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87` | `ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174` | **DRIFTED — WS-4** | L-FANOUT-I (Commission Addendum "Runtime Boundaries": execution coordinators / dispatch) |
| F3 | `chorais/runtime/runtime_loop.py` | `ce81f2a15e8cb68b01a39e4bc916c2ec4eecf26aa4e17587260ba6e59c9e3b01` | `cff69e82c6d85dcfb50a0e90f48dcdd5cbda5cc08ac52afd1ab5a9d1e8cd40e3` | **DRIFTED — WS-4** | L-FANOUT-S (Commission Addendum "Runtime Boundaries": scheduling machinery / execution orchestration) |
| F4 | `chorais/scena/ast.py` | `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` | **DRIFTED — WS-4** (two authorised chains: L-ADMIT then EBC-1B — see §3-F4) | L-ADMIT (`WS4-LADMIT-IMPLEMENTATION-RECORD-01.md`) + EBC-1B (see §3-F4b) |

Pinned chord-side compiler surfaces (`chord/ir/builder.py`, `chord/ir/effective_builder.py`) are **untouched**: zero grammar, parser, AST or EffectiveIR changes (determination §14).

## 3. Per-file change chains

### F2 — `chorais/runtime/stage_executor.py` (L-FANOUT-I)

- **Baseline (manifest):** `7168be3c…605b87`
- **Result:** `ad3d9aee…b84174`
- **Authorised change:** invocation-level (Level-I) parallel block dispatch — parallel-invocation fan-out through the shared coordinator; memory-op refusal in participants; participant context isolation.
- **Associated tests:** `tests/unit/test_ws4_stage_executor_parallel.py`, `tests/unit/test_stage_executor_x542a.py`, `tests/unit/test_stage_executor_memory_x542a_d2.py`.
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act).

### F3 — `chorais/runtime/runtime_loop.py` (L-FANOUT-S)

- **Baseline (manifest):** `ce81f2a1…9c9e3b01`
- **Result:** `cff69e82…cd40e3`
- **Authorised change:** authored-explicit deferral of `> parallel` stages (Level-S fan-out posture detection); deadline extraction (`resolve_join_deadlines`); join-locus flush mechanics; termination guards; merge-path logical-time continuity; Level-S stage-counter accounting. Includes the correction of a double-execution regression introduced mid-implementation (posture-block execute vs ceremony execute) — execution now occurs exactly once at the ceremony locus via the `precomputed_result` mechanism.
- **Associated tests:** `tests/unit/test_ws4_runtime_loop_parallel.py` (14 tests), `tests/unit/test_ws4_parallel_coordinator.py`, `tests/unit/test_runtime_loop_x546a.py`.
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act).

### F4 — `chorais/scena/ast.py` (L-ADMIT)

- **Baseline (manifest):** `503ff170…2ffbc5`
- **Result:** `13eea9e0…39f0807`
- **Authorised change:** closed-vocabulary admission of the realised scheduling-qualifier subset at the Locus B materialisation gate (`from_effective_ir`): the WS-1-era blanket `scena.materialisation.unsupported_scheduling_qualifier` refusal is retired for the admitted set (`parallel_mode`, `parallel_actions`, `wait_for`, `aggregate_mode`, `timeout_ms`, `timeout_mode`, `parallel_strategy`, `deterministic`, and `dependency_edges` via the `wait_for` pathway); qualifier keys are carried into stage config only when authored (qualifier-free stages keep their exact prior config shape). `barrier_stages` remains REJECTED-LOUD under the new token `scena.materialisation.unsupported_barrier_qualifier`. Strategy/timeout values pass through unvalidated at materialisation — the runtime remains the single loud validator (`parse_strategy`, `resolve_join_deadlines`).
- **Associated tests:** `tests/unit/test_ws1_semantic_fidelity_x1a.py` (dated WS-4 admission classes), `tests/unit/test_conformance_dispositions_ws1.py` (dated disposition-flip assertions), plus the full WS-4 conformance families.
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act).

### F4b — `chorais/scena/ast.py` (EBC-1B parallel provider carriage correction; dated addendum, no history rewritten)

- **Chain:** L-ADMIT result `13eea9e0…39f0807` → **current on-disk `e18a93a4…ffa0b331`** (recomputed 2026-12-13, post-conformance).
- **Authorised change:** EBC-1B parallel provider-carriage fix — the Level-I parallel-row materialisation previously dropped the authored `provider_id` on `parallel_invocations` rows, so parallel participants could not bind the probe provider. `from_effective_ir` now preserves `provider_id` on `parallel_invocations` entries (same locus B admission surface as L-ADMIT; no grammar/AST/EffectiveIR change).
- **Evidence:** prior to the fix, Level-I probe compositions failed provider resolution; after it, all 24 `tests/unit/test_ws4_probe_conformance.py` cases execute through the canonical bridge with `plugin_identity: probe@0.1.0` provenance preserved on every participant row.
- **Associated tests:** `tests/unit/test_ws4_probe_conformance.py` (P4-01..P4-12, STG chains), `tests/unit/test_ws4_stage_executor_parallel.py`, full unit suite (§4).
- **Required freeze action:** re-pin row in the future consolidated XM8 re-freeze request (Authority act), recorded as a separate attributable chain from L-ADMIT.

## 4. Regression baseline

- Full unit suite post L-ADMIT (2026-12-13): **10,082 passed, 12 skipped, zero failures** (216s). Count delta vs the pre-L-ADMIT baseline (10,083) is fully attributed: −9 parametrised REJECTED-LOUD token items (8 qualifier flips + `dependency_edges` flip) + 8 new fidelity/conformance tests − 1 removed superseded loudness test = net −1.
- Full unit suite post conformance-evidence phase (2026-12-13, dated addendum): **10,106 passed, 12 skipped, zero failures** (238s). Delta vs the post-L-ADMIT figure above (10,082) = **+24**, fully attributed to `tests/unit/test_ws4_probe_conformance.py` (8 in-process STG-01..04 strategy-carriage tests + 16 child-process P4-matrix tests). No other test file changed count; no fixture rewritten; no test weakened or removed. See WS4-D8-REGRESSION-ASSESSMENT-01.
- XM8 lockdown: 3 subfailures, all accounted — F2, F3, F4 drift. Manifest digest row green.
- 61 pre-existing batch/integration failures remain under M-1 attribution (WS-1 closure disposition); not affected by WS-4 changes to date.

## 5. Dispositions updated (conformance register)

`chord/conformance/dispositions.py` (unpinned, WS-1-established register) updated under the same authority as F4:

| Construct | WS-1 fate | WS-4 fate |
|---|---|---|
| `stage_ir.parallel_mode` | REJECTED-LOUD | CONSUMED (`execution_parallel` carriage) |
| `stage_ir.parallel_actions` | REJECTED-LOUD | CONSUMED (`parallel_invocations` carriage) |
| `stage_ir.wait_for` | REJECTED-LOUD | CONSUMED (join-locus / NAMED carriage) |
| `stage_ir.aggregate_mode` | REJECTED-LOUD | CONSUMED (aggregate join carriage) |
| `stage_ir.timeout_ms` | REJECTED-LOUD | CONSUMED (pass-through; runtime validates) |
| `stage_ir.timeout_mode` | REJECTED-LOUD | CONSUMED (pass-through; runtime validates) |
| `stage_ir.parallel_strategy` | REJECTED-LOUD | CONSUMED (pass-through; `parse_strategy` validates) |
| `stage_ir.deterministic` | REJECTED-LOUD | CONSUMED (deterministic join evidence) |
| `stage_ir.dependency_edges` | REJECTED-LOUD | CONSUMED (wait_for pathway; barrier edges remain loud) |
| `stage_ir.barrier_stages` | REJECTED-LOUD | **REJECTED-LOUD** (token `scena.materialisation.unsupported_barrier_qualifier`) |
| `stage_ir.with_blocks` | REJECTED-LOUD | **REJECTED-LOUD** (unchanged) |

## 6. Standing controls

- The Executor SHALL NOT edit `tests/fixtures/mvp/lockdown_manifest.json`; re-pinning is a separate Authority act.
- No historical evidence rewritten: the WS-1-era loud refusal is recorded as superseded by this ledger and the L-ADMIT record, not erased (retired token documented above).
- RC-I11-1 and RC-P4-1 remain OPEN, visible, and unaffected.


<!-- ===== END: WS4-FREEZE-DIGEST-LEDGER-01.md ===== -->

---

# WS4-CORRECTIVE-PHASE-RECORD (2026-12-13, Addenda WS4-B/C/D)

**Instruments executed:** Addendum WS4-B (RC-WS4-2 zero-deferral wait correction) · Addendum WS4-C (RC-WS4-3 partial/freeze timeout consumption) · Addendum WS4-D (combined acceptance and preservation gate). Permitted surfaces only: `chorais/runtime/parallel_coordinator.py`, `chorais/runtime/runtime_loop.py` (ledger chain F3c). **Zero grammar, parser, AST or EffectiveIR modification.** `scena/ast.py` and `stage_executor.py` digests unchanged; lockdown manifest untouched and re-verified.

**Result:** 130/130 combined WS-4 conformance; 10,136 passed / 12 skipped / 0 failed full unit suite. Two real latent defects found and fixed (flush-locus `StrategyError` handler crashes; drain-pass evidence loss). RC-WS4-2 and RC-WS4-3 recommended RESOLVED (closure reserved to Authority). Combined corrective recommendation: **PASS WITH RESIDUAL CONCERNS**.

**Corrective-phase files (authoritative sources in this directory):**

| File | Content |
|---|---|
| `WS4-CD1-RC-WS4-2-IMPLEMENTATION-EVIDENCE-REPORT-01.md` | Wait-semantics correction + W2 evidence (CD1) |
| `WS4-CD2-RC-WS4-3-IMPLEMENTATION-EVIDENCE-REPORT-01.md` | Timeout-mode consumption + T3 evidence (CD2) |
| `WS4-CD3-COMBINED-ACCEPTANCE-TEST-MATRIX-01.md` | Combined mandatory matrix + full suite (CD3) |
| `WS4-CD4-CHORD-TO-RUNTIME-TRACEABILITY-UPDATE-01.md` | Corrective chain records + CONSUMED/REJECTED-LOUD/DEFERRED-AUTHORISED disposition (CD4) |
| `WS4-CD5-REGRESSION-FREEZE-RECONCILIATION-01.md` | Regression + freeze reconciliation (CD5) |
| `WS4-CD6-RESIDUAL-CONCERN-REGISTER-UPDATE-01.md` | Register deltas + new grammar-gap finding (CD6) |
| `WS4-CD7-AUTHORITY-CLOSURE-RECOMMENDATION-01.md` | Combined recommendation + closure-readiness (CD7) |
| `WS4-D7-XM8-REFREEZE-PREPARATION-01.md` | Consolidated XM8 re-freeze preparation (disposition §11 D7; no manifest modification) |

**Dated addenda recorded on existing deliverables:** freeze ledger §7 (digest chains incl. F3c, regression baseline §7.4); D11 Addendum 3 (corrective status flips; Level-S timeout grammar gap; entry-stage lexicographic-min rule; latent crash-site finding); D12 addendum (strategy rows re-verified; STG-05..07 evidence); D5 addendum (partial/freeze consumption); D7 addendum (W2/T3 families); D8 addendum (post-corrective regression).

**New findings routed:** Level-S timeout authoring gap → language-evolution destination alongside RC-WS4-1 (no WS4-PC-6 request; no grammar change implemented). Entry-stage lexicographic-min tie-break recorded as a runtime rule. All thirteen standing pauses, the R-17-6 ledger and RC-I11-1/RC-P4-1 ECOS-J routing preserved untouched. WS-4 remains open; WS-5 not opened; XM8 re-freeze remains a separate Authority act.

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

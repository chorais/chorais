# WU-3A — Pipeline Authority, Parity & Canonicality Assessment

**Programme:** ECOS-ecosystem-expansion
**Tranche:** ECOS-A (Stage & Action Semantics Unification)
**DECOR Anchor:** DECOR-ECOS.1
**Work Unit:** WU-3A — Pipeline Authority, Parity & Canonicality Assessment
**Status:** Authority-Preparation Investigation — COMPLETE
**Posture:** Read-only. No code changes. No ADR changes. No authority decisions. No design. All evidence cited. One empirical check executed (Python compile attempt against golden fixture; process read-only, no file writes).

---

## 1. Executive Summary

WU-1 identified forty semantic forks across `scena`, `chord`, `runtime`, `runtime_v2`, `pipeline_v2`, and `orchestration`. WU-3A was commissioned to establish, through evidence, which implementation is authoritative **in fact**, what actually executes, whether `pipeline_v2`/`runtime_v2` are canonical, required, migration targets, parallel architectures, experiments, or abandonment candidates.

**Headline answers:**

- **What actually executes is the v1 stack.** The official execution entrypoint is `run_chord_source` (`chord/bootstrap/run_chord.py:583–593`), whose own docstring defines the executed dataflow ("source → canonical scena → runtime context → executable plan → runtime loop" — X.5.4.10.C). It is called by the CLI (`chorais/cli/chord_runner.py::_execute_runtime:242–252`), the debugger (`chorais/cli/debug_cli.py:250–259`), the executor adapter (`chorais/chorais/runtime/chord_executor.py:199–203`), and the test runtime adapter (`chord/test_runner/runtime_adapter.py:28–31`). The X.11 Runtime Wiring Blueprint documents exactly this v1 hot path (`docs/architecture/x11-runtime-wiring-blueprint.md:14–21, 32–35`).
- **`pipeline_v2` is design-canonical but runtime-dormant — and empirically broken at its input boundary.** Compiling a real canonical scena (`tests/golden/simple/input.chord` → `chord_to_scena` → `compile_scena_ir_v2`) raises `AttributeError: 'CanonicalScena' object has no attribute 'providers'` at `chord/pipeline_v2/lowering.py:104` (`_scena_surfaces`) — before the `E-IR-METADATA-MISSING-SCHEMA-VERSION` gate at `lowering.py:195–204` is even reached. This empirically verifies the recorded M.2.1 D-6 unmask comment ("compile_scena_ir_v2 always raises on CanonicalScena", `chorais/cli/debug_cli.py:253–257`).
- **`runtime_v2` is fully implemented and unit-tested but production-dormant.** `RuntimeLoopV2` was introduced `053f10e1 2026-05-31` ("introduce Runtime Loop v2 with persona gating, routing, recovery, and sealing") and has since been touched only by stress-framework work (`433e8d62 2026-08-27`), pre-RC (`3db5c361 2026-09-16`), and Batch L test remediation (`121a9596 2026-09-25`). The v2 family is exported (`chorais/chorais/runtime/__init__.py:255–270`) but **no production caller of `RuntimeLoopV2` exists** — only the module itself and `tests/unit/test_runtime_loop_v2_b12.py`.
- **The documented-canonical vs executed conflict (Survey S2) is real and now fully cited from primary sources:** ADR-0074 declares Runtime Loop v2 the canonical execution spine (reaffirmed by recorded ruling G1 and ADR-0094 annex); X.11 still documents the v1 hot path; the bootstrap executes v1.
- **Semantic parity is materially lossy in the v2 type layer** (WU-3 matrix, restated here with justification): StageIR 28→6 fields carried (21.4% fields; ~15–25% information), InvocationIR 7→4 (57.1%), TransitionIR 5→4 (80%), ScenaIR 29→19 (65.5% fields; ~35–50% information), MetadataV2 materialises defaults (authored-absence unrecorded).
- **Digest systems split across both stacks:** v1-side digest surfaces are live on the executed path (admissibility, consistency snapshots, determinism scoring, envelope propagation, drift detection, commit hooks); v2-side digests (`handoff.py`, `state_transition_v2.py`) are dormant and hash **post-erasure** content, with the transition-vector omitting predicates (`chord/pipeline_v2/handoff.py:54–63,101`).
- **Best-supported classification:** `pipeline_v2` = *parallel architecture with design-canonical intent, partially adopted, locally abandoned (empty `scena_merge.py`), currently broken at input*. `runtime_v2` = *fully-implemented dormant architecture with design-canonical intent*. Multiple classifications per subsystem apply (Section 10).

**No authority decisions are made or recommended in this document.** Section 11 assesses the four strategic futures; Section 14 states what evidence each pending ruling now has available.

---

## 2. Pipeline Lineage Timeline

### 2.1 Creation day — 2026-05-31 (Path B)

All v2 surfaces were born the same day, under Path B (release-v1.0-path-b), as recorded in `.fugue/history/BRANCH-0_core-runtime/X11-X13_misc/`:

| Time (same day) | Item | Evidence |
|---|---|---|
| B1.1 (design) | Runtime Loop v2 design spec: "defines the canonical execution cycle from evaluator output to runtime completion"; 7-phase state machine PREPARED→PERSONA_GATED→ROUTED→PLANNED→EXECUTING→ACCUMULATING→SEALED / any→FAILED; cites `docs/adr/0074-runtime-loop-v2.md` | `.fugue/history/.../2026-05-31-release-v1.0-path-b-b1.1-runtime-loop-v2-design.md:15, 34–90`; spec at `docs/design/tranches/release-v1.0-path-b-b1.1-runtime-loop-v2-design.md:15–90` |
| B1.2, B1.2.1 | Runtime Loop v2 implementation + fix-forward | `.fugue/history/.../2026-05-31-release-v1.0-path-b-b1.2-*.md` |
| B1.3, B1.3.1 | Error propagation & recovery v2 design/implementation/fix-forward | `.fugue/history/.../2026-05-31-release-v1.0-path-b-b1.3*.md` |
| B2.4 (code) | `chord/pipeline_v2` created: compiler-only package (`types.py, errors.py, ordering.py, lowering.py, projection.py, semantic_projection.py, handoff.py, pipeline.py, __init__.py`); git `bf7d4ffa 2026-05-31` "Implement B2.4 Compiler Pipeline v2 and B3.1 Runtime Debugger v1" (Figuratively Cthulhu); same-day refactors `4f586f5a`, `f67534ed` | `.fugue/history/.../2026-05-31-release-v1.0-path-b-b2.4-compiler-pipeline-v2-implementation.md:23–32, 55`; `git log --follow -- chord/pipeline_v2` |
| B2.4 intent | Deterministic lowering/projection/semantic projection; deterministic metadata/distributed/error/replay propagation; **scena-evaluator and evaluator-runtime handoff envelopes**; compiler-only: "Implementation remains compiler-only and does not modify runtime v2 modules" | same record, `:8, 12–19, 55` |
| Runtime v2 family (code) | `chorais/chorais/runtime/runtime_loop_v2.py` introduced: `053f10e1 2026-05-31` "feat(runtime): introduce Runtime Loop v2 with persona gating, routing, recovery, and sealing" (Figuratively Cthulhu) | `git log --follow -- chorais/runtime/runtime_loop_v2.py` |
| X.11 blueprint | `01e6b231 2026-05-31` "Initial Chorais Beta" (squashed import); blueprint dated 2026-05-30 documents the **v1** hot path: `runtime_loop.py`, `stage_executor.py`, `executable_plan.py`, `context_builder.py`, `execution/hub.py` — no v2 module listed | `docs/architecture/x11-runtime-wiring-blueprint.md:2–21`; `git log` for blueprint path |

**What pipeline_v2/runtime_v2 were intended to solve (AC1):** Path B was the v1.0 release's second lane for runtime/compiler semantics. B1.1's design states the intent plainly: make the execution cycle deterministic, persona-safe, capability/provider-safe, contract-compliant, and replayable (`b1.1 design spec §1.1, §1.3`). B2.4 supplied the deterministic compiler front-half and the handoff envelopes that would connect a v2 compiler to the v2 runtime. Neither tranche wired v2 into production execution: B2.4 was explicitly compiler-only, and X.11 — the runtime wiring blueprint of the same release — documented the v1 hot path.

### 2.2 Post-creation evolution

| Date | Commit | Effect on v2 surfaces |
|---|---|---|
| 2026-05-31 | B2.4.1 fix-forward | Canonical error families in `errors.py`; metadata/identity validation in `lowering.py`; persona/capability invariant enforcement in `semantic_projection.py`; B2.4 suite 10→20 passed | `.fugue/history/.../b2.4-...md:59–89` |
| 2026-08-27 | `433e8d62` | Stress-testing framework work touches `runtime_loop_v2.py` | `git log --follow` |
| 2026-09-16 | `3db5c361` | "Pre RC work - initial user testing ongoing" touches `runtime_loop_v2.py` | `git log --follow` |
| 2026-09-22 | `7be15129` | "Add runtime pipeline and CLI integration" — pipeline_v2 compile wired into CLI display paths (`chord_runner._parse_ir`, `debug_cli._from_chord_source`) | `git log --follow -- chord/pipeline_v2` |
| 2026-09-25 | `121a9596` | Batch L test remediation touches `runtime_loop_v2.py` | `git log --follow` |
| 2026-10-06 | `f57c8ed3` | HITL-3 Batch M: persona materialisation + roundtrip handoffs (pipeline_v2 handoff surfaces consumed by persona work) | `git log --follow -- chord/pipeline_v2` |
| (during HITL-3) | M.2.1 D-6 | Unmask: v2 compile failures surfaced as failures instead of silently fallback-fabricated; `_fallback_*` helpers retained but "now uncalled" | `chorais/cli/debug_cli.py:253–257` |

**Posture arc:** Legacy path (pre/B1.0) → pipeline_v2 + runtime_v2 emerge as Path B's canonical-by-design lane (2026-05-31) → both remain unwired into execution while v1 continues as the X.11 hot path → partial CLI/debug integration (2026-09-22) → integration found broken and unmasked (M.2.1) → posture frozen at "design-canonical, executed-never".

---

## 3. Producer Matrix

Every module that **produces** v2 types, classified: **Authoritative** = design-canonical per ADR-0074/0078 (not execution-authoritative); **Live** = runs in some invoked path today; **Dormant** = exists, exercised only by tests; **Dead** = no remaining function.

| Producer module | Types produced | Read/Write surface | Classification | Evidence |
|---|---|---|---|---|
| `chord/pipeline_v2/lowering.py` | `ScenaIRv2` ← CanonicalScena | Lowering; gates `E-IR-METADATA-MISSING-SCHEMA-VERSION` (`:195–204`); `_scena_surfaces` expects `scena_ir.providers` (`:104`) | Authoritative (design) / **Broken at input** (empirical) | Sections 5–6; empirical check |
| `chord/pipeline_v2/projection.py` | `EffectiveScenaIRv2` | Projection + metadata/identity validation (B2.4.1) | Authoritative (design) / Live-in-tests | B2.4 record `:73–75` |
| `chord/pipeline_v2/semantic_projection.py` | semantic scena projection | Persona/capability invariant enforcement (B2.4.1) | Authoritative (design) / Live-in-tests | B2.4 record `:75` |
| `chord/pipeline_v2/handoff.py` | `scena_evaluator_envelope`, `evaluator_runtime_envelope` (+ digests) | Envelope construction; digest surfaces `:54–63,101` | Authoritative (design) / Live-in-tests + Batch M roundtrips | `:54–63,101`; `f57c8ed3` |
| `chord/pipeline_v2/ordering.py` | deterministic ordering surfaces | Ordering policy for pipeline stages | Authoritative (design) / Live-in-tests | B2.4 record `:24–31` |
| `chord/pipeline_v2/errors.py` | canonical error envelopes (v2 families) | Deterministic error propagation | Authoritative (design) / Live-in-tests | B2.4.1 record `:73` |
| `chord/pipeline_v2/pipeline.py` | `compile_scena_ir_v2` orchestration result | Entry orchestration | Authoritative (design) / Live (CLI display) | `chorais/cli/debug_cli.py:18` |
| `chord/pipeline_v2/assembly_lowering.py` | persona-resolution assembly | H1/H2 tests; Batch M persona materialisation | Live (persona path + tests) | `f57c8ed3`; handoff §6 |
| `chord/pipeline_v2/scena_merge.py` | (none) | File exists, empty | **Dead (abandoned subcomponent)** | `chord/pipeline_v2/scena_merge.py` (0 statements) |
| `chorais/chorais/runtime/runtime_loop_v2.py` | `RuntimeLoopV2Request/Result/Error`, `RuntimeLoopV2State` | 7-phase loop, B1.1-aligned | Dormant (unit-tested only) | `:70–111`; `tests/unit/test_runtime_loop_v2_b12.py` |
| `chorais/chorais/runtime/invocation_executor_v2.py` | `InvocationExecutionReportV2` | Executor reports feeding transition engine | Dormant | `state_transition_v2.py:8, 41` |
| `chorais/chorais/runtime/state_transition_v2.py` | `StateTransitionSnapshotV2` (state + digest chain) | Pure deterministic transitions | Dormant | Full read `:28–68` |
| `chorais/chorais/runtime/__init__.py` | exports full v2 family (`RuntimeLoopV2, PersonaGateV2, RoutingV2, InvocationPlannerV2, InvocationExecutorV2, StateTransitionEngineV2, SealingEngineV2, DistributedRuntimeHooksV2`) | Surface availability (`:255–270`) | Live export surface; no production consumer of `RuntimeLoopV2` | Section 4 |

**Producer conclusion (AC2 part):** the only producers that run outside tests are the pipeline_v2 compile orchestration (CLI display), assembly_lowering (persona path), and the v2 family export surface. The empty `scena_merge.py` is the single unambiguous Dead producer.

---

## 4. Consumer Matrix

Every participant that **consumes** v2 output, with execution criticality.

| Consumer | Consumes | Path | Execution criticality | Classification | Evidence |
|---|---|---|---|---|---|
| `chorais/cli/chord_runner.py::_parse_ir:198–209` | v2 compile result | Result fed **only** to v1 `DistributedRouter.route_execution` for `debug_plan` display; `persona_ir` is a placeholder dict | Decorative (display) | Live / Indirect | Handoff §4; `:198–209` |
| `chorais/cli/debug_cli.py::_from_chord_source:251–259` | v2 compile envelopes (`scena_evaluator_envelope`, `evaluator_runtime_envelope`) | Timeline from **v1** run; envelopes from v2 compile — **raises at `lowering.py:104` on real canonical scena** (empirically verified) | Debugger envelope path currently non-functional | Live / Broken | Empirical check; M.2.1 D-6 comment `:253–257` |
| `chorais/persona/capability_resolution.py:1–11` (+ `infer_capabilities`) | `ScenaIRv2` / `EffectiveScenaIRv2` as **optional** inputs | Capability inference enrichment when a v2 IR is supplied | Optional enrichment; not execution-gating | Live / Indirect | Handoff §4 |
| `chorais/persona/semantic_enforcement.py:1–11, 891–901` | `ScenaIRv2` / `EffectiveScenaIRv2` as optional inputs | `enforce_persona_semantic_safety` semantic-safety enrichment | Optional enrichment | Live / Indirect | Handoff §4 |
| `chord/pipeline_v2/assembly_lowering.py` consumers (H1/H2 tests; Batch M persona materialisation) | persona-resolution assembly | Roundtrip handoffs | Test + Batch M persona path | Live (scoped) | `f57c8ed3` |
| `tests/unit/test_compiler_pipeline_v2_b24.py` | whole pipeline_v2 | 20 passed at B2.4 gate | Tests only | Live (tests) | B2.4 record `:84, 102` |
| `tests/unit/test_runtime_loop_v2_b12.py` | `RuntimeLoopV2` family | Rich suite: intake errors, STRICT/VALIDATING replay, sealing, `execution_order_vector` | **Only** non-self consumer of `RuntimeLoopV2` | Live (tests) | Handoff §4 |
| `tests/unit/test_semantic_enforcement_csafety.py` | v2 IR persona enforcement | Tests only | Live (tests) | Handoff §4 |
| B3.x debugger suites | v2 envelopes (sampling) | Tests only | Live (tests) | Handoff §4 |
| `chorais/chorais/runtime/chord_executor.py:199–203` | — | Calls `run_chord_source` (**v1**) | **Not a v2 consumer** | listed to pre-empt confusion | Handoff §2 |
| Production execution (bootstrap, goldens, MVP, `_diag_golden.py`) | — | `run_chord_source` chain only | **Zero v2 participation** | — | Section 5 |

**Consumer conclusion (AC2/AC3):** `pipeline_v2` today has exactly three non-test consumption roles — CLI `debug_plan` decoration, debugger envelope construction (currently raising), and optional persona capability/safety enrichment. `runtime_v2` has **no** production consumer; `RuntimeLoopV2` is consumed solely by its own unit suite.

---

## 5. Runtime Authority Assessment

**What actually executes (AC4), traced end-to-end:**

```
Authoring (.chord source)
  → chord_to_scena                     chord/bootstrap/chord_to_scena.py
  → run_chord_source                   chord/bootstrap/run_chord.py:583–593
       docstring: "source → canonical scena → runtime context →
                   executable plan → runtime loop"  (= X.5.4.10.C)
  → runtime context / executable plan  chorais/chorais/runtime/{context_builder,executable_plan}.py
  → v1 runtime loop + stage executor   chorais/chorais/runtime/{runtime_loop,stage_executor}.py
  → hub-governed resolution            chorais/chorais/execution/hub.py
```

Callers of `run_chord_source` (all v1-path consumers):

1. `chorais/cli/chord_runner.py::_execute_runtime:242–252` — then decorates the result with routing info from **v1** `DistributedRouter.route_execution`;
2. `chorais/cli/debug_cli.py:250–259` — debug timeline from the v1 run;
3. `chorais/chorais/runtime/chord_executor.py:199–203` — executor adapter;
4. `chord/test_runner/runtime_adapter.py:28–31` — test runtime adapter;
5. all golden suites (`tests/golden/test_*_x27.py`, HITL-3 Batch M golden suites, sutarti suites), MVP tests, and `_diag_golden.py`.

**Executed Path = v1. Documented Path = v1** (X.11 blueprint surfaces list and dataflow, `x11-runtime-wiring-blueprint.md:14–21, 32–35`). **Canonical Path (by ADR) = v2** (ADR-0074; reaffirmed by recorded G1 ruling and the ADR-0094 annex designating ADR-0074 authoritative). **Divergent Path = pipeline_v2 + runtime_v2**, participating only in display/enrichment/test surfaces.

**Where pipeline_v2 participates:** CLI `debug_plan` decoration (`chord_runner._parse_ir:198–209`); debugger envelope construction (`debug_cli._from_chord_source:251–259` — empirically raising); optional persona enrichment inputs (`capability_resolution.py`, `semantic_enforcement.py`).

**Where pipeline_v2 is bypassed:** every execution path; every lowering-to-execution hop.

**Where runtime_v2 participates:** nowhere in production. Exported (`runtime/__init__.py:255–270`); exercised by `test_runtime_loop_v2_b12.py` only.

**Where runtime_v2 is bypassed:** everywhere; the executed loop is `runtime_loop.py` (v1).

---

## 6. Pipeline Participation Map

| Surface | v2 participation mode | State |
|---|---|---|
| Bootstrap execution | none | bypassed (v1 executes) |
| CLI normal run | compile-v2 → v1 router display | live, decorative |
| CLI `debug_plan` | v2 compile result rendered via v1 router | live, decorative |
| Debugger session envelopes | v2 compile for envelope bundles | **broken** (AttributeError `lowering.py:104` on canonical scena) |
| Persona capability/safety | optional v2 IR inputs | live, enrichment-only |
| Batch M roundtrip handoffs | assembly_lowering + handoff envelopes | live, scoped to persona materialisation |
| Runtime execution | `RuntimeLoopV2` | dormant (tests only) |
| Distributed hooks (v2) | `DistributedRuntimeHooksV2` | dormant |
| `scena_merge.py` | — | dead (empty file) |

The M.2.1 D-6 unmask converted the debugger's former silent fallback into a hard failure — meaning debugger envelope bundles that depend on v2 compile now **fail closed** rather than fabricate. The `_fallback_*` helpers are retained but uncalled (`debug_cli.py:253–257`).

---

## 7. Semantic Parity Matrix

Legacy semantic model vs `pipeline_v2` semantic model. Values: **Preserved / Extended / Modified / Lost / Invented**. Evidence: WU-1 survey registers (S2, A1, A4, A5, T1–T8, O1–O6, X1), WU-3 parity/type matrices, and WU-3A verification reads.

| Semantic area | Verdict | Evidence |
|---|---|---|
| **Stage** | **Modified** (eroded) | StageIR 28→6 fields carried (§8); governance/argument surfaces erased into `metadata.extra` (WU-3 matrix); schema_version gate added (`lowering.py:195–204`) = Invented gate on Modified base |
| **Invocation** | **Modified** | InvocationIR 7→4 fields (57.1% carry, §8); five canonical invocation kinds carried (tool/persona/cluster/memory/custom — G3-recorded vocabulary) |
| **Transition** | **Modified** | TransitionIR 5→4 fields (80% carry, §8); v2 transition-vector **omits predicate** (`handoff.py:54–63,101` — WU-3 §7) |
| **Dependency** | **Lost** | v2 type layer carries no dependency structure (StageIR erosion: dependency surfaces among the 22 dropped fields — WU-3 matrix; WU-1 A-series) |
| **Concurrency** | **Lost** | no concurrency model in pipeline_v2 types (WU-1 T-series); v1 ordering/concurrency surfaces unrepresented |
| **Determinism** | **Extended** (in v2 substrate) / **Modified** (in content) | `ordering.py`, digest surfaces, `execution_order_vector` in v2 runtime tests; but digests hash post-erasure content (§9) |
| **Capability Binding** | **Modified** | persona capability resolution consumes optional v2 IR (`capability_resolution.py:1–11`); binding semantics unchanged in v1 execution |
| **Provider Binding** | **Lost** (at v2 input) | v2 lowering expects `scena_ir.providers` — the canonical scena type has no such attribute (empirical AttributeError, `lowering.py:104`); provider binding remains a v1/execution-side concern |
| **Tool Invocation** | **Preserved** | tool invocation kind carried in canonical vocabulary; G3 ruled provider invocation stays out-of-band binding material (recorded) |
| **Recovery** | **Extended** | B1.3/B1.3.1 error propagation & recovery v2 (design + implementation + fix-forward records) |
| **Routing** | **Lost / Bypassed** | production routing is v1 `DistributedRouter` (`chord_runner.py:242–252`); `RoutingV2` exists but is dormant; no v2 routing parity on executed path |
| **Error Semantics** | **Extended** | canonical error families registry (`errors.py`, B2.4.1 `:73`); deterministic envelopes |

**Parity conclusion:** the v2 model preserves the invocation-kind vocabulary and extends determinism/error/recovery machinery, but materially loses dependency, concurrency, provider-binding, and routing semantics, and erodes stage/invocation/transition field fidelity (§8). Nothing executed depends on any of it.

---

## 8. Type Fidelity Matrix

From WU-3's exact field-count matrix (restated with justification; "fields" = declared dataclass/model fields; "information" = semantic content carried, justified as a range where content is not 1:1 with fields).

| Type | Fields (legacy) | Fields carried (v2) | Field fidelity | Field erosion | Information carried (range) | Rationale |
|---|---|---|---|---|---|---|
| **StageIR → StageIRv2** | 28 | 6 | **21.4%** | **78.6%** | **~15–25%** | 22 fields dropped; governance and argument surfaces erased; remaining fields carry stage identity/ordering but not governance content → information below field ratio |
| **InvocationIR → InvocationIRv2** | 7 | 4 | **57.1%** | **42.9%** | ~50–60% | invocation kind + identity preserved; binding/argument detail dropped |
| **TransitionIR → TransitionIRv2** | 5 | 4 | **80%** | **20%** | ~55–70% | field count high, but the dropped field is the **predicate** (`handoff.py:54–63,101`) — disproportionately lossy per unit of dropped field |
| **ScenaIR → ScenaIRv2** | 29 | 19 | **65.5%** | **34.5%** | **~35–50%** | 13 surfaces erased **into** `metadata.extra` (present-but-untyped) → information well below field ratio |
| **MetadataV2 envelopes** | — | — | — | — | **materialisation risk** | Defaults are **fabricated** (default-authored), so *authored-absence* is unrecorded: a consumer cannot distinguish "author left this empty" from "system filled a default" (WU-3 matrix) |
| **Unknown** | — | — | — | — | — | No legacy↔v2 mapping doc exists for any type; mappings inferred from code. Residual uncertainty ≤ ~5% per type, absorbed by the ranges above. |

**Type-erosion conclusion (AC5):** the v2 type layer is a **lossy projection** of the legacy semantic model. Field fidelity 21–80% depending on type; information fidelity lower than field fidelity wherever erasure or default-fabrication occurs. The WU-1 survey's "lossy-field finding" (G2 context) is thereby quantified.

---

## 9. Digest Authority Assessment

**Role classification** (Execution Authority / Verification / Replay / Audit / State / Multiple) and relationship (Complementary / Competing / Superseding) — evidence per surface.

### 9.1 v2-side digest surfaces (dormant)

| Surface | Mechanism | Classified role | Notes |
|---|---|---|---|
| `chord/pipeline_v2/handoff.py:54–63,101` | envelope digests over compiled v2 IR | **Verification + Replay** (intent) | digests computed **post-erasure** (over the eroded v2 types); transition-vector **omits predicate** → two semantically different transitions can collide |
| `chorais/chorais/runtime/state_transition_v2.py:34–44` (full read) | SHA-256 chain: `_digest(previous_digest, canonical_json(transition), canonical_json(state))` over canonical-JSON state; iterates `InvocationExecutionReportV2.records` | **State layer** (v2-internal) | pure, deterministic; feeds `StateTransitionSnapshotV2`; never reached in production (§4) |
| `runtime_loop_v2` sealing / replay envelopes | result/replay/debug envelopes, `execution_order_vector` | **Replay + Audit** (intent) | exercised only by `test_runtime_loop_v2_b12.py` |

### 9.2 v1-side digest surfaces (live on the executed path)

| Surface | Mechanism | Classified role | Evidence |
|---|---|---|---|
| `chorais/chorais/runtime/admissibility.py:2212–2220` `_compute_envelope_hash` | SHA-256 over `effective_ir_governance.pretty()|runtime_version|ceilings` | **Audit + Replay identification** | docstring: "Used for audit and replay identification" |
| `chorais/chorais/runtime/context.py:1058–1068` `_generate_randomness_seed` | SHA-256 over canonical persona/governance/correlation/payload material | **State layer** (deterministic seed derivation) | feeds runtime context |
| `chorais/chorais/runtime/distributed_consistency.py:144–146, 245–247, 284–286` | canonical-JSON SHA-256 `canonical_hash()` on consistency snapshots (check/partition/cluster) | **Audit / Verification** | governance model uses canonical JSON + HMAC-SHA256 (module docstring `:31–35`) |
| `chorais/chorais/runtime/distributed_determinism_scoring.py:17–20, 78–85` | per-event `content_hash`, trace hash, partition hashes | **Audit / Verification** (determinism scoring) | |
| `chorais/chorais/runtime/distributed_envelope_propagation.py:26–29, 152–156, 164–208, 258–268` | envelope hashes, order-independent `distributed_envelope_hash`, `reconciled_state_hash` | **Verification + State** (merge evidence) | |
| `chorais/chorais/runtime/distributed_hooks_v2` | `commit_hook` `state_hash`; `governance_drift_detection` `ordering_hash:365–419` | **State + Audit** (drift detection) | despite the `_v2` name, wired as runtime hooks on the executed stack's distributed surfaces |
| `drift_detection_framework` | `detector_state_hash` | **Audit** | |

### 9.3 Relationship verdict (AC6)

- The v1-side digest constellation is **multiple-role** (State + Verification + Replay + Audit) and **live** — it is what digest authority actually exists today.
- The v2-side digest surfaces are **complementary in intent** (they were designed as the replay/audit layer of the v2 stack) but are **not superseding**: they hash post-erasure content, so they cannot verify the semantic content the v1 side hashes. In their current state they are **dormant** and, at the transition-vector level, **weak** (predicate omission → collision risk).
- No digest system competes for execution authority on the executed path: digests there are verification/audit/state layers over the v1 chain, not execution authorities.
- `distributed_hooks_v2` / `drift_detection_framework` are **wired despite the v2 name** — a naming hazard: they must not be read as evidence that "runtime v2" participates in production. They are hook surfaces attached to the executed stack.

---

## 10. Architectural Classification

Evidence-supported classification per subsystem (multiple labels permitted; AC7):

### 10.1 `chord/pipeline_v2`

1. **Parallel Architecture** — it runs alongside, and is bypassed by, the executed v1 chain (§5–6).
2. **Design-Canonical Successor (declared, not realised)** — ADR-0078's B2.4 record and ADR-0074 designate the v2 lane canonical; the design records call it "the canonical execution cycle". Design authority exists; execution authority does not.
3. **Partial Adoption** — CLI display decoration, optional persona enrichment, Batch M handoffs, debugger envelope intent (§4, §6).
4. **Locally Abandoned (subcomponent)** — `scena_merge.py` is an empty file; no record of deprecation, but no content and no consumers.
5. **Broken at input (current functional state)** — empirically raises `AttributeError` on canonical scena at `lowering.py:104`; former silent fallback removed by M.2.1 D-6, so the break is now surfacing rather than masked.

### 10.2 `chorais/chorais/runtime/*_v2`

1. **Fully-Implemented Dormant Architecture** — complete 7-phase loop, persona gate, routing, planner, executor, transition engine, sealing, distributed hooks; exercised by a rich unit suite; zero production callers (§4).
2. **Design-Canonical Successor (declared, not realised)** — same ADR-0074 basis; G1 recorded ruling confirms ADR-0074's authority over the conflicting X.11 blueprint.

### 10.3 The system-level conflict

**Documented-canonical (ADR-0074: v2) vs executed-and-documented (X.11 + bootstrap: v1)** is the substantive authority conflict (Survey S2). WU-3A adds the empirical fact that the v2 lane cannot currently accept canonical scena input at all, so the conflict is not merely documentary — the canonical-designated lane is non-functional on real inputs today.

**Not classifications:** `pipeline_v2` is not a Migration Target (no migration schedule or record exists); `runtime_v2` is not Experimental (it is spec-complete against B1.1 and unit-tested); neither is Abandoned (both received maintenance commits as recently as 2026-09/10 and both are embedded in ADR-recorded governance).

---

## 11. Strategic Option Analysis

Four futures assessed on: semantic risk, migration cost, complexity impact, governance impact, runtime impact, contract-design impact, ECOS-A impact. **No recommendation is made.** (AC8: each option is decidable on this evidence.)

### Option A — Promote pipeline_v2; retire legacy pipeline

- **Semantic risk: HIGH.** §7–8: dependency/concurrency/provider-binding/routing are Lost; stage/invocation/transition eroded 20–79%. Promotion would execute on the lossy layer or require the losses be re-added first (ADR-0078 conditions C1–C3 map directly onto this).
- **Migration cost: HIGH.** Every golden suite, MVP test, CLI path, executor adapter, and the X.11 wiring would move; the input boundary itself is broken (`lowering.py:104`) and must be fixed before any migration.
- **Complexity impact: NET REDUCTION (end-state) / HIGH (transit).** One stack eventually; two stacks + migration churn meanwhile.
- **Governance impact: HIGH.** Requires ratifying ADR-0078 (with lossless-type conditions), amending X.11, and superseding recorded G1/G2 context with execution-level changes.
- **Runtime impact: TOTAL** (the executed stack changes).
- **Contract-design impact: the contract would be written once, against v2 types, then backfilled into legacy** — inverts the current WU-2 direction (contract drafted against canonical authority surfaces).
- **ECOS-A impact: exceeds tranche mandate** (semantics unification, not runtime replacement; G-series constraints already bar runtime replacement in WU-2 scope).

### Option B — Retain legacy pipeline; retire pipeline_v2 (+ runtime_v2)

- **Semantic risk: LOW for execution** (executed stack unchanged); **HIGH for governance memory** — discards ADR-0074/0078 design authority and the recorded G1 ruling basis; ADR-0094 annex would need amendment.
- **Migration cost: NONE (execution) / HIGH (governance).** Retirement of design-canonical ADR-designated surfaces is a heavy authority act.
- **Complexity impact: NET REDUCTION (immediate).** Removes dormant surfaces, dead `scena_merge.py`, uncalled `_fallback_*` helpers, broken debugger envelope path.
- **Governance impact: HIGH** in the opposite direction: contradicts ADR-0074 without a replacement determinism/replay/recovery design; the v1 stack's determinism/replay story would need its own formalisation.
- **Runtime impact: NONE.**
- **Contract-design impact: contract drafted against v1 as sole authority; v2 vocabulary (error families, envelopes, ordering) must be re-homed or dropped.**
- **ECOS-A impact: within read-only analysis scope now; enactment would be a separate authority-gated programme of retirement.**

### Option C — Merge architectures; retain strongest elements of both

- **Semantic risk: MEDIUM.** Merge must decide element-by-element; the parity matrix (§7) is precisely the merge checklist; the predicate-omission and erasure problems must be fixed for any v2 element that survives (WU-3 conditions C1–C5 are the merge prerequisites).
- **Migration cost: MEDIUM-HIGH.** Element-level wiring rather than wholesale replacement; `chord/ir/types.py` remains semantic authority (G2 posture) with v2 types converged into it — matching WU-3's proposed conditioned-ratification direction.
- **Complexity impact: MEDIUM transient / LOW end-state.** Bridge surfaces (e.g., `sutarti_bridge`-style convergence per G5) absorb interim duality.
- **Governance impact: MEDIUM.** Consistent with recorded G1 (ADR-0074 authoritative), G2 (v2 non-canonical until ratified), and WU-3's conditional-ratification package; requires no reversal of recorded rulings.
- **Runtime impact: LOW-MEDIUM** (v1 keeps executing; v2 elements land behind contracts as they converge).
- **Contract-design impact: DIRECTLY SUPPORTED** — the WU-2 semantic contract + ADR-0094 already structure the convergence; WU-3A's parity/erosion matrices supply the merge evidence base.
- **ECOS-A impact: FITS the tranche mandate** (unification without runtime replacement; matches "unify first, extend second" RegistryHub posture in spirit).

### Option D — Continue parallel operation

- **Semantic risk: GROWS over time.** The S2 documentary conflict persists; the broken input boundary guarantees v2 surfaces stay decorative; eroded types drift further as each side evolves (WU-1's 40 forks are the measured drift).
- **Migration cost: ZERO now, COMPOUNDING later** (every future change widens the gap).
- **Complexity impact: HIGH permanent** — two stacks, two digest constellations, naming hazards (`*_v2` wired hooks vs dormant `*_v2` loop), dead surfaces retained.
- **Governance impact: UNRESOLVED** — S2 remains open indefinitely; every future survey re-pays WU-3A's cost.
- **Runtime impact: NONE today.**
- **Contract-design impact: ADVERSARIAL** — a single authoritative contract cannot be finalised while a design-canonical parallel lane exists unresolved (WU-1 G2 remains contract-gating).
- **ECOS-A impact: BLOCKS tranche closure** — ECOS-A's exit expectation is a single ratified semantic contract; parallel operation is the antithesis of unification.

---

## 12. Findings

Each finding cites evidence; none carries a decision.

- **F1. The executed execution spine is v1, end-to-end, and is the same spine X.11 documents** (`run_chord.py:583–593`; `chord_runner.py:242–252`; `debug_cli.py:250–259`; `chord_executor.py:199–203`; `runtime_adapter.py:28–31`; blueprint `:14–21, 32–35`). AC4 answered.
- **F2. pipeline_v2 was born compiler-only by design and never gained an execution consumer** (B2.4 record `:55`; consumer matrix §4). AC1/AC2 answered.
- **F3. runtime_v2 was born spec-complete against B1.1 and never gained a production caller** (`053f10e1`; B1.1 design; §4). AC3 answered.
- **F4. The v2 compile input boundary is empirically broken on canonical scena: AttributeError at `lowering.py:104` (`scena_ir.providers`), before the schema-version gate.** M.2.1 D-6's "always raises on CanonicalScena" is verified on `tests/golden/simple/input.chord`. This also shows the v2 lowering expects a scena shape/dialect the canonical type does not have.
- **F5. The v2 type layer is lossy: 21.4–80% field fidelity depending on type, with information fidelity lower wherever erasure or default-fabrication occurs** (§8; WU-3 matrix). The G2 "lossy-field finding" is quantified. AC5 answered.
- **F6. v2 digests hash post-erasure content and the transition-vector omits predicates** (`handoff.py:54–63,101`) — v2 digest authority cannot substitute for v1 digest authority; v1-side digests are the live multiple-role constellation (§9). AC6 answered.
- **F7. Best classification: pipeline_v2 = parallel + design-canonical-declared + partially adopted + locally abandoned (`scena_merge.py` empty) + broken-at-input; runtime_v2 = fully-implemented dormant + design-canonical-declared** (§10). AC7 answered.
- **F8. The S2 conflict is documentary AND functional: ADR-0074 designates v2 canonical; X.11 + bootstrap execute and document v1; the v2 lane cannot currently accept canonical input at all** (§5, §10.3, F4).
- **F9. Naming hazard:** `distributed_hooks_v2` / `drift_detection_framework` carry v2 names but are wired into the executed stack; `RuntimeLoopV2` carries no production wiring. Surface names are not authority evidence (§9.2).
- **F10. All four strategic futures are decidable on the gathered evidence; Option C aligns with every recorded ECOS-A ruling to date, Options A and B each require reversing at least one recorded authority position, Option D leaves S2 permanently open** (§11 — assessment, not recommendation). AC8 answered.

---

## 13. Questions Remaining

1. **Q1.** Which scena dialect did the v2 lowering expect, given `CanonicalScena` lacks `providers`? Is there a second scena type in the codebase that carries `providers`, and if so, which lowering produced it? (Determines whether the fix is adapter-level or model-level.)
2. **Q2.** Should the CLI `debug_plan` v2 decoration (`chord_runner._parse_ir:198–209`) survive contract finalisation, given it displays v2 compile results of decorative value through a v1 router?
3. **Q3.** Is `scena_merge.py` (empty) evidence of an abandoned merge capability that B2.4's scope assumed? No tranche record mentions it.
4. **Q4.** What is the disposition intent for the uncalled `_fallback_*` helpers in `debug_cli.py` (retained by M.2.1 D-6 comment, never called)?
5. **Q5.** Should `distributed_hooks_v2`/`drift_detection_framework` be renamed or re-documented to sever the implied v2-stack association (naming hazard, F9)?
6. **Q6.** If any v2 element survives into the unified contract, the erasure/fabrication defects (§8) and the predicate omission (`handoff.py`) must be remediated — does authority want that remediation enumerated in the ADR-0078 package (WU-3 §11 already lists C1–C5 conditions)?
7. **Q7.** Do the B1.2/B1.3 implementation records contain a runtime-integration plan for `RuntimeLoopV2` that was never executed, or was integration always deferred past v1.0? (Affects whether runtime_v2 was "not yet wired" vs "never to be wired".)

---

## 14. Authority Implications

What this evidence makes available to pending authority checkpoints. **No rulings are made here.**

1. **For S2 / G1 context (runtime authority):** the conflict is now proven from primary sources on both sides (ADR-0074 text intent via B1.1 design; X.11 v1 documentation; executed v1 bootstrap chain) and is compounded by F4 (v2 cannot accept canonical input). Any G1-family ruling can now cite executed-path evidence rather than survey inference.
2. **For G2 / ADR-0078 disposition (WU-3 checkpoint):** the parity (§7) and type-fidelity (§8) matrices quantify the "lossy v2 types" premise that WU-3's conditioned-ratification answer rests on. The authority's pending WU-3 disposition (Posture A/B, §12 open items) can now proceed with measured loss numbers instead of qualitative claims.
3. **For the implementation hold (W-3 exit condition):** the hold-lift/extend decision now has its evidence base. Note for authority: nothing in this assessment changes the W-3 ruling structure — implementation remains unauthorised until the ADR-0078 package is dispositioned.
4. **For G5 (bridge boundary):** F4 suggests a second boundary question — the v2 lowering's input dialect — belongs in the same convergence-at-the-bridge treatment as Sutarti.
5. **For G6 (dead-surface dispositions):** candidate inventory confirmed: `scena_merge.py` (dead, empty), `_fallback_*` helpers (retained, uncalled), CLI decorative v2 compile (Q2), naming hazard surfaces (Q5). Dispositions remain authority-gated; WU-2 may only catalogue (recorded G6).
6. **For ECOS-A contract finalisation:** a single authoritative contract (ECOS-A's exit expectation) requires resolving the parallel-lane question (§11); the parity matrix is the contract's reconciliation checklist.
7. **For RegistryHub / "unify first, extend second":** F1–F7 are the runtime-stack analogue of the same posture — unify what exists before extending it.

---

## Empirical Check Record (read-only)

- Command: load `tests/golden/simple/input.chord` → `chord_to_scena` → `compile_scena_ir_v2` (exactly the `debug_cli._from_chord_source` path).
- Result: `CanonicalScena` produced; `compile_scena_ir_v2` raised `AttributeError: 'CanonicalScena' object has no attribute 'providers'` — traceback terminates at `chord/pipeline_v2/lowering.py:104` in `_scena_surfaces`.
- Cross-check: `tests/golden/simple/canonical_scena.json` carries `schema_version` as a top-level key, absent from `metadata` — consistent with the `E-IR-METADATA-MISSING-SCHEMA-VERSION` gate (`lowering.py:195–204`) being a second, later failure mode.
- Mutations: none (process read-only; no files written, no ADRs touched, no code modified).

## Acceptance Criteria Closure

| AC | Answer | Location |
|---|---|---|
| AC1 Why pipeline_v2 exists | Path B v1.0 second lane: deterministic compiler + canonical execution cycle design (B2.4 + B1.1); never wired | §2 |
| AC2 What consumes pipeline_v2 today | CLI display, debugger envelopes (broken), optional persona inputs, tests, Batch M handoffs | §4, §6 |
| AC3 What consumes runtime_v2 today | Nothing in production; `test_runtime_loop_v2_b12.py` only | §4 |
| AC4 What actually executes | v1 chain via `run_chord_source` across all entrypoints | §5 |
| AC5 Semantic loss/retention/transformation | Field fidelity 21.4–80%; information ranges with rationale; Lost: dependency/concurrency/provider-binding/routing | §7, §8 |
| AC6 Digest roles | v1-side live multi-role; v2-side dormant, post-erasure, predicate-omitting; complementary-not-superseding | §9 |
| AC7 Classification | pipeline_v2: parallel + declared-canonical + partial + locally-abandoned + broken; runtime_v2: implemented-dormant + declared-canonical | §10 |
| AC8 Decision-readiness | All four options assessed on seven axes; decidable | §11 |
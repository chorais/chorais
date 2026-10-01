# Batch M / M.3.1a — Arbitration Lineage (Workstream D)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.1a — Cognition Lineage Resolution & Architectural Ratification (evidence) |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | ADJUDICATION EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-lineage-resolution.md`, `m3-cognition-cli-reassessment.md`, `m3-experimental-substrate-classification.md`, `m3-superseding-decision-draft.md` |

**Purpose.** Workstream D of the M.3.1a directive: three arbitration concepts presently coexist (runtime first-success, `GovernanceAuthorityArbiter`, authored Arbiter cluster). This document records what each decides, who owns it, who executes it, and the evidence balance for treating the authored Arbiter cluster as the natural long-term expression of arbitration. **No verdict is issued** — arbitration canonisation is a question reserved for ADR-M3.

---

## 1. Concept Disambiguation (D0)

Four arbitration-adjacent surfaces exist. **Three are under adjudication**; the fourth is listed only to prevent conflation.

| # | Surface | Location | Role | Under adjudication? |
|---|---------|----------|------|---------------------|
| 1 | Runtime first-success arbitration | `chorais/chorais/runtime/cluster_executor.py:233-244` | Selects which persona output wins inside a live cluster execution | **Yes** |
| 2 | `GovernanceAuthorityArbiter` (CCE) | `cognition/governance/arbiter.py:18` | Applies governance rights / authority / policy to cognition outputs | **Yes** |
| 3 | Authored Arbiter cluster | `standard_library/clusters/arbiter/1.0.0/arbiter.chord:1` | Declarative adjudicative cognition cluster (stdlib asset) | **Yes** |
| 4 | Precedence arbitration (X.8.6.5) | `chorais/chorais/execution/precedence_engine.py:1-6` | Deterministic arbitration **over evaluator outputs** (governance/security/precedence/federation/compatibility/replay evaluators), yielding one authoritative outcome or escalation | **No — adjacent.** Different problem: evaluator-signal precedence, not persona-output selection and not governance-rights enforcement. Consumers: `chorais/chorais/execution/discovery.py:2183-2243`, `execution/hub.py:2905-2950`, `chorais/chorais/execution/compat/provider_registry_shim.py:365-408`; authority-surface modes `deterministic`/`majority`/`strict` (`chorais/chorais/execution/orchestration_surface_compatibility.py:2825-2829`) |

---

## 2. Surface 1 — Runtime First-Success Arbitration (D1)

### 2.1 What it decides

Verbatim decision logic (`chorais/chorais/runtime/cluster_executor.py:233-244`):

```python
def _arbitrate(self, persona_results: dict[str, PersonaResult]) -> tuple[str, str]:
    if not persona_results:
        raise ClusterArbitrationError(
            "No successful persona outputs available for arbitration",
        )

    for persona_key in sorted(persona_results.keys()):
        result = persona_results[persona_key]
        if result.output:
            return persona_key, result.output

    raise ClusterArbitrationError("Arbitration found no non-empty persona output")
```

Semantics: **deterministic key-sorted first-non-empty-output wins.** No scoring, no consensus, no veto. Persona execution order is deterministic by persona identity (`cluster_executor.py:65-66`). Arbitration metadata records `"strategy": "first_success"` plus selected/attempted/successful/failed lists (`:84-90`); log event `cluster.arbitration.selected` (`:92`); engine event `engine.arbitration.selected` (`chorais/chorais/execution/execution_engine.py:162-163`).

### 2.2 Ownership table

| Question | Answer | Evidence |
|----------|--------|----------|
| Original owner | PersonaExecutor lineage (2026-03-29, Branch-0 task-10) | `docs/conversation_history/.../X.1-x2-ebnf-ir/2026-03-29-branch-0-task-10-execution-semantics-runtime-foundations.md:234-235`, `:253-255`, `:311-312`; ratified as runtime contract by CIET-2.10.3 (`CIET-2.10.3-technical-blueprint.md:43-52`) |
| Current owner | `ClusterExecutor` (wraps `PersonaExecutor`) | `cluster_executor.py:38-42`; broadcast `_route_personas` `:117-158`; `PersonaExecutor` today contains **zero** arbitration terms (grep-verified) — it produces `PersonaResult` only (`chorais/chorais/runtime/persona_executor.py:58-64`) |
| Actual execution owner | `ClusterExecutor`, invoked via `ExecutionEngine` wiring | `execution_engine.py:71-78`, `execute_cluster` `:133-167`; ScenaExecutor owns ClusterExecutor (`chorais/chorais/execution/scena_executor.py:154-158`, cluster nodes `:747-756`); assembly path `chorais/chorais/runtime/assembly_executor.py:85-86`, `:396-397` |
| Intended future owner | **Unknown / pending ADR-M3.** Runtime docs keep it inside scena/cluster semantics; no doc names a different future owner | `docs/x11-scena-execution-and-invocation-design.md:52-53`; `docs/.../full_infrastructure_analysis_2026-05-30.md:95-98`; canonical lineage ruling pending (`m3-materialisation-analysis.md:236-237`, `:281-286`) |

Whether the arbitration code *literally* resided in `persona_executor.py` on 2026-03-29 is **UNKNOWN** (git history squashed at `01e6b23`, 2026-05-31).

### 2.3 Live execution paths reaching this surface

- Scena cluster nodes → `ScenaExecutor` → `ClusterExecutor` (`scena_executor.py:747-756`)
- Assembly path → `assembly_executor.py:85-86`, `:396-397`
- `ExecutionEngine.execute_cluster` (`execution_engine.py:133-167`)
- Non-test entrypoints: `chorais/chorais/cli/exec_scena.py:16-20` + `chorais/chorais/cli/main.py:1141-1152`; `chorais/sutarti/engine/runtime/engine.py:1003-1010` (delegates persona/scena `:1555`/`:1557`, not clusters)
- `execute_end_to_end_pipeline` (`execution_engine.py:371-376`) is test-only

---

## 3. Surface 2 — GovernanceAuthorityArbiter (CCE) (D2)

### 3.1 What it actually does

Implemented class at `cognition/governance/arbiter.py:18-129` — **despite its docstring declaring "No logic is implemented"** (`:22-24`; part of the ≥14-module stale-docstring pattern, `docs/design/cognition/state-of-the-union.md:392-402`):

- `evaluate_persona_output` (`:28-51`): **defined but never called repo-wide.**
- `evaluate_final_output` (`:53-73`): the **only invoked entry point.**
- `_require_governance_rights` (`:75-80`): raises `GovernanceViolation` when `governance.rights.execution_allowed is False`.
- `_enforce_model_authority` (`:82-96`): raises `AuthorityViolation` when an output field appears in `governance_spec.forbidden_fields`.
- `_apply_policy` (`:98-129`): redaction (`"[REDACTED]"`) and required-vs-granted rights enforcement.

Created 2026-09-16 (bulk-add `3db5c36`).

### 3.2 Wiring

| Aspect | Evidence |
|--------|----------|
| Import | `cognition/engine/runtime.py:24` |
| Default construction | `cognition/engine/runtime.py:63` |
| Invocation | `cognition/engine/runtime.py:85` (after `orchestrator.execute`) and `:148` (inside `execute_cluster_only`) |
| **Not wired** | Orchestrator Stage 11 calls its **own inline** `_evaluate_governance`, not the arbiter (`cognition/engine/orchestrator.py:116` → `:378-399`) — dual governance points inside the engine |
| Exercised only via cognition-side surfaces | `cognition/cli/main.py:102`, `cognition/simulation/cli.py:91`, `cognition/tools/benchmark.py:135`, `cognition/tools/debug_personas.py:110`, `cognition/ui/persona_viewer.py:108`, `cognition/verification/runner.py:76-86`, tests, dead `chorais/chorais/cli/cognition_integration.py:36-37`. **Production runtime never imports `cognition.engine`** outside dead CLI files |

### 3.3 Duplicates and twins

1. **Stub shadow:** second `GovernanceAuthorityArbiter` at `cognition/engine/__init__.py:328-338` (all bodies `raise NotImplementedError`), alongside a stub `ConsensusEngine` (`:345-352`) and a second stub `CognitionEngineRuntime` (`:455+`) — a parallel stub universe; never conflate with the real facade at `cognition/engine/runtime.py:36`.
2. **Inline governance duplicate:** `orchestrator._evaluate_governance` (`cognition/engine/orchestrator.py:378-399`) duplicates governance checks with **different conventions** (reads `rights.forbidden_output_fields`; arbiter reads `governance_spec.forbidden_fields` and applies redaction) — cross-registered as drift item **D-M3-08**.
3. **ConsensusEngine overlap:** real `ConsensusEngine` ranks `(-score, dissent, persona_id)` (`cognition/consensus/engine.py:78-84`) with veto when `dissent_ratio > 0.66` (`:90`) — but the veto only nulls `selected_persona_id`; nothing aborts (`:91`, informational only).
4. `execute_cluster_only` contains its **own score-ranked arbitration** (`cognition/engine/runtime.py:134-141`: sort `(-score, dissent, persona_id)`) — a second ranking convention inside the engine facade itself.

### 3.4 Ownership table

| Question | Answer | Evidence |
|----------|--------|----------|
| Original owner (blueprint) | CCE Subsystem 6 "Governance & Authority Arbiter", Stage 5 arbiter path | `docs/design/chorais/persona-cognition-engine.md:195-212`, `:436-439`; `cognition-engine-mvp-plan.md:60-61` |
| Current owner | Implemented class `cognition/governance/arbiter.py:18` wired into the cognition facade `engine/runtime.py:63`/`:85`/`:148`; stale self-description; stub shadow twin | see §3.1–§3.3 |
| Actual execution owner | `engine/runtime.py:85` only live path — **cognition-side only, not production**; inside the engine loop, the orchestrator's inline `_evaluate_governance` actually runs, alongside fabricated persona results (`orchestrator.py:176-243`; payload `:200-204`; confidence 0.5 `:230`; dissent False `:231`; score None `:237`; no LLM call anywhere in the engine loop) | see §3.2–§3.3 |
| Intended future owner (documented) | Stage 5 arbiter path (PCE `:439-441`, `:125-127`); authored-fields enforcement (`docs/design/chorais/persona-cluster-runtime-mapping.md:91-97`); priority 4 (`docs/personas/missing-runtime-subsystems.md:39-45`, `:105-106`); `docs/personas/proposed-runtime-behaviour-model.md:50-52`, `:62-67` | blueprint lineage, never recorded as ratified or abandoned |

---

## 4. Surface 3 — Authored Arbiter Cluster (D3)

### 4.1 Asset anatomy

`standard_library/clusters/arbiter/1.0.0/arbiter.chord` (255 lines, committed 2026-05-31) declares an adjudicative cognition cluster:

| Authored element | Anchor |
|------------------|--------|
| `cluster > cognition Arbiter@1.0` declaration, adjudicative reasoning modality | `:1`, `:5` |
| `weighting_preferences` | `:14-15` |
| `weights { dynamic_rules }` for `user_intent` / `cluster_type` / `risk_level` | block opens `:40`; dynamic_rules `:48-72` |
| `governance_boundaries` incl. `can_override_arbiter: false` | `:82-87` |
| `interaction_rights` incl. `can_escalate_to_arbiter: false`, `can_veto: "never"` | `:89-95` |
| `epistemic_operations`: evaluate / compare / select / justify / normalise; select `max_candidates: 12` | `:97-114` |
| `authority_model { default: "adjudication"; modes: [adjudication, pass_through] }` | `:149-152` |
| `behaviour_modes { adjudication_mode }` — trigger `multi_input ≥ 2` | `:154-175` |
| signals | `:178-181` |
| memory `decision_matrix` / `candidate_scores` | `:195-204` |
| `config` io_schema: `persona_output_list` → adjudication | `:207-255` |

### 4.2 Materialisation custody

- The stdlib loader stores the file as `ClusterIR` (`chord/stdlib/loader.py:14-18`, `:307-311`, `:652`, `:1140-1144`).
- The IR builder places all cognition-declared fields — including `weights` and `dynamic_rules` — into `ClusterIR.cognition` as `ValueIR` (`chord/ir/builder.py:2012-2019`).
- Resolution defaults to `arbiter@1.0` (`cognition/cli/main.py:47-48`) → `cognition/registry/resolve.py:27-38` → stdlib load `:230-274` → `_coerce_runtime_model` `:277-286` → `cognition/registry/chord_adapter.py:195-196` → `_cluster_model_payload_from_ir` (`:131-145`): **authored primitives are retained** (`:132`-`:133`, `:139`-`:140`) but model-level weights are **hardcoded to `{"base": 1.0}`** (`:142`); effective variant identical (`:79-112`, esp. `:89`).

### 4.3 Validation finding (new in M.3.1a)

The asset declares no `profile`; `IRValidator._effective_profile` defaults `"major"` when profile is `None` (`chord/ir/validator.py:294-298`). `weights` appears **only** in the minor-profile disallow-list (`:195-219`, `:201`), enforced only when `profile == "minor"` (`_validate_minor_cluster` early-return `:394-397`). Therefore **`weights`/`dynamic_rules` PASS IR validation** — their inertness is adapter/materialisation behaviour (§4.2), **not** validation rejection.

### 4.4 Execution surface

Executed **only** by the cognition CLI (`cognition/cli/main.py:108`, `:115`, `:131`) and integration tests (`tests/integration/test_cli_cluster_resolution.py:12-22`, `:30-40`; `test_chord_compilation.py:29-37`; `test_provider_ollama.py:16-22`; `test_provider_vllm.py:16-22`). **No authored scena/assembly references it; no production-runtime path loads it.**

### 4.5 Why the authored weights are inert

- `dynamic_rules` have **zero consumers** (grep across `cognition/**/*.py`).
- `cognition/weights/engine.py:74` reads only `model.weights`; `_compose_weights` (`:120-147`) applies fixed +0.1 biases for intent/cluster/risk (`:137-146`) — the engine hardcodes **exactly the three dimensions the asset authors rules for** (cross-registered as **D-M3-03**).

### 4.6 Ownership table

| Question | Answer | Evidence |
|----------|--------|----------|
| Original owner | stdlib, 2026-05-31, as the declared adjudication cluster | `arbiter.chord:1-3` |
| Current owner | stdlib asset + cognition materialisation custody (loader → IR → adapter); **behaviourally ownerless** — its adjudication semantics are never consumed | §4.2, §4.5 |
| Actual execution owner | cognition CLI + integration tests only — over **fabricated** 0.5-confidence results (`orchestrator.py:230-237`); the LLM call sits **outside** `runtime.execute` (`cli/main.py:139-141`), so an arbiter adjudicating fabricated candidates is not yet an adjudicator | §4.4 |
| Intended future owner (documented) | `persona-cluster-runtime-mapping.md:91-97` maps the authored fields to the Governance & Authority Arbiter; the authored cluster is the **only artefact claiming the adjudication role declaratively** | §4.1 |

### 4.7 Strays

- `standard_library/personas/arbiter.chord.txt` — byte-identical stray copy (`.txt`; loader ignores).
- `tests/testdata/arbiter` — an empty 0-byte **file**, not a directory.

---

## 5. Adjacent Surface — Precedence Arbitration (not one of the three)

`chorais/chorais/execution/precedence_engine.py:1-6` (X.8.6.5): "Implements deterministic arbitration over evaluator outputs and canonical runtime metadata surfaces, yielding exactly one authoritative outcome or an escalation state." Result states `dominant`/`fallback`/`suppressed`/`ambiguous`/`escalate` (`:25-32`). This is evaluator-signal precedence **inside the runtime evaluator pipeline** (`chorais/chorais/execution/evaluators/pipeline.py:32-40`), a different problem from all three adjudicated surfaces. It is listed to prevent conflation; it is **not** a candidate for the arbitration-lineage ruling.

---

## 6. Cross-Surface Ownership Summary

| Concept | Original | Current | Actual execution | Documented future |
|---------|----------|---------|------------------|-------------------|
| Persona-output selection | Runtime lineage, 2026-03-29 (task-10) | `ClusterExecutor._arbitrate` (`cluster_executor.py:233-244`) | **Live in production** via scena/assembly/ExecutionEngine | Runtime docs: stays in scena/cluster semantics; **pending ADR-M3** |
| Governance adjudication (engine) | CCE blueprint Subsystem 6 | `governance/arbiter.py:18` (implemented; stale docstring; stub twin) | Cognition-side only (`engine/runtime.py:85`); production never invokes | Stage 5 arbiter path (blueprint); mapping doc assigns authored fields to it |
| Declarative adjudication (authored) | stdlib `arbiter.chord` (2026-05-31) | Loader → `ClusterIR.cognition` → adapter; weights discarded | Cognition CLI + tests only, on fabricated inputs | Mapping doc `:91-97`; the only artefact authoring adjudication semantics declaratively |

**Four ranking/arbitration conventions coexist today** (cross-registered as **D-M3-09**): runtime first-success (`cluster_executor.py:233-244`); score+veto consensus (`consensus/engine.py:78-90`); score-ranked `execute_cluster_only` (`engine/runtime.py:134-142`); `"highest_score_lowest_flag_count"` simulation (`cognition/simulation/cluster_simulator.py:14-21`, `:32-33`). Plus a duplicate governance convention (D-M3-08, §3.3).

---

## 7. Authored Arbiter as Long-Term Expression — Evidence Balance

### 7.1 FOR (5)

1. **Matches documented intended ownership** — `persona-cluster-runtime-mapping.md:91-97` + PCE `:195-212`; and it is the only artefact actually authoring `governance_boundaries` / `interaction_rights` / `authority_model` (`arbiter.chord:82-95`, `:149-152`).
2. **Authors full adjudication semantics declaratively** — io_schema (`:207-255`), adjudication_mode (`:154-175`), epistemic select max 12 (`:97-114`), memory decision_matrix (`:195-204`); it specifies *what adjudication means*, which no runtime module does (runtime does key-sorted first-non-empty).
3. **Anticipates replacing hardcoded weights with authored rules** — `dynamic_rules` target exactly the three dimensions the weights engine hardcodes at +0.1 (`weights/engine.py:137-146`); the IR seam already retains them (`chord/ir/builder.py:2012-2019`); they pass IR validation (`chord/ir/validator.py:294-298`, `:394-397`).
4. **Consumption side exists in the cognition stack** — `ConsensusEngine` implemented (`consensus/engine.py:78-84`, `:90`); arbiter facade wired (`engine/runtime.py:85`).
5. **Already the exercise surface for authored assets** — cognition CLI end-to-end (stdlib resolution defaults to `arbiter@1.0`, `cognition/cli/main.py:47-48`).

### 7.2 AGAINST (7)

1. **Adjudicative payload inert** — zero consumers for `dynamic_rules`; model weights discarded at materialisation (D-M3-03, §4.5).
2. **No authored pipeline references it** — production arbitration lineage never loads it (§4.4).
3. **The engine it would feed fabricates inputs** — no LLM in the engine loop; the LLM call sits outside `runtime.execute` (`cli/main.py:139-141`); "an arbiter adjudicating fabricated candidates is not yet an adjudicator."
4. **Fragmented landscape** — four ranking conventions + duplicate governance (§6, D-M3-08/D-M3-09); canonising the authored cluster leaves the other three conventions needing disposition.
5. **Two divergent class identities** — real `governance/arbiter.py:18` vs stub `engine/__init__.py:328-338`; stale self-description ("No logic is implemented", `:22-24`).
6. **The asset's own rights are absolutist negatives** (`can_override_arbiter: false`, `can_escalate_to_arbiter: false`, `can_veto: "never"`, `:82-95`) — intent **UNKNOWN** (see §8).
7. **Runtime ownership attestation predates and runs parallel to the asset** — runtime arbitration live 2026-03-29 vs authored asset 2026-05-31; no recorded reconciliation other than the pending ruling.

---

## 8. UNKNOWN Register

| # | Unknown |
|---|---------|
| U-D1 | Whether the first-success code literally resided in `persona_executor.py` on 2026-03-29 (git squash) |
| U-D2 | Any document naming a distinct future owner for runtime arbitration (none found) |
| U-D3 | Intent behind the absolutist negative rights in `arbiter.chord:82-95` |
| U-D4 | Whether the stub universe (`engine/__init__.py:328-338`, `:455+`) was ever a planned replacement surface |
| U-D5 | Whether `evaluate_persona_output` (`arbiter.py:28-51`, never called) is a required contract point or surplus |

---

## 9. Explicit Non-Verdict

This document records evidence only. Whether runtime first-success, the `GovernanceAuthorityArbiter`, or the authored Arbiter cluster becomes the canonical arbitration lineage — and under which overall lineage option — is reserved for **ADR-M3**. See `m3-superseding-decision-draft.md` §3/§5.

**M-S7 PAUSE** in force. No mutations performed or authorised.
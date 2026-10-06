# M.5.1 Implementation Report — Persona Materialisation

| | |
|---|---|
| **Authority** | fig (Tech Lead) |
| **Executor** | Zed (GC) |
| **Batch / Tranche** | HITL-3 / Batch M — M.5 Cognition Activation |
| **Stage** | M.5.1 — Persona Materialisation |
| **Status** | COMPLETE — validation green — **PAUSED awaiting review** |
| **Date** | 2026-10-01 |
| **Authorisation** | M.5 Tranche Authorisation Package (2026-10-01): M.5.1 authorised to commence; pause upon completion; no stage self-authorises the next |

> **Path convention.** All paths are repository-relative from the project root
> (`$PROJECT_ROOT`). Line references were captured at
> the completion of this stage.

---

## 1. Scope Executed

M.5.1 executed exactly as authorised by the accepted M.5 candidate structure
(`m5-candidate-structure.md` §M.5.1): make a valid stdlib persona fully
materialisable for cognition execution. Three scope items, all delivered:

| Criterion | Status |
|---|---|
| Hydration fidelity repaired (CR-16 / WS-G #12) | ✅ `chorais/cli/runtime_cli.py` — the sole production hydration caller now feeds `persona_effective_ir` (K.4 kwarg) per pre-recorded MP-6 |
| Adapter hardcoding retired (R11 #5; WS-G #11; M-S9 family) | ✅ `cognition/registry/chord_adapter.py` — fabricated persona payload constants replaced by derivation from declared cognition fields; omitted when undeclared |
| Behaviour_config carriage for stdlib-IR personas | ✅ derived as `{"active_modes": [declared mode names]}`; trigger projection explicitly **not** invented (Decision D-2, §8) |
| No behaviour *consumption* activation | ✅ engines consume what they already consumed; no new evaluation semantics (M.5.1 is carriage, not activation) |
| Cluster builders untouched | ✅ `_cluster_model_payload` / `_cluster_model_payload_from_ir` byte-identical (§16.25.2 deferral) |
| No orchestrator / provider / memory / arbiter / grammar / ingress changes | ✅ mutation inventory (§3) contains none |
| Validation green (unit / integration / golden / dark) | ✅ §5 — scoped 190+21 subtests; wave-2 592+409 subtests; full-suite rerun 17,956/17,956 |
| Rollback path documented | ✅ §6 |

Out-of-scope items observed and **recorded, not repaired**: cluster-builder
hardcoding (same defect class, §16.25.2 deferral), five additional
fabricated-constant adapter surfaces in cognition tooling (§7), and
governance-spec parity for the IR path (§8, Decision D-5).

---

## 2. Ruling Carriage

All binding rulings governing M.5.1 are carried:

- **M-S9 loud-fail family.** Semantic violations in declared persona surfaces
  fail loudly at materialisation (`ChordAdapterError`, a `ValueError`
  subclass): non-numeric weight entries (`:76`), non-mapping declared
  weights/behaviour_modes/hooks, non-list hook stages, invalid memory-field
  forms. Type violations remain engine-raised (`TypeError` family) at their
  existing owners.
- **M.5 mandatory guards.**
  - *CR-08* — untouched: no provider-execution availability was added; the
    ungoverned-default question is not engaged by this stage.
  - *R-2 determinism* — intact: derivation is a pure function of the declared
    source; no wall-clock, no randomness; the hydration feed is matched by the
    hydration layer's own canonical-key semantics and is deterministic
    (asserted: `test_pipeline_deterministic_with_embedded_persona`).
  - *EBA-P compliance* — Host (Chorais) still owns identity/governance/registry;
    the adapter remains the Boundary translation surface (declared Chord
    semantics → engine `Mapping[str, Any]` primitives, R-G contract preserved
    via `_map_fields`); the Cognition engine owns capability and its engines
    still interpret their own contracts.
  - *No new architecture* — zero new modules, zero new contracts, zero new
    authority surfaces. ROE-P remains an independent future design note.
- **DP rulings.** DP-4 (delegated path only) respected — no ingress convergence
  work; DP-7 (grammar unchanged) — no grammar, ProviderIR, or ProvenanceIR
  surfaces touched; DP-6 — no retirement activity; DP-3 — `memory_outputs`
  and memory write/persistence untouched (memory carriage only, per the
  already-live `memory_spec` surface).
- **MP-6 (pre-recorded disposition, `m3-mutation-proposals.md`).** Executed as
  written: resolve the scena's persona dependency through the effective
  builder, pass `persona_effective_ir` at the prod call site, assert
  `RuntimePersona` presence + cognition coverage in a contract test. MP-6's
  envelope-hash caveat is dispositioned in §7 (no production fixture impact).

---

## 3. Mutation Inventory

| # | File | Change | Evidence |
|---|---|---|---|
| M1 | `cognition/registry/chord_adapter.py` | Added four derivation helpers: `_derive_weights` (:50–87), `_derive_behaviour_config` (:89–99), `_derive_hooks_config` (:101–121), `_derive_memory_spec` (:123–155), with an M-S9 repair-family banner (:39–48) | golden/dark: `tests/test_hitl_3_batch_m_m5s1_materialisation.py` |
| M2 | `cognition/registry/chord_adapter.py` | `_persona_model_payload` (:157–196) rebuilt: governance_spec/metadata carriage unchanged; weights/behaviour_config/hooks_config/memory_spec now derived, omitted when undeclared | `TestGoldenEffectivePathMaterialisation` |
| M3 | `cognition/registry/chord_adapter.py` | `_persona_model_payload_from_ir` (:234–262) rebuilt: same derivation on the stdlib-IR path (previously hardcoded weights + memory_spec, no behaviour_config/hooks_config at all) | `TestGoldenIRPathMaterialisation` |
| M4 | `cognition/registry/chord_adapter.py` | Cluster builders `_cluster_model_payload` (:198) / `_cluster_model_payload_from_ir` (:265) — **unchanged** (verified by diff) | §16.25.2 |
| M5 | `chorais/cli/runtime_cli.py` | `load_effective_ir` refactored into `_load_effective_ir_parts` (:190–240) + unchanged public wrapper (:242–255); import of `canonical_entity_key` (:54) | `test_load_effective_ir_public_contract_preserved` |
| M6 | `chorais/cli/runtime_cli.py` | New `_scena_persona_effective_ir` (:258–288): matches the scena's first persona `uses` dependency against co-declared personas via `canonical_entity_key`; returns `None` when absent | `TestRuntimePipelinePersonaHydration` |
| M7 | `chorais/cli/runtime_cli.py` | `run_runtime_pipeline` (:368–376) now passes `persona_effective_ir=...` to `RuntimeHydrationLayer.hydrate` | K.4 kwarg feed (MP-6) |
| M8 | `tests/test_hitl_3_batch_m_m5s1_materialisation.py` | NEW — 23 tests: golden (IR path, delegated resolution path, effective path), engine-compatibility, dark (omission + loud fail), integration (persona embedding, Batch-I preservation, determinism, public contract) | §5 |

Not modified (assertion of scope discipline): orchestrator, provider surfaces,
consensus, arbiter, memory engines, prompt builder, renderer, grammar/EBNF,
stdlib sources, CLI registration/schema snapshot, ADRs, delegation contracts.

---

## 4. Derivation Rules (canonical materialisation semantics)

Each rule is derived from the consuming engine's live contract — not designed
anew. `cognition["…"]` below refers to the declared persona cognition fields
as mapped by `_map_fields` (R-G primitive boundary).

| Rule | Declared source | Engine contract consumed | Derived output | Undeclared |
|---|---|---|---|---|
| **D-1 weights** | `weights.base` (named numeric map; `analyst.chord:40–45`) | `WeightCompositionEngine._compose_weights` — flat `Mapping[str, float]`, `float()` coercion (`weights/engine.py:120–147`) | `{str(k): float(v)}` verbatim from `base` | omitted (`None`) |
| **D-2 behaviour** | `behaviour_modes` (mode map; `analyst.chord:158–181`) | `BehaviourEngine` — `{active_modes: [names], triggers: {mode: {user_intent\|risk_level}}}`, absent constraint keys = unconstrained-always-triggering (`behaviour/engine.py:53–81`) | `{"active_modes": [declared mode names]}` — **no triggers projected** (Decision D-2, §8) | omitted (`None`) |
| **D-3 hooks** | `hooks` (stage → list; `analyst.chord:188–191`) | `HookOrchestrationRuntime._run_stage_hooks` — `{stage_key: [str\|{name,enabled}]}` (`hooks/runtime.py:124–151`) — the declared grammar verbatim | `{stage: list}` verbatim | omitted (`None`) |
| **D-4 memory** | `memory` (`scope`, `retention`, `fields` name→type map; `analyst.chord:193–200`) | `EphemeralMemoryManager._build_snapshot` — `{scope, retention, fields: [str\|{name,default}]}` (`memory/manager.py:119–143`) | `{"scope": …, "retention": …, "fields": [{"name": k}, …]}` — declared type annotations are not defaults and remain cognition-carried | omitted (undeclared keys omitted from spec; engine applies its documented defaults) |

Design invariants across all rules: derive verbatim from declared fields;
omit when undeclared (no fabrication — the M-S9 repair); loud-fail semantic
violations at the materialisation boundary; declared-but-not-engine-consumable
structures (`weights.dynamic_rules`, mode trigger/action/output configs) remain
cognition-carred verbatim so no information is discarded.

**Genuine ambiguity resolved by evidence (D-2).** Declared triggers are typed
objects `{type, threshold}`; the engine's trigger model is string equality on
`user_intent`/`risk_level`. There is no projection rule anywhere in the
codebase (grep-verified), no authoritative doc defines `behaviour_config`, and
any mapping would either fabricate semantics (threshold→always-trigger) or
silently deactivate declared behaviour (threshold→never-trigger). The only
non-inventing carriage is `active_modes`. Alternatives are documented for
ratification in §8.

---

## 5. Validation Report

### 5.1 Scoped validation — GREEN

`FASTLANE_SLA_SEC=8`, direct pytest, 16 files spanning every touched surface
and its direct consumers:

| Set | Files | Result |
|---|---|---|
| M.5.1 suite + hydration/runtime/registry/prompt/stdlib consumers | `test_hitl_3_batch_m_m5s1_materialisation.py` (23), `test_hitl_3_batch_k_runtime_hydration.py`, `test_hitl_3_batch_i_runtime_cli.py`, `integration/test_chord_compilation.py`, `integration/test_registry_resolution.py`, `integration/test_hitl_3_batch_m_s1_contracts_integration.py`, `integration/test_cli_persona_resolution.py`, `smoke/test_prompt_generation_output.py`, `smoke/test_persona_cluster_integration.py`, `smoke/test_cognition_engine_smoke.py`, `cognition/contracts/test_contract_runtime_integration.py`, `cognition/test_e2e_pipeline.py`, `integration/test_cognition_end_to_end.py`, `unit/test_stdlib_loader.py`, `unit/test_stdlib_regression_suite.py`, `unit/test_stdlib_structure_validation.py` | **190 passed + 21 subtests, 0 failed** (0.70–6.8s; warnings pre-existing `utcnow` deprecations, unrelated) |

First M.5.1-suite run: 21/23 pass; the 2 initial effective-path failures were a
fixture-context issue (Batch K default-profile injection requires the canonical
governance context — resolved with the ratified K.4 patch pattern; not a
derivation defect).

### 5.2 Batch-M stage regression wave — GREEN

The complete M.4 S1–S8 regression family (unit/integration/golden/dark ×
delegation, determinism-identity, retirement, renderer-query, CLI Mode B,
provider authority), Batch-A cognition output, MVP persona goldens/dark,
XM8 lockdown, determinism regression, and `tests/unit/cognition`:

> **592 passed + 409 subtests, 0 failed** (25.5s)

Mode B bridge tests (S5/S7 golden+dark) confirm the delegated path is
unharmed: real response envelope, identity derivation, full determinism all
green with the derived persona surfaces now flowing through resolution.

### 5.3 Full-suite regression — GREEN (two-run evidence chain)

Runner configuration per the ratified M.4 terminal configuration
(`FASTLANE_SLA_SEC=8`, `--max-workers 4`, `--only-failures`):

| Run | Configuration | Result | Artefact |
|---|---|---|---|
| Run 1 | 4 workers, `FASTLANE_SLA_SEC=8` | 17,951/17,952 — 1 failure (`tests/full_pipeline/test_deterministic_replay_x499.py`; §5.4 — **not an M.5.1 regression**) | `tests/results/HITL-3/Batch-M/testsuite-m5s1.json` |
| Rerun 1 | identical config | **17,956/17,956 passed, 0 failed, 0 timeout, 17 standing skips — pass** | `tests/results/HITL-3/Batch-M/testsuite-m5s1-rerun1.json` |

**Test-count accounting (exact):** M.4 terminal baseline 17,933 passed + 17
standing skips → M.5.1 terminal 17,956 passed + 17 standing skips. Delta =
**+23** — exactly the new M.5.1 suite; zero tests removed, zero weakened.

### 5.4 Run-1 x499 contention classification

`tests/full_pipeline/test_deterministic_replay_x499.py` failed once under
4-worker load and then: (a) passed standalone **5/5 in 0.71s** (runner recorded
2.77s under load), and (b) the identical-config full rerun passed all 17,956
tests including x499. Classified per the ratified protocol (L-R3: contention is
configuration, not correctness; S2/S8 rerun precedent): **runner contention,
not an M.5.1 regression**. Recorded as a two-run evidence chain; no code or
test change made in response.

---

## 6. Rollback Verification

No destructive git operations were performed (standing rule). The stage
consists of two pure modifications of tracked files and pure additions;
rollback is a reverse-apply of exactly the M1–M8 inventory:

1. **`cognition/registry/chord_adapter.py` (M1–M3).** Reverse-apply: delete the
   four `_derive_*` helpers (:39–155 incl. banner) and restore the two persona
   payload builders to their pre-stage forms — `_persona_model_payload`
   returning the literal dict with `"weights": {"base": 1.0}`,
   `"behaviour_config": {"active_modes": ["default"], "triggers": {"default":
   {"user_intent": "analysis"}}}`, `"hooks_config": {"before_reasoning":
   ["pre_persona"], "after_reasoning": ["post_persona"]}`, `"memory_spec":
   {"scope": "node", "retention": "ephemeral", "fields": ["working_set"]}`;
   `_persona_model_payload_from_ir` returning its literal dict with hardcoded
   weights/memory_spec and no behaviour_config/hooks_config. Cluster builders
   and all other content untouched throughout.
2. **`chorais/cli/runtime_cli.py` (M5–M7).** Reverse-apply: restore
   `load_effective_ir` as a single self-contained function (parse → build →
   return `ScenaEffectiveIR`); delete `_load_effective_ir_parts`,
   `_scena_persona_effective_ir`; revert the `run_runtime_pipeline` hydrate
   call to `RuntimeHydrationLayer(timestamp=timestamp).hydrate(effective_ir,
   hub)`; revert the hydration import to `from chorais.runtime.hydration
   import RuntimeHydrationLayer`.
3. **`tests/test_hitl_3_batch_m_m5s1_materialisation.py` (M8).** Pure addition
   — delete the file.
4. **Runner artefacts.** Delete
   `tests/results/HITL-3/Batch-M/testsuite-m5s1.json` and
   `testsuite-m5s1-rerun1.json`.

Post-rollback verification path: re-run §5.1 scoped set (expect 167 passed +
21 subtests, i.e. minus the 23 M.5.1 tests) and confirm git shows only the
pre-existing workspace state. Note: the working tree carries extensive
pre-existing uncommitted tranche work (119 files vs HEAD, unchanged from the
M.4 operating condition), so HEAD-restoration is **not** a valid rollback path
for the two modified files — reverse-apply per above is the authoritative path,
consistent with the ratified S5 git-HEAD-drift caveat.

---

## 7. Recorded Observations (record-only; no mutation performed)

| # | Observation | Evidence | Disposition |
|---|---|---|---|
| O-1 | Cluster payload builders carry the same fabricated-constant defect class (weights `{"base": 1.0}`, fixed hooks/memory, no behaviour carriage) | `chord_adapter.py:198–231, :265–283` | Deferred under §16.25.2 cluster deferral — recorded, not implemented |
| O-2 | Five additional cognition surfaces fabricate the same constants (`simulation/cli.py`, `tools/benchmark.py`, `tools/debug_personas.py`, `ui/persona_viewer.py`, `ui/cluster_viewer.py`) | grep `"base": 1` — adapter-adjacent `_adapt_persona`/`_adapt_cluster` helpers | Deferred; natural DP-6/M.5.5 candidates subject to the standing retirement principle (caller/purpose/connection analysis) |
| O-3 | `cognition/prompt_builder/verification.txt` pins the fabricated payload shape but has **no producer or test consumer** in code | grep `verification\.txt` — tree/doc references only | Inert historical artifact; amend only if a future test consumes it |
| O-4 | Governance-spec carriage is asymmetric: effective path populates from X.8 metadata families; IR path omits entirely | `m3-materialisation-analysis.md` finding 2; `chord_adapter.py` both builders | Decision D-5 (§8) — recommendation only, not implemented |
| O-5 | MP-6's envelope-hash caveat (`RuntimePersona` fields are hash inputs) is real but has **no production fixture impact**: the Batch-I/K.4 scena fixtures use external personas (no co-declaration), so `persona_effective_ir=None` and outputs are byte-identical; only newly co-declared files gain the embedded persona | Batch-I `TEST_CHORD` declares no persona; `test_external_persona_keeps_batch_i_payload_only_shape` asserts preservation | No governed digest refresh required for existing goldens |
| O-6 | `weights.dynamic_rules` remain inert by carriage (declared, cognition-carried, engine-unevaluated) — consistent with the M.3 finding that authored dynamic weights never reach a ranking surface | `weights/engine.py:120–147` consumes only flat `model.weights`; fixed +0.1 biases | Future cognition-engine activation concern (M.5.4-adjacent or later ruling); carriage now preserves them verbatim |

---

## 8. Decision Points for Tech-Lead Ratification

| # | Decision | Implemented position | Alternatives considered (and why rejected) |
|---|---|---|---|
| **D-2** | Behaviour trigger projection | `behaviour_config = {"active_modes": [declared mode names]}`; declared typed triggers remain cognition-carried; engine lists modes as active with `triggered_modes == []` | (a) Project `{type, threshold}` → `{risk_level: threshold}` — engine compares to a *string* `risk_level`, so modes would silently never trigger (deactivation); (b) carry empty per-mode rules `{}` — fabricates always-trigger semantics for high-risk-gated modes; (c) omit `behaviour_config` entirely — loses well-defined mode-name carriage. Evidence: no projection code exists repo-wide; no authoritative doc defines the shape; engine contract is string-equality (`behaviour/engine.py:72–81`). Activation of trigger evaluation belongs to a behaviour-activation ruling (M.5.4-adjacent), not materialisation. |
| **D-5** | Governance-spec parity for the IR path | **Not implemented** (scope discipline) — recommend mirroring the effective path's governance_spec using `PersonaIR.profile/identity/governance/compatibility` | Implement now (small, evidence-backed by M.3 finding 2) vs defer to an explicit ruling. Deferred: not in the authorised M.5.1 scope statement; recorded as O-4. |
| **D-x499** | Run-1 x499 contention classification | Contention (standalone green; identical-config rerun fully green; two-run chain recorded) | Treat as regression — rejected: not reproducible standalone, not present in rerun, no plausible mechanism from derivation changes (pure functions over declared source). |

---

## 9. Pause Statement

M.5.1 is complete, validated (unit / integration / golden / dark at minimum,
per the authorisation package), and documented. Per the M.5 authorisation:

> No stage may self-authorise the next. Pause upon completion for review.

**Paused.** Awaiting tech-lead review of this report, the validation artefacts
(`tests/results/HITL-3/Batch-M/testsuite-m5s1*.json`), and the §8 decision
points — in particular **D-2** (behaviour trigger carriage semantics) before
any advancement toward M.5.2.

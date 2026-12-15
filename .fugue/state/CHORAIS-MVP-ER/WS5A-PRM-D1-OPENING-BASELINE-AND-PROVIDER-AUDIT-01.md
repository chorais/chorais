# WS5A-PRM-D1 — Opening Baseline and Permitted-Surface Assessment (Phase P0 / Gate PR-G0 Determination)

- **Programme**: Chorais MVP Execution Realisation
- **Tranche**: CHORAIS-MVP-ER-01 (OPEN AND ACTIVE)
- **Workstream / Phase**: WS5-A, Single-Persona Realisation — Phase P0 of supplementary commission AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01
- **Governing instruments**: parent commission AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01; certified-surface disposition AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01 (D-2 narrow exception; D-7 implementation commencement); ADDENDUM WS5-A2-P-PROVIDER-AND-MATERIALISATION-01
- **Deliverable**: PRM-D1 (Opening Baseline and Permitted-Surface Assessment)
- **Gate determined**: PR-G0 (PR-G01..PR-G08) — determination: **PASS, subject to the structural constraint recorded in §3**
- **Executor**: Zed. **Authority**: figurativelycthulhu.
- **Recorded**: 2026-12-15. Baseline HEAD: `f5b027dd` (supplementary commission recorded verbatim).

## 1. Opening baseline

- Repository `chorais` at HEAD `f5b027dd71c40ebb628fb657e2a108fcb28565ad`; Fugue repository untouched. No behavioural modification has occurred under the supplementary commission; the only WS5-A tracked working-state additions are the interim drift ledger (§PR-G08) and this record.
- Working tree contains pre-existing unrelated churn (`chorais/web/static/_app/...` deletions/modifications; untracked `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-.../`). This churn is NOT Executor-produced and SHALL NOT be staged; all commits use explicit paths only.
- Tranche state confirmed through `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` and session log `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` (current through the supplementary-commission recording entry).
- Prior deliverables consumed by reference: `.fugue/state/CHORAIS-MVP-ER/WS5-A-OPENING-AND-AUTHORITY-RECONCILIATION-01.md` (WS5-A0, ACCEPTED), `.fugue/state/CHORAIS-MVP-ER/WS5A-P-PROVIDER-AND-MATERIALISATION-AUDIT-01.md` (PA-P/PM audit-level matrix and RC-WS5A-P-1..4 descriptions), `.fugue/state/CHORAIS-MVP-ER/D-REQ-1-CLOSURE-RECORD-01.md`.

## 2. Gate PR-G0 required findings (PR-G01..PR-G08)

### PR-G01 — Existing provider injection contract identified

The existing injection contract is a **duck-typed execution-context tier contract in `PersonaExecutor._resolve_provider`** (`chorais/runtime/persona_executor.py:1197-1237`):

1. **Tier-1** — `_context_override(context, "provider")` (`persona_executor.py:1368-1392`). Dict contexts are read at **top-level dict keys**: `context["provider"]` then `context["overrides"]["provider"]`; attribute-style contexts are read via `getattr(context, "metadata")` then `metadata["provider"]` / `metadata["overrides"]["provider"]`. Verified: a plain dict exposing only `{"metadata": {"provider": ...}}` does NOT resolve (`getattr(dict, "metadata")` returns `None`) and falls through to tier-4.
2. **Tier-2** — `_expansion_string(context, "provider")` (expansion metadata).
3. **Tier-3** — authored persona fields via `_extract_named_string(fields, "provider")` — BLOCKED BY AUTHORING CONTRACT (no `provider` key is authorable; Chord.g4 closed enums; RC-WS5A-P-1, audit record §Part A).
4. **Tier-4** — loud `PersonaExecutionError("Persona provider binding is missing")`. **No unconditional default tier exists.**

Tier-1 and tier-3 hits pass through `validate_registry_entry(construct_registry_entry(...))` boundary validation (`boundary="persona_provider_resolution"`).

Backend instantiation: the resolved NAME is supplied to `self._registry_hub.get_provider(name)` — the **ProviderBackend protocol** (`chorais/provider/backend/interface.py:71`: `invoke(request) -> ProviderResponse` plus `capabilities()`), invoked through `invoke_provider_backend` (legacy 2-arg fallback) and normalised by `_normalize_provider_response` (`persona_executor.py:1092`). **Admission runs FIRST** in `_invoke_provider` (`persona_executor.py:383-402`): `run_admission_gate_with_decision_log` precedes any delegation; a blocked provider raises `PersonaProviderError` (X9.E002 class preserved) with no fallback bypass.

Determination: provider injection exists as a **name-injection contract at tier-1**. The bridge MUST inject at this surface and never re-resolve (binding design constraint, audit record). Dict contexts are explicitly supported by `_ensure_metadata` (`persona_executor.py:1394-1412`, dict path `context.setdefault("metadata", {})`).

### PR-G02 — Existing default-resolution behaviour identified

- `PersonaExecutor` itself has **no default tier** — resolution ends in a loud tier-4 failure. A literal `"default"` string is NOT consumed by `PersonaExecutor`.
- The literal `"default"` alias is established at the **pinned canonical boundary**: `_to_persona_runtime_context` (`chord/bootstrap/run_chord.py:466-473`) builds `provider_bindings = {name: name for sorted scena-declared providers}` **plus `provider_bindings["default"] = provider_names[0]`** (first sorted provider).
- In-file precedent inside a permitted surface: `chorais/runtime/stage_executor.py:709-713` (tool stages) and `:988-992` (parallel tool rows) resolve `authored_provider or config.get("provider_id") or context.provider_bindings.get(tool_id) or context.provider_bindings.get("default") or "tool-provider"`.

Determination: the bridge resolves the alias **through this existing `provider_bindings` mapping at its own boundary** (mapping `"default"` → the actual declared name, per the pinned run_chord construction) and never passes a literal `"default"` onward. This satisfies PR-03/PR-04 without inventing a competing resolver (PR-15/PA-P15).

### PR-G03 — Existing provider tests inventoried

Verified by collection (2026-12-15; run results deferred to Phase P4):

| Population | Path | Collected |
| --- | --- | --- |
| PersonaExecutor unit | `tests/unit/test_persona_executor.py` | 8 |
| Provider adapter layer | `tests/unit/test_provider_adapter_layer.py` | 12 |
| HITL-3 persona resolution | `tests/test_hitl_3_batch_a_persona_resolution.py` | 15 |
| HITL-3 persona errors | `tests/test_hitl_3_batch_e_persona_errors.py` | 25 |
| HITL-3 provider contract | `tests/test_hitl_3_batch_m_provider_contract.py` | 8 |
| HITL-3 provider execution | `tests/test_hitl_3_batch_m_m5s3_provider_execution.py` | 23 |
| HITL-3 provider cluster path | `tests/test_hitl_3_batch_p_p2_provider_cluster_path.py` | 10 |
| Provider systems X286 | `tests/test_provider_systems_x286.py` | 24 |
| Persona cluster smoke | `tests/smoke/test_persona_cluster_integration.py` | 1 |

Broader regression baselines (unit 10,541 pass / 12 skip; dark 755/0; golden 740/1 with RC-WS3C-3; sanity 141/141; HITL-3 sentinel green) are recorded at WS5-A0 (`.fugue/state/CHORAIS-MVP-ER/WS5-A-OPENING-AND-AUTHORITY-RECONCILIATION-01.md`) and remain the standing baseline for P4.

### PR-G04 — Existing cognition response types inventoried

- **ProviderBackend contract**: `invoke(request) -> ProviderResponse` + `capabilities()` (`chorais/provider/backend/interface.py:71`).
- **ProviderResponse fields** (per construction in `_normalize_provider_response`, `persona_executor.py:1092-1124`): `provider_name`, `model_name`, `output_text`, `raw_output`, `metadata`.
- **Normalisation**: `_normalize_provider_response` accepts a `ProviderResponse` passthrough or a dict carrying a string `output`/`text` (missing → `ProviderNormalizationError`); unsupported types rejected. **Correction recorded**: `_interpret_provider_response` exists only as a docstring reference to deferred cognition-engine behaviour (`chorais/providers/completion_handoff.py:45`) and is NOT part of the PersonaExecutor contract; the operative mechanism is `_normalize_provider_response`. Any downstream artefact citing the former for the PersonaExecutor path SHALL use the latter.
- **Persona result**: `PersonaResult.output` is opaque text (`persona_executor.py:77`); provider/model identity carried in `provider_metadata`. **No schema validation occurs anywhere in the engine execution path** — the materialisation gap that gate PM-G1 addresses is confirmed.

### PR-G05 — Existing materialisation machinery identified

None enforced in the engine path (see PR-G04). Available for bridge-side reuse, unchanged:

- **IOValidator** — `cognition/io/validator.py` (real enforced schema primitives: types, required fields, multiplicity; per-persona via PersonaModel config io_schema keys; PM-08 compatible). Invoked NOWHERE in engine execution.
- **Pure observational primitives** (C-2 surfaces; NOT activated or mutated): `chorais/runtime/structured_consumption.py` — `strip_fences` (:88), `parse_leading_json` (:102), `classify_output` (:146). Reusable at the bridge with its own attribution.

### PR-G06 — IOValidator ownership and integration boundary verified

- `cognition/` is CIET domain (S1 crossing freeze; DP-1; DP-7 `_require_provider_binding` at `cognition/engine/runtime.py:689-704`; M-S9). WS5-A SHALL NOT modify anything under `cognition/`.
- Bridge-side cognition imports are established precedent in the permitted surface: `persona_executor.py:662` (`cognition.delegation`), `:820` (`cognition.engine.runtime`), `:898` (`cognition.delegation`).
- Determination per commission §8: IOValidator used **unchanged from the bridge** satisfies the governance boundary without a CIET act; no second validator is implemented (PM-19). If any future step requires modifying `cognition/`, work stops and the exact dependency is returned.

### PR-G07 — Existing schema-validation contracts identified

The only enforced schema-validation machinery is IOValidator (PR-G05/PR-G06). The observational structured-consumption primitives provide parsing/classification, not validation. No accepted runtime contract currently validates persona content shape — the bridge materialisation boundary (Phase P2) will compose `parse_leading_json` + IOValidator semantics with loud failure classification, per the binding design posture in the audit record.

### PR-G08 — Permitted implementation surfaces confirmed

Certified-surface schedule per disposition §3.3 (D-2), reconciled against the current repository and the interim drift ledger:

- **Pinned AND not permitted (never edit)**: `chord/bootstrap/run_chord.py`, `chord/bootstrap/chord_to_scena.py`, `chorais/scena/ast.py`, `chorais/scena/canonicalisation/api.py`, `chord/ir/builder.py`, `chorais/runtime/runtime_loop.py`, `chorais/runtime/executable_plan.py`, `chorais/runtime/context_builder.py`, `chord/ir/types.py`, `chorais/runtime/runtime_classes.py` (includes frozen `PersonaRuntimeContext` — cannot gain fields).
- **Pinned but permitted (drift-ledger row BEFORE each edit)**: `chord/ir/effective_builder.py` (digest `54cf3c69…`), `chorais/runtime/stage_executor.py` (`86f6dd2a…`), `chorais/runtime/persona_executor.py` (`f0588c91…`).
- **Unpinned permitted**: `chorais/runtime/scena_executor.py`, `chorais/runtime/scena_persona_builder.py`, `chorais/execution/admission_runtime.py`, `chord/conformance/dispositions.py`; additive tests and fixtures.
- **Ledger**: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01.md` established with zero drift rows; manifest `0cb17142…` (398 members); pre-edit lockdown 0 failures / 3 passes-adjusted / 404 protected (0F/3P/404, zero drift).

## 3. Structural finding: no provider backend materialises on the default canonical path

**Decisive Phase-P0 finding** (verified empirically; probes described in §5):

1. Scena `providers {}` entries land as **plain metadata dicts** in `RuntimeContext.provider_registry` (`chorais/runtime/context_builder.py:194-198`) and are **never materialised as backend instances anywhere**; `context_builder.py:275-277` uses `provider_id` keys only for EBC-1B validation. No config→instance factory exists on the canonical path.
2. The canonical loop carries **no provider backends to the persona bridge**: `PersonaRuntimeContext` has no provider-registry field (only `provider_registry_ref` string, `provider_bindings` name→name aliasing, `capability_profile.providers` names); `loop.run(context=persona_context, …)` (`chord/bootstrap/run_chord.py:874-880`). The context is frozen (`runtime_classes.py`) and cannot gain fields; it also **cannot be passed through `PersonaExecutor.execute`** (`_ensure_metadata` performs `setattr` on a frozen+slots dataclass → TypeError; verified).
3. The registry hub is supplied **only at construction**: engine facade `chorais/runtime/execution_engine.py:70-78` (`coerce_runtime_registry_hub(self.provider_registry)` → `PersonaExecutor(self.registry_hub)`); `ScenaExecutor` (`chorais/runtime/scena_executor.py:153-164`) likewise. The canonical bootstrap constructs `DefaultStageExecutor` with exactly 3 kwargs (`run_chord.py:806-814`); any new optional field defaults to `None` with no pinned-file edit.
4. `coerce_runtime_registry_hub` (`chorais/execution/compat/provider_registry_shim.py:279-455`) accepts a `RuntimeRegistryHub`, a hub-like object (providers/memory/safety attrs), an object with `get_backend` (→ `LegacyProviderRegistryShim`), or a `RuntimeRegistry` passthrough. **A plain dict FAILS** (`RuntimeRegistryProtocolError`). `chorais/providers/registry.py:64` `ProviderRegistry` IS RuntimeRegistry-conformant. `RuntimeRegistryHubBuilder` (`chorais/execution/admission.py:1223`) is reached only via `create_plugin_invocation_bridge` (`plugin_invocation_bridge.py:365-405`, env-gated I-11) and is not exposed to `DefaultStageExecutor`.

**Consequence**: in default canonical CLI runs, the bridge can obtain NO conforming provider instance through existing machinery. Self-materialising provider instances for declared names would be NEW instance-resolution machinery (PA-P15/PR-15 exposure) and is NOT authorised by this commission.

**Permitted evidence route** (within authorised surfaces): deterministic successful persona execution through the canonical loop SHALL be demonstrated with **test-side injection through a new OPTIONAL dataclass field on `DefaultStageExecutor`** (additive, default `None`; unpinned constructor surface), constructing `PersonaExecutor` over a `ProviderRegistry` (`chorais/providers/registry.py`) with a registered protocol-conformant `MockProviderAdapter` (`chorais/providers/mock_provider.py:15,48,40` — context-safe; the legacy `MockProviderBackend` requires `context.execution_id` and is unsuitable for dict contexts). The loop/stage-executor pathway remains canonical; E2E-P1/P3/P7/P8/P9 and T1/T4/T5/T7 remain satisfiable.

**Escalation**: any broader canonical-path provider-instance materialisation (config→instance factory, or authorable provider instance wiring) is a NEW mechanism requiring a separate Authority determination. This finding is carried forward for disposition in PRM-D12 (RC matrix) and the A-D14 completion recommendation.

## 4. Gate determination

| Finding | Result |
| --- | --- |
| PR-G01 | ESTABLISHED — tier contract, injection at tier-1 name surface, admission first |
| PR-G02 | ESTABLISHED — alias established at pinned boundary; resolved via existing `provider_bindings` mapping |
| PR-G03 | ESTABLISHED — inventories table §2; baselines per WS5-A0 |
| PR-G04 | ESTABLISHED — response types inventoried; `_normalize_provider_response` correction recorded |
| PR-G05 | ESTABLISHED — no enforced materialisation; IOValidator + pure primitives available unchanged |
| PR-G06 | ESTABLISHED — CIET ownership; bridge import precedent; no CIET act required on current evidence |
| PR-G07 | ESTABLISHED — IOValidator is the only enforced validation contract; bridge composes it |
| PR-G08 | ESTABLISHED — surface schedule reconciled; structural finding §3 recorded and carried to PRM-D12/A-D14 |

**GATE PR-G0: PASS.** Behavioural implementation may commence per commission §11 (Phase P1), within the surfaces of §PR-G08, with the §3 structural constraint binding on evidence design. No standing pause is touched; no XM8 drift has occurred.

## 5. Evidence provenance

Verification probes (session-local aids under `/tmp/ws5a-probe/`, outside the repository; findings restated above so this record is self-contained; probe files are not citable repository evidence):

- `probe_hub_chain.py` — `ProviderRegistry()` + `register_backend("mock-llm", MockProviderAdapter(default_output=…), identity_version="1.0")` → `coerce_runtime_registry_hub` → `PersonaExecutor` → `execute(PersonaIR(name="Analyst", version="1.0.0", cognition={}, config={}), {"prompt": "hi"}, {"provider": "mock-llm", "model": "mock-model"})` returned output with `provider_metadata {'provider': 'mock', 'model': 'mock-model', 'invocation_count': 1}` — full component chain works with dict-context tier-1 injection.
- `probe_prc_context.py` — frozen `PersonaRuntimeContext` through `PersonaExecutor.execute` raises TypeError in `_ensure_metadata` (frozen+slots setattr).
- `probe_providers.py`, `probe_runtime_view.py` — scena `providers {}` → `provider_registry` metadata dicts; chorus-body + providers block fails parse ("mismatched input near 'run'"); scena-direct authoring form works. Authoring-vocabulary facts remain governed by the audit record (RC-WS5A-P-1/2).
- `probe_stage_type.py` — persona stage view: `type='persona'`, `config['kind']='persona'`, invocation row `{'arguments': {'question': 'hi'}, 'kind': 'persona', 'source_order': 0, 'target': 'Analyst'}` (name-only target).

Cross-references: audit record `.fugue/state/CHORAIS-MVP-ER/WS5A-P-PROVIDER-AND-MATERIALISATION-AUDIT-01.md` (PA-P01..P16 audit-level matrix; RC-WS5A-P-1..4 authoritative descriptions — all preserved OPEN, none closed, merged or reassigned by this record); interim drift ledger `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01.md`.

## 6. Posture after PRM-D1

- Gate PR-G0 **PASS**; Phase P1 (carriage in `effective_builder.py`, then dispatch bridge in `stage_executor.py`) may commence, each preceded by a drift-ledger row.
- WS5-B NOT OPENED; WS-6 NOT OPENED; R-17 OPEN phased; C-7b OPEN (WS5-B reconsideration); C-8a/C-8b qualifications preserved; D-REQ-1 closure preserved; DOC-WT-006/DOC-TUT-009 EVIDENCE-PENDING.
- Thirteen standing pauses in force with the one narrow certified-surface exception (D-2). No remote push.

End of WS5A-PRM-D1.

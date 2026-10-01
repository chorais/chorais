# Batch M / M.3.0-G — Capability Gap Register

| | |
|---|---|
| **Tranche** | HITL-3 / Batch M |
| **Phase** | M.3.0 (read-only analysis — no mutations) |
| **Directive item** | M.3.0-G — Capability Gap Register |
| **Status** | COMPLETE — classification only; every entry requires tech-lead ruling before any action |
| **Purpose** | For every identified issue, classify the gap type and record evidence. **No fixes are proposed or executed here.** Dispositions appear only as classification fields; mutation candidates live in `m3-mutation-proposals.md`. |
| **Gap taxonomy** | Ownership Gap · Attachment Gap · Contract Gap · Integration Gap · Typing Gap · Provider Gap · Runtime Gap |

Each entry records: **ID · Class · Finding · Evidence (file:line) · Name/Semantic/Structural/Behaviour duplication? · Proposed class of disposition (not executed)**.

The duplication qualifiers follow the M.2.0-C convention: *Name duplication* (same name, different thing), *Semantic duplication* (same meaning, two carriers), *Structural duplication* (same shape, independent definitions), *Behaviour duplication* (same behaviour, two implementations).

---

## 1. Ownership Gaps

### CG-OW-1 — Cognition boundary: same field, two semantics (H4 split)
- **Class:** Ownership Gap (+ Semantic duplication)
- **Finding:** The Effective→Model transition has two adapters with different semantics. Path A (merged, lossy): `_persona_model_payload` (`cognition/registry/chord_adapter.py:40-50`) feeds the merged `effective.fields` into `PersonaModel.cognition` (:44) and hardcodes `config` (:45-48) — authored config keys are mislabelled as cognition. Path B (pure, lossless-for-primitives): `_persona_model_payload_from_ir` (:115-125) feeds pure `persona_ir.cognition` via the ratified R-G codec `value_ir_to_primitive` (`chord/ir/types.py:123-134`). Which adapter is the ratified engine boundary is **undecidable from code**.
- **Duplication:** Semantic — yes (same field name, two meanings). Name — no. Structural — partial. Behaviour — yes.
- **Disposition class:** merge-candidate / ratify-one-boundary *(proposal MP-1)*

### CG-OW-2 — Stub-universe PersonaModel shadows canonical PersonaModel
- **Class:** Ownership Gap (+ Name duplication, Structural duplication)
- **Finding:** `cognition/engine/__init__.py` is a self-declared stub module ("The implementations are stubs – methods simply raise NotImplementedError", docstring :3-10) carrying a frozen `PersonaModel` dataclass (:22-29) with **35 `NotImplementedError` occurrences (34 raise sites + 1 docstring mention)**. The canonical contract lives at `cognition/engine/contracts.py:19-30` (`PersonaModel` with `cognition: Mapping`, `config: Mapping`). Two same-named carriers exist; only the canonical one is fed by real adapters.
- **Duplication:** Name — yes. Structural — yes (field-compatible dataclasses). Behaviour — no (stubs raise).
- **Disposition class:** retire-shadow or explicit-quarantine *(proposal MP-3)*

### CG-OW-3 — Dual EffectiveIR cognition representation
- **Class:** Ownership Gap (+ Semantic duplication)
- **Finding:** `PersonaEffectiveIR` carries both `fields` (merged cognition+config, types.py:534) and `persona_cognition` (pure, types.py:536) with **no consistency mechanism**. Consumers pick arbitrarily: hydration consumes the pure surface (`hydration.py:734-737`), chord_adapter path A and `PersonaExecutor` consume the merged surface (`chord_adapter.py:44`; `persona_executor.py` field reads :623/:665 family).
- **Duplication:** Semantic — yes. Name — no. Structural — partial. Behaviour — yes (config-wins collision semantics on one, purity on the other).
- **Disposition class:** merge-candidate / split-documentation *(proposal MP-1)*

### CG-OW-4 — Boundary codec proliferation
- **Class:** Ownership Gap (+ Behaviour duplication) · Typing Gap
- **Finding:** The canonical ValueIR→primitive codec is `value_ir_to_primitive` (`chord/ir/types.py:123-134`, re-homed under Batch M R-G as the ratified cognition boundary). Multiple ValueIR→primitive flattening implementations exist across the tree (recorded in M.3.0-B as ≥6 reimplementations; exact inventory anchored in `m3-ownership-map.md` §3). Each reimplementation is a place where cognition-boundary semantics can drift independently.
- **Duplication:** Behaviour — yes. Name — no. Structural — partial.
- **Disposition class:** consolidate onto canonical codec *(no proposal executed in M.3.0; candidate for M.3.1+ under M-S8 proof)*

### CG-OW-5 — Authored cognition has no runtime consumer
- **Class:** Ownership Gap
- **Finding:** The single source of truth for authored cognition (`PersonaIR.cognition`, `chord/ir/types.py:476`; `ClusterIR.cognition`, :502) is never read as semantics by any chorais runtime executor. Terminal consumer: **None — orphaned** (`m3-ownership-map.md` §2 carrier table).
- **Duplication:** n/a (absence, not duplication)
- **Disposition class:** attach-consumer *(proposals MP-2/MP-6)*

---

## 2. Attachment Gaps

### CG-AT-1 — Executors synthesize empty cognition
- **Class:** Attachment Gap
- **Finding:** Every live executor path constructs persona/cluster IR with `cognition={}`: `ScenaExecutor._execute_node` (`chorais/runtime/scena_executor.py:736-742` PersonaIR, :747-753 ClusterIR), `ClusterExecutor._route_personas` (`chorais/runtime/cluster_executor.py:150-156`), `SutartiEngine` delegation (`sutarti/engine/runtime/engine.py:1545-1554`).
- **Evidence quality:** verified at all four sites.
- **Disposition class:** wire-authored-source *(proposals MP-2/MP-6)*

### CG-AT-2 — Hydration's cognition consumer is never fed in production
- **Class:** Attachment Gap
- **Finding:** `RuntimeHydrationLayer.hydrate` accepts optional `persona_effective_ir` (`chorais/runtime/hydration.py:645-652`) which is the sole feeder of `hydrate_persona_effective` → `RuntimePersona.cognition` (:724-749). The only production caller — `run_runtime_pipeline` (`chorais/cli/runtime_cli.py:318-322`) — **omits the kwarg** (:320), so `RuntimePersona` is never built in prod and authored cognition dies at the hydration seam (M.3.0-C seam S5).
- **Disposition class:** wire-caller *(proposal MP-6)*

### CG-AT-3 — Zero live import edges into `cognition/`
- **Class:** Attachment Gap
- **Finding:** All inbound import edges into the `cognition/` package originate from dead-host modules: `chorais/cli/cognition_commands.py`, `chorais/cli/cognition_integration.py`, `chord/cli_helpers/persona_resolver.py` — none of which is itself imported by any live surface (`m3-runtime-attachment-map.md` §2). Empirical: `chorais cognition` → `invalid choice`; `chorais/cli/main.py` has zero cognition references.
- **Disposition class:** retire-or-wire *(proposal MP-4)*

### CG-AT-4 — Envelope and executor are unconnected surfaces
- **Class:** Attachment Gap
- **Finding:** Runtime Path B (`chorais run` → hydration → `ExecutionEnvelope`, `runtime_cli.py:318-344`) stops at the envelope and never dispatches. Runtime Path A (`exec-scena` → `ScenaExecutor`) never consumes an envelope. Cognition is reachable from neither: envelope carries cognition only as hash inputs; executors synthesize `cognition={}` (CG-AT-1).
- **Disposition class:** bridge-decision *(governance question — see MP-2)*

### CG-AT-5 — Dormant hub-aware resolver
- **Class:** Attachment Gap
- **Finding:** `cognition/registry/resolve.py` implements stdlib resolution (:114-124 `_resolve_from_stdlib`) **and** a hub-aware path (:159-175 `_resolve_from_runtime_hub` → `_coerce_runtime_model` :277-286), but in production the hub's persona payloads are metadata-only `{name, version}` (`runtime_cli.py:158-159`), so the hub path has nothing cognition-bearing to coerce.
- **Disposition class:** feed-or-defer *(candidate under MP-2/MP-6 evidence)*

---

## 3. Contract Gaps

### CG-CO-1 — Envelope zoo with no unified contract
- **Class:** Contract Gap (+ Name duplication)
- **Finding:** "Envelope" names at least six live families: `NatosEnvelope`/`NatosEnvelopeV2` (`chorais/natos/`), `ExecutionEnvelope` (`chorais/runtime/envelope.py`), `ScenaExecutionEnvelope` (`chorais/scena/execution_envelope.py`), `GovernanceEnvelopeIR` (`chord/ir/types.py`), `ProviderBindingEnvelopeV1` (`provider_binding_v1.py:38-49`), and the cognition-side ECE builder (`cognition/e2e_envelope/ece_builder.py`, flow-contract set `fim/mpdc/dst/rdbc/ceps/ceg/qnc/pwi` :223-226). No unified envelope contract exists.
- **Disposition class:** **deferred** — R-4 remains in force (no envelope grammar/contract creation without future governance) *(MP-9 records deferral)*

### CG-CO-2 — Execution-Layer Enforcement Contract is design-status
- **Class:** Contract Gap
- **Finding:** `docs/design/cognition/execution-layer-enforcement-contract.md` is classified "DESIGN" (M.3.0-A contract review); its enforcement flow has no live implementation surface attached to cognition.
- **Disposition class:** defer / design-truthing *(M.5 documentation-truthing candidate, MP-7)*

### CG-CO-3 — Cognition determinism artifacts outside canonical families
- **Class:** Contract Gap
- **Finding:** The engine produces deterministic artifacts (`trace_hash`, `CognitionExecutionResult.trace.canonical_hash`, `engine/__init__.py:91-114`) but outside the canonical runtime determinism families (G-D1–D5 constraints, `m3-runtime-attachment-map.md` governance section). No contract maps engine trace hashes into the replay/canonicalization continuity contracts.
- **Disposition class:** defer-to-Batch-O / future-contract *(no M.3 action)*

### CG-CO-4 — Cognitive memory contract thresholds unenforced
- **Class:** Contract Gap
- **Finding:** The cognitive memory contract declares retention/scoping policies; no runtime enforcement point reads them (recorded in the M.3.0-A contract review; the engine's `EphemeralMemoryManager` is engine-internal).
- **Disposition class:** defer / design-truthing *(MP-7 family)*

### CG-CO-5 — Tool-use contract unwired
- **Class:** Contract Gap
- **Finding:** `cognitive-tooluse-contract.md` declares tool-use semantics; no live wiring connects runtime tool invocation to the engine's tool-use path.
- **Disposition class:** defer / attach-later *(governance question for post-M.3 phases)*

### CG-CO-6 — Persona behavioural invariants unenforced
- **Class:** Contract Gap
- **Finding:** `persona-behavioural-invariants.md` defines invariants with no live enforcement or conformance surface reachable from the chorais runtime (engine-side tests only).
- **Disposition class:** defer / design-truthing *(MP-7 family)*

---

## 4. Integration Gaps (from `m3-provider-authority-analysis.md` §6)

### CG-IN-1 — Provider declarations ≠ registered adapters
- **Class:** Integration Gap · Provider Gap
- **Finding:** Authored provider config (NodeIR :315 / ScenaIR :953 / ChorusIR :840) is never validated against hub-registered backends; `build_runtime_hub` hard-codes two CLI backends (`runtime_cli.py:151-153`). *(= GAP-1)*

### CG-IN-2 — Hydration disjoint from execution context
- **Class:** Integration Gap
- **Finding:** `RuntimeProviderInstance` (hydration.py:188-198) and `ExecutionContext.provider_context` (selection input, `provider_runtime.py:102-112`) never reconcile; capability binding (`provider_binding_v1.py:100-111`) has no production caller. *(= GAP-2)*

### CG-IN-3 — Dual provider declaration semantics
- **Class:** Integration Gap
- **Finding:** Row-12 R-C Hybrid: Map authored form canonical + legacy string hydration compatibility; providers declared on three carriers with no recorded cross-carrier canonicalisation owner. *(= GAP-3)*

### CG-IN-4 — Registry content entry-point-dependent
- **Class:** Integration Gap
- **Finding:** Provider availability is a property of the composition root, not the authored program (`runtime_cli.py:145-170` vs other entry points). *(= GAP-4)*

### CG-IN-5 — Policy is a hint, not an authority
- **Class:** Integration Gap · Provider Gap
- **Finding:** `provider-policy-contract.md` / `provider-routing-schema.md` have no live enforcement; only dormant `provider_hint` (`provider_binding_v1.py:100-111`) gestures at policy. *(= GAP-5)*

---

## 5. Typing Gaps

### CG-TY-1 — Boundary typing reimplemented per consumer
- **Class:** Typing Gap (+ Behaviour duplication)
- **Finding:** The ratified boundary type is `Mapping[str, Any]` primitives via `value_ir_to_primitive` (types.py:123-134; Batch M R-G). Independent flatteners bypass it (CG-OW-4 inventory), so the boundary type is not the single door into the engine.
- **Disposition class:** consolidate *(candidate, M-S8 proof required)*

### CG-TY-2 — Stub universe carries narrower/incompatible typing
- **Class:** Typing Gap
- **Finding:** Stub dataclasses in `engine/__init__.py` (e.g. `GovernanceContext` :42-46, `ExecutionContext` :49-59) reuse runtime-domain names with unrelated fields (M.0 misalignment N7, `engine/contracts.py:60/76` vs `scena/ingestion.py:37` / `execution_envelope.py:71`).
- **Duplication:** Name — yes. Structural — no.
- **Disposition class:** retire-shadow / rename-with-proof *(M-S8 applies; folded into MP-3)*

---

## 6. Provider Gaps

### CG-PV-1 — Parallel provider ABCs with no bridge
- **Class:** Provider Gap
- **Finding:** Cognition `LLMClient` ABC (`cognition/provider/base.py:17-27`, 8 clients via `dispatcher.py`) vs runtime `ProviderBackend` protocol (`chorais/provider/backend/interface.py`) + hub registry (`providers/registry.py:57-67`). No adapter exists; the dormant seam (M.3.0-C seam 1) is unwired.
- **Disposition class:** bridge-via-existing-seam *(MP-2)*

### CG-PV-2 — MPDC certification subsystem with no runtime consumption
- **Class:** Provider Gap
- **Finding:** `cognition/provider_certification/` (MPDC 1.0 — Multi-Provider Determinism Certification: `mpdc_certification_engine.py`, `MPDCFailureGate` `mpdc_failure_classifier.py:20-26`, 4×4 matrix `mpdc_provider_matrix.py:48-54`) certifies providers entirely inside the engine layer; the runtime registry/X.9 never consumes its results.
- **Disposition class:** classify-and-defer *(future governance; no M.3 action)*

### CG-PV-3 — Provider documentation aspirational
- **Class:** Provider Gap
- **Finding:** Five of six `docs/design/capabilities/providers/` documents describe policy/routing/pack/v2 surfaces with no live implementation (`m3-provider-authority-analysis.md` §8); only the hub-registry validation side of federation metadata is real.
- **Disposition class:** doc-truthing *(MP-7 family)*

---

## 7. Runtime Gaps

### CG-RT-1 — Persona cognition coverage is hash-only
- **Class:** Runtime Gap
- **Finding:** When hydrated, `RuntimePersona.cognition` reaches the envelope **only as a hash input** (`to_canonical_dict` → envelope hash, `hydration.py:575-586` family); the runtime `configuration` property **excludes** cognition (`hydration.py:264-280`). No semantic read of cognition exists anywhere in the envelope→execution path.
- **Disposition class:** semantic-consumption-decision *(governance; relates to CG-AT-4)*

### CG-RT-2 — `RuntimePersona` orphaned in production
- **Class:** Runtime Gap (+ Attachment Gap)
- **Finding:** The `runtime_persona` hydration path (K.4, `hydration.py:724-749`, :900-958) is fully implemented and tested but unreachable in prod because the sole production caller omits `persona_effective_ir` (`runtime_cli.py:320`). *(= CG-AT-2, runtime-side view)*

### CG-RT-3 — Stage/tool provider surfaces unwired
- **Class:** Runtime Gap
- **Finding:** The capability→tool mapping machinery (`capability_for_tool_id`, `provider_binding_v1.py` TOOL_CAPABILITY_IDS :10-13, function recorded in `__all__` :214-222) exists but no stage/tool invocation path consumes it in production (M.3.0-C runtime attachment walk).
- **Disposition class:** defer / wire-later *(future tranche)*

### CG-RT-4 — Orchestration ledger contradicts code
- **Class:** Runtime Gap (+ Documentation drift)
- **Finding:** `runtime_orchestration/` (45 modules, 11,347 LOC, 8 cloned 5-layer clusters, 1,662 green tests) is fully detached from the runtime, while ledger/docs claim integrations the code contradicts (M.3.0-E inventory, `m3-runtime-attachment-map.md`). All subsystems are protocol simulators (route records dicts; cycle execution increments a counter; OVC hardcodes flags).
- **Disposition class:** disposition-ruling-required *(MP-8 — tech-lead ruling requested)*

---

## 8. Register Summary

| Class | Count | IDs |
|---|---|---|
| Ownership Gap | 5 | CG-OW-1 … CG-OW-5 |
| Attachment Gap | 5 | CG-AT-1 … CG-AT-5 |
| Contract Gap | 6 | CG-CO-1 … CG-CO-6 |
| Integration Gap | 5 | CG-IN-1 … CG-IN-5 |
| Typing Gap | 2 | CG-TY-1, CG-TY-2 |
| Provider Gap | 3 | CG-PV-1 … CG-PV-3 |
| Runtime Gap | 4 | CG-RT-1 … CG-RT-4 |
| **Total** | **30** | (some entries cross-classified; counted once by primary class) |

**Register-wide constraints:**

- Every disposition above is a **classification**, not an executed or pre-approved action.
- All actionable entries route through `m3-mutation-proposals.md` and require M-S7 tech-lead approval; renames additionally require M-S8 ownership proof; any new structure additionally requires M-S10 gap proof.
- CG-CO-1 (envelope zoo) is explicitly **deferred** under R-4.
- Entries marked as recorded-from-M.3.0-A/B review (CG-CO-4 and the CG-OW-4 count) carry the sub-agent's verification status; exact line anchors for those live in the companion deliverables.

---

*Prepared by Zed (GC) — Batch M executor. M.3.0 read-only phase; no code, grammar, IR, registry, or contract surface was modified in producing this document.*
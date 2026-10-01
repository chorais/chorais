# Batch M / M.3.0-D — Provider Authority Analysis

| | |
|---|---|
| **Tranche** | HITL-3 / Batch M |
| **Phase** | M.3.0 (read-only analysis — no mutations) |
| **Directive item** | M.3.0-D — Provider Authority Analysis |
| **Status** | COMPLETE — evidence-anchored; no mutations performed |
| **Standing rules honoured** | M-S7 (pause before mutation), M-S8 (no rename without ownership proof), M-S9 (no silent semantic degradation), M-S10 (extension beats creation), C-Q1 (map-and-extend) |
| **Companion deliverables** | `m3-state-of-the-union.md`, `m3-ownership-map.md`, `m3-runtime-attachment-map.md`, `m3-capability-gap-register.md`, `m3-mutation-proposals.md` |

---

## 0. Executive Verdict — Who Actually Chooses Providers Today

There are exactly **two live provider-selection mechanisms** in the shipped runtime, and **one un-gated bypass**:

1. **Deterministic selection** — `select_provider` (`chorais/runtime/provider_runtime.py:102-112`): chooses a provider from the request's explicit `provider` key and the `ExecutionContext.provider_context` configuration only. Deterministic by construction ("Select the provider deterministically using request and context config only").
2. **Persona binding** — `PersonaExecutor._resolve_provider` (`chorais/runtime/persona_executor.py:623`) / `_resolve_model` (`:665`): context override → persona-IR-derived value → default chain, then X.9-gated invocation (`:328-338`) through the hub-backed adapter (`:379-381`) via `invoke_provider_backend` (`:395`).
3. **Cognition bypass** — `cognition/provider/dispatcher.py` (`resolve_provider_name` :20-30): CLI argument → `COGNITION_LLM_PROVIDER` env → config `provider` key → `"local"` fallback. **No registry, no X.9 gate, no policy, no binding contract.**

No router, no policy engine, no federation selector, and no registry-v2 selector participates in any live selection path. Provider **authority is exercised at the point of invocation, not by a central authority surface**.

---

## 1. Source-Document Location Note (Directive Correction)

The M.3 opening directive names the mandatory review inputs as:

- `docs/design/capabilities/providers/` — **exists**, contains 6 documents:
  `provider-federation-contract.md`, `provider-health-metadata.md`, `provider-pack-v1-design.md`, `provider-policy-contract.md`, `provider-registry-v2.md`, `provider-routing-schema.md`
- `docs/provider-integration/` — **does not exist**. The actual location is **`docs/design/provider-integration/`**, containing one document: `PROVIDER_INTEGRATION_ANALYSIS.md`.

Both locations were inventoried and reviewed. No provider-named design documents exist elsewhere in the tree.

---

## 2. Provider Surface Inventory (post-M.2.1 live state)

M.2.1 (R-E) already reshaped this domain; the analysis below reflects the **current** tree, not the M.0 snapshot.

| Surface | Location | Role | Status |
|---|---|---|---|
| `ProviderConfigIR` | `chord/ir/types.py:622-623` | Authored provider config value-map (`values: dict[str, ValueIR]`) | Canonical (AF-1) |
| `ProviderConfigEffectiveIR` | `chord/ir/types.py` alias block (post R-D P4.2: aliases to authored twins) | Effective twin — now a direct alias of `ProviderConfigIR` | Derived (alias) |
| `NodeIR.providers` | `chord/ir/types.py:315` | Per-node provider config map | Canonical carrier |
| `ScenaIR.providers` / `ScenaEffectiveIR.providers` | `chord/ir/types.py:953` / `:918` | Scena-level config map | Canonical / derived-alias |
| `ChorusIR.providers` / `ChorusEffectiveIR.providers` | `chord/ir/types.py:840` / `:860` | Chorus-level config map | Canonical / derived |
| `RuntimeProviderInstance` | `chorais/runtime/hydration.py:188-198` | Hydrated runtime provider instance (alias, name, config, ordering, adapter) | Runtime |
| `ProviderRegistry` (hub category) | `chorais/providers/registry.py:57-67` | **Live** backend registry (`BaseCategoryRegistry[ProviderBackend, ProviderBackendCapabilities]`, required metadata domains incl. `provenance_contract`, `governance_contract`) | **Live authority** |
| `ProviderRegistry` (ABC) | `chorais/execution/registry.py:125-135` | Legacy ExecutionEngine registry — docstring: *"deprecated:: Batch M (HITL-3, R-E) — Deprecated-by-contract: superseded by the hub-backed provider registry … migration surface: `chorais.execution.compat.provider_registry_shim`"* | Deprecated-by-contract (R-E) |
| Third `ProviderRegistry` (capabilities/versions, formerly `providers/version_negotiation.py`) | — | **Retired under M.2.1 R-E** — no `class ProviderRegistry` definition remains there (verified) | Retired |
| `ProviderRegistryRecordV1` | `chorais/runtime/provider_binding_v1.py:29-35` | Capability→provider binding record (`provider_id/name/version/capabilities/enabled/parameters`) | Live binding record |
| `ProviderBindingEnvelopeV1` / `ProviderBindingResultV1` | `provider_binding_v1.py:38-49` / `:56-59` | Binding envelope + result | Live |
| `DefaultProviderBindingV1.bind_provider` | `provider_binding_v1.py:100-111` | Capability binding with optional `provider_hint` | Live |
| `ProviderBackend` protocol | `chorais/provider/backend/interface.py` (imported `persona_executor.py:17`, `runtime_cli.py:35`) | Runtime backend protocol; invoked via `invoke_provider_backend` | Live |
| Cognition `LLMClient` ABC + 8 clients | `cognition/provider/base.py:17-27` + `openai/claude/gemini/ollama/vllm/local/azure` clients | Prompt-execution clients, engine layer | Live (engine-side only) |
| Cognition dispatcher | `cognition/provider/dispatcher.py:20-68` | Env/config-driven client construction | Live (bypass) |
| MPDC subsystem | `cognition/provider_certification/` (`mpdc_certification_engine.py`, `mpdc_failure_classifier.py:20-26`, `mpdc_provider_matrix.py:48-54`) | "MPDC 1.0: Multi-Provider Determinism Certification" — provider replay loops, drift analysis, 4×4 determinism matrix | Engine-side; no runtime consumption |
| `LLMProvider` (envelope record) | `chorais/natos/natos_envelope_v2.py:49-56` | Envelope-level provider+model record | Envelope |

---

## 3. Selection-Site Inventory (15 sites)

Every live location where a provider is chosen, resolved, gated, or projected:

| # | Site | Location | Mechanism | Gate |
|---|---|---|---|---|
| 1 | Deterministic selection | `provider_runtime.py:102-112` | request `provider` key + `provider_context` config | — (selection itself) |
| 2 | Provider invocation | `provider_runtime.py:240-250` | `invoke_provider`, `call_site="provider"` | **X.9** |
| 3 | Persona provider resolve | `persona_executor.py:623` | context override → persona IR → default | — |
| 4 | Persona model resolve | `persona_executor.py:665` | same chain for model | — |
| 5 | Persona provider invocation | `persona_executor.py:328-338` | `call_site="persona"`, category `providers` | **X.9** |
| 6 | Persona adapter lookup | `persona_executor.py:379-381` | `self._registry_hub.get_provider(name)` | hub |
| 7 | Persona on-the-fly registry record | `persona_executor.py:355-363` | `construct_registry_entry({"name", "version": "1.0.0", "model"})` | construction |
| 8 | Persona compatibility diagnostics | `persona_executor.py:370-377` | `evaluate_compatibility_for_resolution(provider, "1.0.0", "provider")` | diagnostics-only |
| 9 | Hub entry enforcement choke | `chorais/execution/hub.py:420-430` | "Central choke point for authoritative enforcement wiring … X.9 enforcement: first authoritative gate" | **X.9** (+X.8.2–X.8.7) |
| 10 | Envelope X.9 | `chorais/scena/execution_envelope.py:2159-2169` | `_run_x9_enforcement_for_envelope`, `call_site="envelope"` | **X.9** |
| 11 | Discovery entry-point X.9 | `chorais/execution/discovery.py:377-381` | `call_site="discovery"` | **X.9** |
| 12 | RegistryProvider scan X.9 | `chorais/execution/discovery.py:734-744` | `call_site="discovery"` | **X.9** |
| 13 | Loader discovery gate X.9 | `chorais/discovery_security_gate.py:495-499` | `call_site="loader"` | **X.9** |
| 14 | Envelope provider-chain projection | `chorais/cli/runtime_cli.py:567-585` | `_build_provider_chain` — projects `envelope.embedded_runtime_scena.providers` into `ProviderSelectionEvent(reason=f"alias:{alias}")` | projection only |
| 15 | Cognition dispatcher | `cognition/provider/dispatcher.py:20-30` | CLI arg → `COGNITION_LLM_PROVIDER` → config → `"local"`; `get_llm_client` :34+ reads per-provider env vars | **NONE** |

Plus one dormant binding path: `DefaultProviderBindingV1.bind_provider` (`provider_binding_v1.py:100-111`, hint-aware) — live code, but no production caller chains capability binding into persona/chorus execution (see GAP-2).

---

## 4. Authority-Chain Walk

```
AUTHORED .chord
  providers { … } on NodeIR (:315) / ScenaIR (:953) / ChorusIR (:840)
        │
        ▼  parse → lower
  ProviderConfigIR (types.py:622) ──alias──▶ ProviderConfigEffectiveIR (R-D P4.2)
  ScenaEffectiveIR.providers (:918), ChorusEffectiveIR.providers (:860)
        │
        ├──────────────────────────────┬──────────────────────────────────┐
        ▼ PATH A (envelope/hydration)   ▼ PATH B (executor binding)          ▼ BYPASS (cognition)
  RuntimeHydrationLayer.hydrate     PersonaExecutor._resolve_provider    cognition/provider/dispatcher.py
  (:653-663, providers first in     (:623) → context override →          resolve_provider_name (:20-30)
  fixed order providers→persona→    persona IR → default                 CLI → env → config → "local"
  safety→resources→transitions)     → X.9 gate (:328) → hub adapter      → get_llm_client (:34+)
  → RuntimeProviderInstance         (:379) → invoke_provider_backend     NO registry, NO X.9,
  (hydration.py:188-198, adapter    (:395) → ProviderResponse            NO policy, NO binding
  un-serialized :192)
        │                            │                                    │
        ▼                            ▼                                    ▼
  ExecutionEnvelope (embedded      ProviderResponse →                   PersonaModel.cognition
  runtime scena; provider chain    PersonaResult.provider_metadata      → CognitionEngineRuntime
  projected at runtime_cli.py:567  (:162-168)                           (engine-side LLM only)
  :585 — reason "alias:<alias>")
        │
        ▼
  Registry population: per-execution composition root
  build_runtime_hub (runtime_cli.py:145-170): fresh ProviderRegistry() (:151),
  backends "openai-gpt4" and "google" registered (:152-153);
  personas registered as {name, version} payload only (:158-159)
```

**Key structural facts of the walk:**

- **Registry population is per-execution and composition-root-dependent** — `build_runtime_hub` constructs a fresh `ProviderRegistry()` on every invocation and registers two hard-coded CLI backends. There is no persistent provider registry state.
- **Authored provider config never reaches the hub.** `ProviderConfigIR` values flow into `ScenaEffectiveIR.providers` and are hydrated into `RuntimeProviderInstance` records — but the hub's `providers` registry is populated independently by the composition root. The two populations never reconcile.
- **Two divergent consumption paths exist** (same as the M.3.0-C runtime split, applied to providers): the envelope path embeds hydrated provider instances and projects an alias-based selection chain for audit; the executor path resolves provider/model from context/persona and invokes through the hub. Neither consumes the other's provider decisions.
- **The X.9 gate is the only uniform control plane** — it governs persona, provider, envelope, discovery, and loader call sites. It does **not** govern the cognition dispatcher.

---

## 5. The Five Authority Answers (M.3.0-D requirement)

### 5.1 Who owns provider *registry* authority?

**The hub-backed `providers` category registry** (`chorais/providers/registry.py:57-67`), populated per-execution by composition roots (e.g. `runtime_cli.py:145-156`). The legacy ExecutionEngine ABC (`execution/registry.py:125-135`) is **deprecated-by-contract** under M.2.1 R-E (docstring records the ruling and the migration shim `chorais.execution.compat.provider_registry_shim`). The capabilities/versions registry (M.0 "R3") is **retired** — no `class ProviderRegistry` remains in `providers/version_negotiation.py` (verified).

### 5.2 Who owns provider *selection* authority?

**`select_provider`** (`provider_runtime.py:102-112`) — deterministic, derived only from the request and `ExecutionContext.provider_context`. It refuses to operate without a `ProviderContext` (`ProviderSelectionRuntimeError`, :107-111). No other selector is consulted.

### 5.3 Who owns provider *routing* authority?

**Nobody — no routing is live.** `provider-routing-schema.md` describes a routing schema, but no live selection path consults a routing surface. The closest live analogue is the envelope provider-chain *projection* (`runtime_cli.py:567-585`), which records `reason=f"alias:{alias}"` — an audit trail, not routing.

### 5.4 Who owns *dispatch* authority?

**Three runtime invocation surfaces, all X.9-gated:** persona (`persona_executor.py:328`), provider runtime (`provider_runtime.py:240`), envelope (`execution_envelope.py:2159`) — under the hub's central enforcement choke (`hub.py:420-430`). **The cognition dispatcher (`cognition/provider/dispatcher.py`) is a fourth dispatch surface with no gate at all.**

### 5.5 Who owns *persona* provider authority — is the persona the strongest override?

**Yes.** `PersonaExecutor._resolve_provider` (:623) / `_resolve_model` (:665) check the execution-context override first, then persona-IR-derived values, then defaults; the persona binding is the strongest live authoring-side signal that reaches a provider decision. It is nonetheless resolved per-executor and is invisible to the envelope path.

---

## 6. Gap Register (GAP-1 … GAP-5)

*(Classification only — dispositions are mutation candidates in `m3-mutation-proposals.md`.)*

### GAP-1 — Provider declarations are not adapters
Authored `providers { }` config (NodeIR/ScenaIR/ChorusIR) declares names and parameters, but nothing validates that a declared name corresponds to a registered `ProviderBackend`. The hub is populated independently (`runtime_cli.py:151-153` hard-codes two backends). Declarations and adapters live in disjoint worlds with no bridge check.

### GAP-2 — Hydration is disjoint from the execution context
Hydration produces `RuntimeProviderInstance` entries embedded in `RuntimeScena` (`hydration.py:188-198`, hydrated first in the fixed pipeline order :653-663), while selection consumes `ExecutionContext.provider_context` (`provider_runtime.py:102-112`). The hydrated provider state and the selection input state never meet; `DefaultProviderBindingV1` capability binding (`provider_binding_v1.py:100-111`) has no production caller linking it into either path.

### GAP-3 — Dual declaration (Row-12 residue)
Providers are declared on three carriers (node :315, scena :953, chorus :840) **and** in two authored forms: the ratified canonical Map form and the legacy string form accepted at the hydration boundary (Row-12 ruling, R-C Hybrid — contract-tested in M.1). Both remain part of the language surface by design; the gap is that no single semantic owner records how the forms canonicalise across the three carriers.

### GAP-4 — Registry content is entry-point-dependent
What the hub's provider registry contains depends entirely on which composition root builds it (`build_runtime_hub` registers `openai-gpt4`/`google`; other entry points may register different or empty sets). Provider availability is therefore an emergent property of the entry point, not of the authored program.

### GAP-5 — Policy is a hint, at best
`provider-policy-contract.md` and `provider-routing-schema.md` describe policy/routing semantics; the live selection mechanism implements none of them. The only policy-shaped live input is `provider_hint` on `DefaultProviderBindingV1.bind_provider` (`provider_binding_v1.py:100-111`) — and that path itself is dormant (GAP-2).

---

## 7. Cognition Bypass Verdict

**Cognition bypasses the entire provider authority stack.** The engine's provider path is:

- `resolve_provider_name` (`cognition/provider/dispatcher.py:20-30`): CLI argument → `COGNITION_LLM_PROVIDER` env → config `provider` key → `"local"`;
- `get_llm_client` (:34-68): constructs clients from per-provider env vars (`OPENAI_MODEL`, `AZURE_OPENAI_*`, `GEMINI_MODEL`, `ANTHROPIC_MODEL`, `COGNITION_LOCAL_MODEL`, `OLLAMA_*`, `VLLM_*`);
- clients implement the cognition-side `LLMClient` ABC (`cognition/provider/base.py:17-27`), which is **parallel to and incompatible with** the runtime `ProviderBackend` protocol (`chorais/provider/backend/interface.py`).

Consequences, evidenced:

- No X.9 gate applies to any cognition provider invocation (X.9 call sites enumerated in §3 contain none from `cognition/`).
- No registry participation: cognition never calls `ProviderRegistry.register_backend` or `RuntimeRegistryHub.get_provider`.
- No persona-binding participation: authored persona `providers`/`model` config (via `PersonaModel.config`) is not consulted by the dispatcher's resolution chain.
- No determinism certification crossover in the live sense: the MPDC subsystem (`cognition/provider_certification/`) certifies providers for the engine in its own terms but shares no surface with the runtime registry or X.9.
- Conversely, the runtime never sees cognition's provider usage: cognition LLM calls cannot appear in `ProviderSelectionChain` or provider audit surfaces.

This is the single largest **attachment gap** in M.3.0-C's attachment map: the dormant seam "wrap cognition LLM clients as `ProviderBackend` + `register_llm_backend`" (M.3.0-C, seam 1) would attach cognition to the runtime's authority stack **without creating any new structure** (M-S10 compliant — extension beats creation).

---

## 8. Documentation vs Reality

| Document | Claims / implied state | Live reality | Verdict |
|---|---|---|---|
| `docs/design/provider-integration/PROVIDER_INTEGRATION_ANALYSIS.md` | Fragmented provider domain; multiple registries | Accurate; now partially superseded by M.2.1 R-E actions (ABC deprecated, R3 retired) | **Accurate** (pre-R-E framing) |
| `docs/design/capabilities/providers/provider-registry-v2.md` | Registry v2 as target state | Live registry is the hub-backed category registry; v2 doc not reflected in code | Aspirational |
| `docs/design/capabilities/providers/provider-policy-contract.md` | Policy-driven provider selection | No policy engine in any live selection path | Aspirational |
| `docs/design/capabilities/providers/provider-routing-schema.md` | Routing schema | No live routing | Aspirational |
| `docs/design/capabilities/providers/provider-federation-contract.md` | Federation trust/selection | Federation metadata validated at registry loading (X.8.7, `hub.py:420-430` docstring) but no federation *selection* | Partially real (validation only) |
| `docs/design/capabilities/providers/provider-pack-v1-design.md` | Provider packs | No pack surface in live selection paths | Aspirational |
| `docs/design/capabilities/providers/provider-health-metadata.md` | Health metadata | Not individually re-verified in M.3.0-D | UNKNOWN (flagged for M.5 truthing) |

---

## 9. Interaction with M.2.1 Rulings (recorded, not re-litigated)

- **R-E** deprecated the ExecutionEngine `ProviderRegistry` ABC (docstring-recorded, `execution/registry.py:125-135`), unified `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1`, retired the R3 capabilities registry, and deleted the dead `provider_registry` field. All confirmed in the live tree (§2).
- **Row-12 (R-C Hybrid)** keeps Map-form authored declarations canonical with a contract-tested legacy string hydration path — carried into GAP-3.
- **AF-5** prohibits broad provider redesign in M.2; that prohibition carries into M.3.0 by inheritance — this analysis proposes nothing; it records.

---

## 10. Explicit Answers for the Mutation-Readiness Review (M.3.0-H feed)

1. *Who actually chooses providers today?* — `select_provider` for context-driven flows; persona binding (X.9-gated) for executor flows; env/CLI for cognition flows. No central authority surface exists.
2. *Is provider authority fragmented?* — Yes, but **stage-coherently** fragmented (M.0 O1): config-map → identity → binding → response each have live owners; the missing piece is a bridge from authored declarations to registered adapters (GAP-1) and from hydration to selection (GAP-2).
3. *Can cognition attach without redesign?* — Yes: the provider-backend seam (§7) plus executor injection are existing structures (M.3.0-C seams 1 and 2). No `ProviderIR`, no `ProviderRouter`, no new registry is required.

---

*Prepared by Zed (GC) — Batch M executor. M.3.0 read-only phase; no code, grammar, IR, registry, or contract surface was modified in producing this document.*
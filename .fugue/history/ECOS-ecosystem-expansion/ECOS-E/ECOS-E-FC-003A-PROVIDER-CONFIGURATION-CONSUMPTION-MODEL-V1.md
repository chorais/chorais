# ECOS-E-FC-003A — Provider Configuration Consumption Model v1

**Directive:** ECOS-E-FC-003A (Provider Configuration Consumption Assessment)

**Status:** ASSESSMENT COMPLETE — SUBMITTED FOR AUTHORITY REVIEW

**Classification:** Assessment · Consumption · Validation Preparation

**Authority:** figurativelycthulhu (directive issued 2026-11-05)

**Prepared by:** ECOS-E execution agent (assessment only; no implementation
authority exercised; no architecture authority exercised)

**Consumers:** ECOS-E-FC-003B · ECOS-E:8

**Date:** 2026-11-05

---

## §1 Purpose and Method

This artefact answers the FC-003A primary question:

> Can provider-declared configuration requirements flow from declaration to
> provider execution without architectural modification?

Method: mandatory-input consumption (FC-001; ECOS-E:6 report §6; ECOS-E:7
report §7; AI and Memory Provider Object Models v1; CED-18…21; PR-1/PR-2)
followed by four parallel read-only reconnaissance passes over the codebase
(declaration surfaces; admission/certification; hydration/runtime; observa-
tion/provenance). Every load-bearing citation below was personally verified
against the tree on 2026-11-05. Findings that contradict inherited ECOS-E:6
evidence are recorded explicitly in §8; no historical artefact was modified.

Implementation authority was explicitly withheld by the directive and was not
exercised. The end-to-end trace (§6) is simulated; no code was written.

## §2 Verified Evidence Base (personal spot-checks; file:line)

### §2.1 Declaration surfaces (requirements)

| Surface | Verified evidence | Carries requirements? |
|---|---|---|
| Bundle manifest `x10.provider.v1` | `ensemble/providers/schema.py:120-130` `ProviderMetadata` = schema_version/provider_id/display_name/version/`metadata`/capabilities/persona_compatibility/governance_compatibility/adapter; three free-form `metadata` maps (:156-158 top-level; :39-49 capabilities; :111-116 adapter) validated only as `Mapping`, values never inspected | Structural home exists; **unstructured only** — no config-requirements field by construction |
| Registry `metadata_extensions` | `chorais/providers/registry.py:294-342` — free-form value channel; **enforcing required-field precedent exists** (`security_contract` must expose `trust_level` :323-328; `governance_contract` must expose `risk_class`/`impact_class` :330-342, raising `ProviderMetadataError`) | Yes — typed-contract admission precedent, but for governance metadata, not provider configuration |
| Env-var "declaration" | `cognition/provider/dispatcher.py:16-30, 33-68`; `cognition/provider/ollama.py:28-32` — provider→env-var mapping exists **only implicitly inside dispatcher code**; no manifest declares which env vars a provider requires | Implicit code knowledge, not declaration content |

### §2.2 Value carriage

| Channel | Verified evidence | Status |
|---|---|---|
| **Scena `providers:` map (chord/scena)** | Grammar `chord/grammar/Chord.g4:385-387` (chorus), `:569-575` (scena, `scenaProviderEntry : mapKey COLON mapValue`), `:882-884` (node), `:942-944` (`mapValue`); parsed to `ProviderConfigIR` (`chord/ir/builder.py:666-671` chorus, `:776-779` scena; `chord/ir/types.py:622-623`); effective IR deepcopy (`chord/ir/effective_builder.py:2500` chorus, `:3225` scena) | **Values are consumed at hydration** — see §2.3. Refines the inherited "unconsumed" finding (§8) |
| **Runtime hydration consumption** | `chorais/runtime/hydration.py:821-897` `_hydrate_providers` (called from `hydrate()` :668): map form requires a `provider` key naming the backend (:840-856); **residual keys carried as the instance's runtime `config`** (:857-861); adapter resolved from hub (`hub.get_provider` :873); `RuntimeProviderInstance(alias, provider_name, config, ordering_index, adapter)` (:188-203, :880-886); `HydrationLogEntry` with provenance (:165-181, :888-896) | **Carriage mechanism EXISTS** — the pivotal finding of this assessment |
| RuntimeProviderInstance downstream | Repo-wide grep: `RuntimeProviderInstance` occurs **only inside `chorais/runtime/hydration.py`** (plus tests). Sole external consumer of embedded providers: `chorais/cli/runtime_cli.py:626-638` reads only `provider.provider_name` for replay-chain display; **`.config` and `.adapter` are consumed by nothing** | Carried but **terminates** |
| Invocation config source | `chorais/runtime/provider_runtime.py:137-141` `_build_provider_request` merges `provider_context.provider_config` + `request["provider_config"]` (:141); temperature/max_tokens consumed (:157-164). Scena-hydrated config never reaches this merge | Invocation is fed by execution-context config, not declarations |
| AST path | `chorais/scena/ast.py` contains **zero** occurrences of `providers` (verified by grep) — `ScenaAST.from_effective_ir` drops them; `cognition/registry/chord_adapter.py:297` converts effective IR → `ScenaAST` and thereby drops providers | AST/adapter path loses values (§8 correction of citation drift) |
| Env vars (working precedent) | `dispatcher.py:33-68` constructs clients **exclusively from `os.getenv` with hardcoded defaults**; wired only into the cognition CLI (`cognition/cli/main.py:52-56`); main runtime resolves **pre-constructed** backends (`chorais/execution/provider/execution_runtime.py:140-156`); zero `getenv` in `chorais/providers/` | Works; disconnected from runtime dispatch |
| Registration surfaces | `chorais/providers/ollama_runtime_transport.py:176-199` `register_ollama_production_provider(registry, name, endpoint, *, poster, timeout_seconds, metadata_extensions)`; `chorais/providers/external_adapter.py:20-33` `ExternalRuntimeProvider(..., endpoint_url, api_key)` plain attributes; `register`/`register_backend` `chorais/providers/registry.py:74-119` — `metadata_extensions` the only free-form channel | Values supplyable at wiring/registration time |
| Two-tier defaults | `chord/defaults.py:253-294` — keys governance/scena/chorus/memory/cluster/assembly/persona (:285-292, :296-309); **no provider section**. Routing mechanism for a new key exists (extraction + typed getter :326-356 + `chord/expander.py:45-103` + providers-category merge `chord/expansion/engine.py:385-392`) | Not routed today; extension mechanism exists (recorded as mechanism, not recommendation) |

### §2.3 Admission

| Item | Verified evidence |
|---|---|
| Admission checks today | Capabilities type check (enforcing, type-only) `chorais/providers/registry.py:282-288`; registration guards `chorais/registry/base_registry.py:386-430`; metadata-extensions validation (enforcing for trust_level/risk_class/impact_class) `registry.py:294-342`; entry diagnostics **diagnostic-only** (`base_registry.py:188-190`); version hardcoded `"1.0.0"` (`registry.py:259`); semver parse silently falls back (`registry_entry_boundary_adapter.py:450-460`) |
| Adapter config snapshot | `_extract_adapter_config` `chorais/registry_entry_boundary_adapter.py:486-494` snapshots the **full adapter config (incl. `endpoint_url`, `api_key` via `__dict__`) into the registry entry** — data present at the boundary, **never evaluated** |
| Natural home for validation | `ProviderRegistry._validate_metadata_extensions` is the per-category admission validator hook (abstract at `base_registry.py:347-349`) with an enforcing required-field precedent — the seam a configuration check would occupy |
| Certification engine | `chorais/providers/certification.py:22-278` — **zero references** from `providers/registry.py`, `registry/base_registry.py`, `execution/provider/execution_runtime.py`; reachable only via HTTP endpoints; and it certifies certificate artifacts (expiry/revocation/signature), not configuration values |
| AdmissionStage scaffold | `AdmissionResult`/`admit_candidate` (`chorais/execution/admission_stage.py:104-115`) — **zero call sites** outside the module (grep-verified); Stratum scaffold |
| Provider-configuration validator | **Does not exist.** Repo-wide grep for `validate_config`/`config_valid`/`admissible` finds no provider-configuration check anywhere |

### §2.4 Hydration and runtime state

| Family | Verified evidence |
|---|---|
| AI providers | Hydration mechanism exists and resolves scena declarations incl. residual config (§2.2). But: backends must already be **constructed instances** at dispatch (`execution_runtime.py:140-156`); construction is wiring-time (`OpenAILLMProviderBackend(transport=None)` `chorais/providers/openai_llm.py:20-24`; `register_ollama_production_provider` endpoint arg); **no mechanism injects hydrated config into construction or `ProviderRequest`** |
| Memory providers | `SQLiteMemoryBackend(db_path)` — path is a constructor arg (`chorais/memory/backends/sqlite_memory.py:15-22`); `FaissVectorMemoryBackend(embedding_fn=None)` (`faiss_vector_memory.py:15-25`); `InMemoryMemoryBackend()` no config (`in_memory.py:15-21`); wiring hardcodes (`scripts/regenerate_core_hashes.py:215-222` uses `SQLiteMemoryBackend(":memory:")`; `chorais/cli/runtime_cli.py:155-156`; `chorais/cli/exec_scena.py:76-77`); runtime resolution consumes only a backend **name** (`chorais/memory/runtime.py:42-73` — validate entry, shadow-mode compatibility gate, `registry_hub.get_memory_backend`); persona/scena declaration-driven rules ARE resolved (`memory/runtime.py:144-166`) but **backend construction parameters never are**; `MemoryGateExecutor` hardcodes `ttl_seconds=None` (`cognition/memory/memory_runtime_integration.py:108-118`, verified :115) |
| TTL (refinement) | `MemoryItem.ttl_seconds` (`cognition/memory/memory_item_schema.py:81`) has one conditional consumer — `MemoryVisibilityEnforcer.query_memories` (`filter_expired=True` default, calls `is_expired()` :109) — but it is production-unwired; no storage-engine expiry exists. "Never enforced" (inherited) refines to "consumable, production-unwired" |

### §2.5 Observation and provenance

| Provenance question | Observable today? | Evidence |
|---|---|---|
| Requirement origin | **YES** (chord-fragment granularity) | `origins` populated at lowering (`chord/lowering/scena_merge.py:107-208`) → `ScenaEffectiveIR.origins` (`chord/ir/types.py:913-917`) → `RuntimeScena.origins` (`hydration.py:689-693`) → `ExecutionEnvelope.origins` (`chorais/runtime/envelope.py:118, :182`); `HydrationLogEntry.provenance` (`hydration.py:165-181`, populated :888-896) |
| Value origin (env vs chord vs ctor arg) | **NO** | No record anywhere distinguishes value sources (grep `provenance`/`origin`/`source`) |
| Admission outcome | **NO** (scaffold only) | `admission_stage.py:104-115` unwired (§2.3) |
| Hydration outcome | **YES** (names + origins, never values) | Hydration log; injected metadata stripped at hydration per K.5/K.6 (`hydration.py:15-21`) |
| Provider selected | YES | `tool_invoker.py:181-187` (`{tool_id, provider_id}`), `:224-230` (`{backend_route, provider_id}`) — `backend_route` is an internal route string, not an endpoint URL (`provider_adapter.py:238-242`) |
| Construction outcome | YES | `ProviderInvocationEnvelope` (`provider_adapter.py:36-41`: success/latency/errors) |
| Secret exposure | Traces clean today; **latent pass-through surfaces exist** | `ExecutionEnvelope.environment` serialised verbatim (`envelope.py:194`); `provider_parameters` verbatim into `ProviderBindingEnvelopeV1` (`provider_binding_v1.py:51-52`); canonical serialiser pure pass-through (`runtime_classes.py:775-779, :841-853`); `get_provider_status` emits `endpoint_url` verbatim (`external_adapter.py:291-303`) |

## §3 DQ Findings

### DQ-CA-1 Provider Requirements

Requirements can be declared today **only as unstructured declaration
content**: the bundle manifest's three free-form `metadata` maps
(`ensemble/providers/schema.py:156-158, :39-49, :111-116`) or registry
`metadata_extensions`. A typed requirement schema (required fields, secret
fields, validation rules) would be **new declaration content** — reserved by
ADR-0101 §5.3 ("declaration content is reserved for future ADRs"), consistent
with the ECOS-E:6 DQ-C2 finding, which this assessment confirms. The
provider→env-var mapping is implicit in dispatcher code only — nothing
declares what a provider requires.

**Finding: declaration home exists (unstructured); typed schema is
ADR-reserved future content, not a wiring gap.**

### DQ-CA-2 Configuration Value Carriage

Current reality: scena `providers:` map values are **parsed, deep-copied into
effective IR, and consumed at hydration** into `RuntimeProviderInstance.config`
(`hydration.py:821-897`) — but terminate there (no downstream consumer,
grep-verified). Env vars work but only through the cognition CLI path,
disconnected from runtime dispatch. Constructor/registration args
(`register_ollama_production_provider`, `ExternalRuntimeProvider`) are the
values channel actually used by the ECOS-E:6 live validation. Chord defaults
carry no provider section (extension mechanism exists — recorded as mechanism,
not recommendation).

**Finding: a value-carriage channel exists end-to-end as far as hydration;
the carried values then terminate. Carriage is not the gap; forwarding is.**

### DQ-CA-3 Admission Validation

Can admission determine Required-Present / Required-Missing / Invalid /
Unknown using accepted structures? **The seam, the data, and the enforcing
precedent all exist; the check does not.** `_extract_adapter_config`
(`registry_entry_boundary_adapter.py:486-494`) already snapshots the full
adapter configuration into the registry entry without evaluating it;
`_validate_metadata_extensions` (`registry.py:294-342`) already enforces
required fields (`trust_level`, `risk_class`, `impact_class`) at the same
admission moment for metadata contracts. No provider-configuration validator
exists anywhere (grep-verified). The certification engine is unwired from
admission and certifies certificate artifacts, not configuration.
`AdmissionResult`/`admit_candidate` is unwired Stratum scaffold.

**Finding: natural home = YES (`_validate_metadata_extensions` hook at the
registration boundary); mechanism = ABSENT. A required-values check would be
new consumption logic in an existing seam — not new architecture.**

### DQ-CA-4 Hydration Consumption

**Verdict: hydration is ALREADY PRESENT BUT UNWIRED** — precisely one of the
two alternatives the directive posed. `chorais/runtime/hydration.py` (Batch I
/ Phase I.1; Batch M row-12 R-C Hybrid) resolves scena provider declarations,
including residual configuration maps, into `RuntimeProviderInstance`
(alias, provider_name, config, adapter) and logs the resolution with
provenance. Nothing consumes `.config` or `.adapter` downstream (grep: the
class occurs only inside `hydration.py`; the sole external reader of embedded
providers reads only `provider_name` for replay display,
`chorais/cli/runtime_cli.py:626-638`). For credentials/connection values
(AI) and db/index paths (memory), hydration is **absent entirely** — those
remain constructor-arg/wiring-time constants (§2.4). ADR-0101/0102
manifest→hydration remains doc-only, as the ADR reviews themselves record
("substrate-less today").

### DQ-CA-5 Configuration Provenance

Requirement origin is observable at chord-fragment granularity and flows to
the execution envelope; hydration outcome is observable (names + origins,
never values — injected metadata is stripped per K.5/K.6). **Value origin is
not recorded anywhere**, and admission outcome has no live record (unwired
scaffold). Secret material: traces carry only `tool_id`/`provider_id`/
`backend_route` today, and `api_key` is omitted from the external-provider
serialisation surfaces checked; but latent verbatim pass-through surfaces
exist (`ExecutionEnvelope.environment` `envelope.py:194`;
`provider_parameters` via `provider_binding_v1.py:51-52`), and trace
governance is post-hoc key-name detection that **collects violations without
removing the payload** (§8). Provenance-of-values would be new observation
content; nothing observed contradicts the accepted baseline.

### DQ-CA-6 Cross-Family Applicability

**A single pattern applies to both families.** AI and Memory providers share
identical shape: declaration-blind name-based resolution through the hub
(`hydration.py:873` for providers; `memory/runtime.py:42-73` for memory
backends), wiring-time constructor configuration, an unwired hydration layer,
the same `metadata_extensions` value channel, the same boundary-adapter
config snapshot, and the same absent validation. Family differences are only
in *which values* (endpoint/key vs db_path/embedding_fn) and *where
construction happens today* — not in mechanism. This independently confirms
the ECOS-E:7 §7 finding that FC-001 C2/C6 transfer to the memory family.

## §4 The Two Gaps

The assessment resolves the directive's framing question ("wiring or missing
baseline capability?") into **two precisely-bounded gaps, both wiring- or
mechanism-shaped**:

**G-1 — Admission Validation Hop (mechanism absent, seam present).**
No code determines whether a provider's required configuration values are
present, well-formed, or unknown. The data (adapter-config snapshot) and the
enforcing seam (`_validate_metadata_extensions` hook) already exist at the
registration boundary. Closing G-1 is new consumption logic inside existing
structures. Typed requirement *schemas* remain ADR-0101 §5.3-reserved
declaration content; a check can operate over unstructured declaration
metadata without them.

**G-2 — Hydration→Runtime Consumption Hop (mechanism present, wiring
absent).** `RuntimeProviderInstance.config` is produced and then consumed by
nothing; invocation config comes from execution context/request instead
(`provider_runtime.py:137-141`). Closing G-2 is forwarding wiring between two
existing structures. No new layer, no new registry-object class, no new
identity machinery.

Explicitly **outside** both gaps (reserved territory, unchanged by this
assessment): typed configuration-schema declaration (ADR-0101 §5.3 → future
ADR); secret channel/lifecycle (CR-005; ECOS-H trust territory).

## §5 Provider Configuration Consumption Model v1

| Stage | Owner (evidence) | State |
|---|---|---|
| **Requirements** | Provider declaration content — home: free-form manifest `metadata` / registry `metadata_extensions` (`schema.py:156-158`; `registry.py:294-342`); typed schema ADR-reserved | EXISTS (unstructured) |
| **Values** | Deployment — channels: scena `providers:` map (carried to hydration), env vars (CLI path only), registration/constructor args (wiring time) | EXISTS (multiple, non-uniform) |
| **Admission evaluation** | Admission boundary — data snapshot `_extract_adapter_config` (`registry_entry_boundary_adapter.py:486-494`); seam `_validate_metadata_extensions` (`registry.py:294-342`); **no configuration check** | **GAP G-1** |
| **Hydration** | Runtime hydration layer — `_hydrate_providers` → `RuntimeProviderInstance.config` (`hydration.py:821-897`) | EXISTS (unwired downstream) |
| **Runtime consumption** | Invocation path — consumes `provider_context.provider_config` + request config (`provider_runtime.py:137-141`); hydrated config **never forwarded** | **GAP G-2** |
| **Observation** | Hydration log (names+origins), selection events, construction envelope; value origin and admission outcome unrecorded; trace governance post-hoc detection-only | PARTIAL |

Ownership boundaries are exactly the three-way separation FC-001 recorded and
the authority accepted: **provider owns requirements · deployment owns values
· admission owns validation · runtime owns execution.** Every boundary in the
model maps onto an existing platform structure.

## §6 End-to-End Trace (simulated; proves the path)

Walk-through using the Ollama family (the ECOS-E:6 reference provider):

```
1  REQUIREMENT (provider-owned)
   Declared (today, unstructured): bundle metadata or metadata_extensions,
   e.g. {"requires": {"endpoint": "...", "model": "..."}}          [EXISTS]

2  VALUE (deployment-owned)
   Authored in scena providers map:
     ollama_main: { provider: ollama-backend,
                    endpoint: "http://localhost:11434",
                    model: "llama3" }
   Grammar Chord.g4:569-575 → ProviderConfigIR (builder.py:776-779)
   → ScenaEffectiveIR.providers deepcopy (effective_builder.py:3225) [EXISTS]

3  ADMISSION EVALUATION
   Adapter config snapshot captured unevaluated
   (registry_entry_boundary_adapter.py:486-494);
   no required-values check anywhere                               [GAP G-1]

4  HYDRATION
   _hydrate_providers (hydration.py:821-897): provider key names backend,
   residual keys → RuntimeProviderInstance.config; adapter resolved from
   hub (:873); HydrationLogEntry provenance recorded (:888-896)     [EXISTS]

5  RUNTIME PROVIDER
   GAP: RuntimeProviderInstance.config consumed by nothing (grep-verified);
   _build_provider_request instead merges provider_context.provider_config
   + request["provider_config"] (provider_runtime.py:137-141);
   backend was already constructed at wiring time                  [GAP G-2]

6  OBSERVATION
   Selection event {tool_id, provider_id} (tool_invoker.py:181-187);
   construction outcome (provider_adapter.py:36-41); hydration log
   names+origins; NO value origin, NO admission outcome             [PARTIAL]
```

The trace demonstrates: stages 1, 2, 4 and 6 exist today; the chain breaks at
exactly G-1 and G-2 — both joinable with wiring/mechanism inside existing
structures. **No stage requires an architectural modification to close.**

## §7 Answer to the Closure Question

> Can provider configuration be consumed end-to-end using the accepted
> baseline, or is additional baseline machinery required?

**Answer: NOT YET end-to-end — but the gap is WIRING, not missing baseline
capability.** No architecture failure and no representation failure exist.
The declaration home, the value-carriage grammar and hydration consumption,
the admission seam with captured data and enforcing precedent, and the
observation surfaces all exist within the accepted baseline. Two named hops
(G-1, G-2) are absent, and both are implementable within existing structures.

**Recommendation:** implementation work (successor FC-003B) **is justified**,
scoped as: (a) wire a configuration-admissibility check into the existing
`_validate_metadata_extensions` admission seam operating over declared
requirements; (b) forward `RuntimeProviderInstance.config` into the
invocation path; (c) record value-origin and admission-outcome provenance.
Typed configuration schemas and any secret channel remain **excluded** —
ADR-0101 §5.3 declaration-content reservation and CR-005/ECOS-H trust
territory respectively. This recommendation is evidence-based per the
directive's success criteria; the decision remains with authority.

## §8 Corrections and Refinements to Inherited Evidence

Recorded for reconciliation; no historical artefact modified:

1. **ECOS-E:6 §6.1 / FC-001 matrix C4 refinement:** "scena providers block
   parsed into IR but unconsumed" is true **only of the AST path**
   (`chorais/scena/ast.py` has zero `providers` references). The values ARE
   consumed at runtime hydration (`hydration.py:821-897`). C4's
   "NOT SUPPORTED (expressible, unconsumed)" therefore refines to
   "expressible, carried-to-hydration, unconsumed-at-invocation" — the C4
   result (NOT SUPPORTED as target model) is **unchanged**, because the
   invocation hop is still missing, but its rationale is corrected.
2. **Citation drift:** ECOS-E:6 cited "default binding `ast.py:318-319`" —
   not locatable in the current tree; the providers default binding is
   `chord/ir/types.py:918` (`default_factory` empty map). Minor grammar
   offsets: `chorusProvidersBlock` at Chord.g4:385-387 (prior 383-385).
3. **Trace governance correction:** ECOS-E:6 recorded that the structural
   check "raises `TraceGovernanceViolation`". Verified: `_check_structural`
   **appends** violations to a report (`trace_governance.py:227-253`); a
   flagged event remains in the trace with payload intact. Detection-only
   stands; "raises" does not.
4. **Dispatcher refinement:** ECOS-E:6 treated the dispatcher as a provider
   construction path; verified it is env-driven and wired **only into the
   cognition CLI** — the runtime dispatch chain never calls it.
5. **TTL refinement:** "declared-but-unconsumed" refines to "consumable via
   `MemoryVisibilityEnforcer.query_memories` (default filter), production-
   unwired; `MemoryGateExecutor` hardcodes `ttl_seconds=None`"
   (`cognition/memory/memory_runtime_integration.py:108-118`).
6. **Tool-path redaction exists** (completing, not contradicting, ECOS-E:6):
   `DefaultToolGovernanceEnforcer._apply_redaction`
   (`chorais/runtime/tool_governance.py:223-228`) — key-name-based,
   config-supplied, **empty by default**.

## §9 Success Criteria Check

- Complete configuration consumption path identified — **YES** (§6 trace;
  two gaps precisely bounded).
- Ownership model for requirements/values/admission/runtime evidenced —
  **YES** (§5; matches the authority-accepted FC-001 separation).
- Recommendation on whether implementation work is justified — **YES**
  (§7: FC-003B justified, wiring-scoped, exclusions stated).
- Assessment only; no implementation, no architecture change — **CONFIRMED**.

## §10 Successor Routing

- **ECOS-E-FC-003B** (Provider Configuration Consumption Implementation) —
  primary consumer; inherits §4 gap definitions, §5 model, §7 scoped
  recommendation and exclusions, §8 evidence corrections.
- **ECOS-E:8** (Reference Memory Providers) — inherits §5 model and DQ-CA-6
  cross-family finding; the memory-family configuration demonstration
  (C2/C6) should exercise the same seams G-1/G-2 name.
- Authority review of this model may dispose the FC-003A concern; no
  disposition is self-authorised here.
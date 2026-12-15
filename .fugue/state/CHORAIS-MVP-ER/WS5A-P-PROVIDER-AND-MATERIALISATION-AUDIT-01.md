# WS5A-P-PROVIDER-AND-MATERIALISATION-AUDIT-01

| Field | Value |
| --- | --- |
| Parent commission | AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01 |
| Governing addendum | ADDENDUM WS5-A2-P — Provider Injection, Cognition Configuration and Persona Response Materialisation (`WS5-A2-P-PROVIDER-AND-MATERIALISATION-01`) |
| Programme / Tranche / Phase | Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 (OPEN AND ACTIVE) / WS5-A Single-Persona Realisation |
| Record class | Working-State record (`.fugue/state/CHORAIS-MVP-ER/`) per commission §17 |
| Executor / Authority | Zed / figurativelycthulhu |
| Date | 2026-12-15 |
| Baseline | Chorais main `67f89cd7`; working tree unchanged by this audit (read-only) |
| Deliverables covered | P-D1 (Part A audit), P-D3 (authorability matrix), P-D5 (materialisation audit), P-D2/P-D6/P-D7 (design recommendations — recommendations only, Authority-reserved items flagged), P-D12 (residual concerns, partial) |
| Posture | Read-only audit and design recommendation per addendum §3 ("Before behavioural modification") and §13. No certified surface modified. No behaviour changed. No drift rows created. No remote push. |

---

## PART A AUDIT (P-D1) — Provider Machinery Inventory

### A.1 Provider resolution precedence — existing implementation

`PersonaExecutor._resolve_provider` (`chorais/runtime/persona_executor.py:1197-1237`), verified this session:

| Tier | Surface | Locator | Registry-validated |
| --- | --- | --- | --- |
| 1 | Execution-context override — `context.metadata["provider"]` or `context.metadata["overrides"]["provider"]` (dict-context equivalents supported) | :1368-1392 | Yes (`construct_registry_entry` / `validate_registry_entry`, :1200-1212) |
| 2 | Expansion configuration — `context.metadata["expansions"][i]["provider"]` or `["provider_config"]["provider"]` | :1316-1345 | No (resolved later through registry lookup) |
| 3 | Authored persona fields — merged `cognition` + `config` fields, key `"provider"` (StringIR or `key`/`value` entry) | :1347-1366, :1218-1233 | Yes (:1221-1232) |
| 4 | — none — | :1234-1237 | Loud failure: `PersonaExecutionError("Persona provider binding is missing")` |

Model resolution (`_resolve_model`, :1239-1252): identical tiers 1-3, then fallback to the literal model name `"default"`. **No provider-name default exists anywhere** — only the model-name `"default"` fallback.

Reconciliation with addendum §4 proposed precedence:

| Addendum tier | Existing reality |
| --- | --- |
| Explicit authorised Chord-authored provider binding | Tier 3 exists at runtime but is **BLOCKED BY AUTHORING CONTRACT** (§A.3 below) |
| Explicit execution-context provider override | Tier 1 — exists |
| Accepted persona configuration | Tier 3 — exists (unreachable by authoring today) |
| Accepted system default | Tier 2 (expansion config) is the existing system-level selection surface; there is **no unconditional default** — absence is loud failure, which satisfies addendum tier 5 ("Explicit failure where no eligible provider exists") |
| Explicit failure | Exists (:1234-1237) |

**No implicit fallback bypasses admission**: `_invoke_provider` runs `run_admission_gate_with_decision_log` FIRST on whatever name resolution produced (:383-400), before delegation consult, registry lookup and adapter invocation. X9.E002 (`ADMISSION_AUTHORIZATION_CODE`, `chorais/execution/admission_contract.py:29`) fires when a governed persona requests a provider outside its allowlist.

### A.2 Provider injection architecture (PA-P04, PA-P05, PA-P15)

- The cognition engine receives its provider **by name** and resolves the adapter exclusively through `self._registry_hub.get_provider(provider_name)` (:443-451); unknown provider → loud `PersonaProviderError` ("adapter lookup failed"). No provider implementation is referenced by the engine: **zero provider-name literals** (`ollama|openai|lmstudio|vllm`) exist in `persona_executor.py` (verified by grep this session). PA-P05: PASS at audit level.
- Request construction: `_to_provider_request` (:994-1043) builds the typed `ProviderRequest` (`chorais/providers/models.py:116`); invocation via `invoke_provider_backend(adapter, request, strict_response=False)` (`chorais/provider/backend/interface.py:71-122`). `strict_response=False` permits legacy dict backend responses, which `_normalize_provider_response` (:1092-1123) then converts — malformed shapes still fail loudly (`ProviderNormalizationError`, :1103, :1123).
- Second-resolver risk (PA-P15): the canonical resolver is `_resolve_provider` alone; the registry hub is the only adapter-resolution point. The WS5-A dispatch bridge MUST NOT re-implement resolution — it must inject at the tier-1 context surface and delegate. This is a binding design constraint for the bridge (D2 design).
- Mock/injectable posture: `chorais/execution/mock_engine.py` (`MockProviderBackend`, `MockProviderRegistry`, `MockExecutionEngine`), `chorais/providers/mock_provider.py`; injection precedent `tests/unit/test_persona_executor.py` (hub coerced via `coerce_runtime_registry_hub`, `chorais/execution/compat/provider_registry_shim.py:279`). Real transport remains registry/backend content and default OFF (DP-7 unchanged).

### A.3 Accepted Chord provider fields (P-D3 authorability matrix)

Verified against `chord/grammar/Chord.g4`:

| Authoring surface | Provider-authorable? | Evidence |
| --- | --- | --- |
| `persona > cognition {…}` | **NO** — closed alternation of 26 named fields (`personaCognitionField`, Chord.g4:45+); no `provider`/`model` field | Grammar enumeration |
| `persona > config {…}` | **NO** — closed alternation of 12 named fields (`personaConfigField`, Chord.g4:228+) | Grammar enumeration |
| Execution-context metadata (tier 1) | Runtime surface only — no Chord syntax required; injectable by the WS5-A bridge from permitted surfaces | :1368-1392 |
| Expansion configuration (tier 2) | Composition/expansion machinery surface (`metadata.expansions`), not persona-authorable | :1316-1338 |
| Scena `providers {}` block | Declares the provider registry (`build_runtime_context` step 6, `chorais/runtime/context_builder.py:62-63,195-197`; step 9 validates references :261-282) — declares available providers, does not bind a persona to one | context_builder.py |
| Scena persona invocation args (`scenaInvocationArgs`, existing syntax, no grammar change) | **Untaken option** — could carry a provider binding as new runtime semantics on an existing surface; requires Authority adjudication per parent commission §6 before any implementation | Chord.g4:543 |

**PA-P03/PA-P07 authoring-tier determination: BLOCKED BY AUTHORING CONTRACT** for tier-3 authoring (PA-P16 residual concern recorded, §R below). Per addendum §5 gate rule, this is not a PASS for those authoring tiers; the runtime tiers (1/2) remain fully implementable within authorised surfaces.

### A.4 Canonical-path wiring constraints

- `DefaultStageExecutor` is a dataclass constructed in pinned `run_chord.py:225` with exactly three kwargs — the bridge receives the PersonaExecutor (and any provider hub) via **new optional fields with defaults** (established WS5-A carriage design).
- `PersonaRuntimeContext` (`chorais/runtime/runtime_classes.py:204`, pinned) cannot gain fields; provider routing must travel through context `metadata` (tier-1 keys) — which the bridge constructs.
- CIET context (per Authority): the top-level `cognition/` package is the CEIT-implemented, CIET-verified cognition engine (`.fugue/project-roadmap.md:71,101-107`, Arc 2; latest records `.fugue/history/CIET-2.10/`). Binding CIET-era contracts observed this session: **S1 crossing freeze** (engine emits plain-dict contracts, never imports chorais at the engine core — `cognition/engine/runtime.py:666-678` docstring), **DP-1** (engine constructs requests/interprets responses; host owns provider execution via `invoke_provider`), **DP-7** (routing remains host-owned execution metadata — "cognition neither selects nor defaults providers", `_require_provider_routing`, `cognition/engine/runtime.py:689-704`), **M-S9** (loud shape validation). WS5-A Part B must not modify engine internals; enforcement wiring belongs on the chorais side of the seam (authorised WS5-A surfaces).
- Import direction: chorais→cognition imports are established precedent (`persona_executor.py:662,820,898`), so chorais-side reuse of engine validation primitives is architecturally consistent; the reverse import at the engine core remains prohibited.

---

## PART B AUDIT (P-D5) — Persona Materialisation Inventory

### B.1 Interpretation stages that exist today

| Stage | In-process canonical path | Delegated path (ADR-0092 seam) |
| --- | --- | --- |
| Raw provider response | `ProviderResponse.output_text: str` (`providers/models.py:176`) | host transport dict `{provider_name, output_text, model_name, metadata}` |
| Parsed response | **None** — output consumed as opaque text | `_interpret_provider_response` (`cognition/engine/runtime.py:555-584`): loud shape validation of the response contract (M-S9) → `{output, provider{…}}` — contract-level, not content-schema |
| Schema-validated response | **None enforced.** Observational only: `structured_consumption.py` (six-class container taxonomy, leading-JSON parse, declared-field present/partial/absent — explicitly "never gate, block, reject, or alter", ruling C-2); `output_conformance.py` (HITL-3 Batch N N4, consumer-side reporting only) | Engine `IOValidator` (`cognition/io/validator.py`) exists with REAL loud enforcement primitives (typed fields string/number/integer/boolean/object/array/null; required flags; multiplicity min/max; raises `SchemaViolation`/`IOConstraintViolation`/`MultiplicityViolation`) — **but is invoked nowhere in engine execution** (verified by grep: no call sites outside the module) |
| Persona-specific result | `PersonaResult(output: str, memory_written, safety_violations, provider_metadata, logs)` (:77-82, :208-214) | `PersonaExecutionResult.output_payload: Mapping` (`cognition/engine/contracts.py:100-106`) |
| Canonical runtime result | StageResult mapping — the WS5-A dispatch-bridge work (D2 design) | delegation response envelope → `_dematerialise_delegation_response` (:896+) |
| Published composition output | WS-3 binding model (accepted WS3-A/B/C/D contracts) | same |

### B.2 Key audit findings

1. **The only existing enforced persona-content-schema validator is `IOValidator` — implemented, loud, typed, per-persona-model — and currently unwired.** Its schema source is `PersonaModel.config["io_schema" | "required_output_fields" | "io_multiplicity"]` — a per-persona model config, which directly supports the addendum's persona-specific-schema requirement (PM-08) and common-envelope/objective (§7).
2. **The C-2 observational ruling covers the structured-consumption/conformance surfaces** (`structured_consumption.py`, `output_conformance.py`, and the engine's IO CONTRACT prompt projection — `cognition/provider/render.py:18-19` "Advisory conformance framing only (C-2 ruling)"). The addendum's enforced-failure requirements (PM-03..05, §9) therefore cannot be satisfied by "activating" those observational surfaces in place; enforcement must be introduced as a governed persona-materialisation boundary at the WS5-A dispatch bridge, with its own attribution — not by mutating the observational surfaces' posture.
3. **Deterministic parse primitives are reusable as-is**: `parse_leading_json` / `classify_output` / `strip_fences` (`chorais/runtime/structured_consumption.py:88-189`) are pure, deterministic functions — reuse for parsing is consistent with their observational posture because the WS5-A bridge applies the *enforcement decision* at its own boundary.
4. **IOValidator reuse direction**: chorais→cognition import is established precedent (:662, :820); reusing `cognition.io.validator` primitives from the chorais-side bridge is reuse ("Reuse of existing response validation", addendum §13 Permitted), not a second materialisation engine (PM-19 satisfied by single-primitive reuse).
5. **Schema sourcing** (addendum §8 sources): existing PersonaIR configuration — **NO** (`io_schema` is not in the closed grammar enumerations, §A.3); existing cognition configuration — engine-side `PersonaModel.config` only on the delegated path; **the only non-language surface is a governed execution-context contract** (same tier-1 metadata channel as provider injection). No new Chord schema-declaration syntax is proposed or authorised.
6. **Envelope mapping (P-D6 recommendation)**: reuse-first. `PersonaResult.provider_metadata` already carries provider/model identity (PA-P12 engine-level); context `metadata["persona"]` carries authored name/version/profile (:234-238). The addendum's conceptual envelope maps onto existing structures as: persona identity (existing), status (derivable from StageResult error/refusal mapping at the bridge), content (parsed structured payload where schema-supplied; raw output text otherwise — the accepted PM-18 fallback), schema (id/version attribution carried when a schema is supplied). **No new frozen result envelope is introduced**; a new frozen shape remains Authority-reserved (addendum §13).
7. **Failure semantics (P-D7 recommendation)**: at the bridge boundary, when a schema is supplied — invalid JSON → explicit materialisation failure; missing required field / wrong type → explicit validation failure (IOValidator semantics); optional-field absence → contract-defined allow; provider refusal / governance refusal / provider timeout → preserved as execution/refusal failure, never materialised as success (existing refusal contracts, PA-13/PA-14). No repair, retry or coercion — `repair_probe` remains observational and unused for recovery, consistent with its documented semantics.

### B.3 P-D7 persona-specific schema design (recommendation, not implementation)

- Schema channel: governed execution-context key on the tier-1 metadata surface (e.g. a persona-materialisation contract entry carrying `schema_id`, `schema_version`, `io_schema` body) — supplied by the bridge from the scena/execution contract, never from a new Chord declaration.
- Two personas with different schemas (PM-08): supported independently because the contract is per-execution/persona, demonstrated through separate single-persona executions (E2E-P4 posture).
- Attribution: `schema` identity/version recorded in the materialisation provenance alongside provider identity (PM-11/PM-12).
- No-schema default (PM-18): existing opaque-text contract byte-identical — forward-only, no behaviour change for existing personas.

---

## RESIDUAL CONCERNS (P-D12, partial — for the final addendum package)

| ID | Concern | Proposed destination |
| --- | --- | --- |
| RC-WS5A-P-1 | Provider/model **authorability gap** — Chord cannot author a cognition provider binding (closed field enumerations); runtime tiers 1/2 exist. Candidate smallest mechanism if later authorised: persona invocation args (existing `scenaInvocationArgs` syntax, new semantics) — no grammar change required | Chord language evolution (same destination family as RC-WS4-1); requires separate Authority adjudication per parent commission §6 |
| RC-WS5A-P-2 | Persona-specific **schema authorability** — no Chord surface can declare `io_schema`; the governed execution-context contract is runtime-side only | FCQR Stream G / persona-contract evolution; separate Authority |
| RC-WS5A-P-3 | **IOValidator engine wiring** — the engine's enforced validator is unwired in engine execution; wiring it inside `cognition/` is CIET-domain authority, outside WS5-A surfaces | Cognition-engine (CIET successor) domain; recorded, not actioned by WS5-A |
| RC-WS5A-P-4 | Model-name `"default"` fallback (:1252) is a literal default at audit level; PA-P06 default-selection evidence will use the expansion-config tier; whether the literal `"default"` model name requires governance treatment is deferred to the P-D4 precedence test report | WS5-A implementation acceptance (P-D4) |

## PA-P checklist — audit-level determinations (test-evidence items deferred to implementation)

| ID | Determination | Basis |
| --- | --- | --- |
| PA-P01 | PASS (audit) | §A.1-A.2 |
| PA-P02 | PASS (audit) — accepted Chord provider fields: none; authoring gap recorded | §A.3, RC-WS5A-P-1 |
| PA-P03 | SPLIT — runtime carriage implementable (tier-1/2); authored-field carriage BLOCKED BY AUTHORING CONTRACT | §A.3 |
| PA-P04 | Design-ready — explicit injection via tier-1 context metadata at the bridge; no engine hard-coding | §A.2, §A.4 |
| PA-P05 | PASS (audit) — zero provider literals in the engine | §A.2 |
| PA-P06 | Deferred to implementation test (expansion-config tier) | §A.1, RC-WS5A-P-4 |
| PA-P07 | SPLIT — same authoring boundary as PA-P03 | §A.3 |
| PA-P08/P09/P10/P11 | Implementation test evidence required | existing loud failure + admission-first order verified at audit level |
| PA-P12 | Engine-level PASS; stage-level attribution is WS5-A bridge work | §B.2(6) |
| PA-P13 | PASS (audit) — refusal/error contracts preserve failure loudly | §A.1-A.2, §B.2(7) |
| PA-P14 | Deferred to regression gate WS5-A10 | — |
| PA-P15 | PASS (design constraint recorded: bridge must not re-resolve) | §A.2 |
| PA-P16 | OPEN — RC-WS5A-P-1/2/3/4 recorded | §R |

## Gate status

**Gate PA-P (audit phase): NOT CLAIMED.** This record establishes the mandatory pre-behavioural audit (addendum §3) and the design recommendations. PA-P01..PA-P16 and PM-01..PM-20 acceptance evidence, P-D4/P-D8..P-D11, and E2E-P1..P6 remain implementation deliverables under the existing WS5-A certified-surface schedule (`AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01` §3.3). No behavioural modification has occurred.

*End of WS5A-P-PROVIDER-AND-MATERIALISATION-AUDIT-01.*

# ECOS-E:6 — Reference AI Provider Validation Report

## 1. Identification

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-E — Provider Expansion: Cognition & Memory |
| Work Unit | ECOS-E:6 — Reference AI Providers |
| Streams | A — AI Provider Discovery & Delivery; C — Engine Specialisation |
| Classification | Validation / Implementation / Baseline Verification |
| Status | COMPLETE — PENDING RECONCILIATION |
| Implementation Authority | LIMITED — Reference Provider Implementation Only (exercised within scope) |
| Architecture Authority | NONE (none exercised) |
| Expected Outcome | Reference AI Provider Validation Report (this artefact) |
| Consumer | ECOS-E:7, ECOS-E:8, Future Validation Work (successor dependency MANDATORY) |
| Date | 2026-11-05 |
| Executor | Zed (for figurativelycthulhu, Programme Authority / Tech Lead) |

### 1.1 Primary question

Can the accepted platform discover, admit, configure, select, invoke, and
observe real AI providers without architectural modification?

**Answer (evidence-based): YES — with recorded consumption-vocabulary
pressures.** The accepted baseline hosted a real AI provider end-to-end
(live network invocation against a locally running Ollama instance) through
Discovery → Admission → Selection → Resolution → Invocation → Observation
with zero architectural modification and zero platform modification. The
gaps observed are declaration-consumption gaps (declarations exist but are
not consulted), not architecture failures. Every gap is recorded as
evidence or ledger pressure; nothing was redesigned (R1 honoured).

## 2. Consumed Inputs

| Input | Role |
|---|---|
| `ECOS-E-1-AI-PROVIDER-CLASSIFICATION-REPORT.md` | Provider landscape evidence; basis of provider-selection rationale |
| `ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` | Declaration baseline under validation (six declaration slots) |
| `ECOS-E-3-AI-PROVIDER-ENGINE-ASSESSMENT-REPORT.md` | Engine sufficiency classifications (MA-1…MA-7), Pressure Register PR-1…PR-3 |
| `ECOS-E-FC-001-provider-configuration-admissibility-and-configuration-ownership.md` | Phase-3 mandatory workstream directive + Appendix A matrix obligations |
| Contract Evolution Delta Ledger | CED-1…CED-17 dispositions; CED-10/11/12 validation obligations inherited |
| Open Questions Register; Pressure Register | Phase-4 validation targets |
| ECOS-I Concern Records CR-001…CR-005 | Mandatory review (no resolution — authority act reserved) |
| ADR-0093 / ADR-0101 / ADR-0102 / ADR-0103 / ADR-0104 | Read-only baseline consumption; no modification |

## 3. Provider Selection Rationale (evidence-driven, not preference-driven)

The commission requires at least one reference provider, chosen on
evidence. Selection: **Ollama via the shipped production transport family**.

Evidence basis:

1. **Only real-transport path already exists in-platform.** The Ollama
   adapter family is the sole shipped provider family with a real network
   transport ratified through prior governance (`ollama_runtime_transport.py`
   — "Production transport for the M.5.3-ratified real-Ollama pattern
   (Batch N N1)"; opt-in registration `register_ollama_production_provider`,
   Activation Default OFF, `ollama_runtime_transport.py:176-199`). OpenAI/
   vLLM/llama.cpp/LM Studio adapters exist but carry no production transport
   (transport injectable, default transport raises loudly,
   `ollama_llm.py:20-24`).
2. **ECOS-E:1 landscape evidence**: Ollama is a first-class local-provider
   family in the classification baseline; validating it exercises the
   local-provider class end-to-end.
3. **A live endpoint was available** for genuine no-mock validation:
   `http://localhost:11434`, Ollama v0.34.4, with locally present models
   including `llama3.1:8b` (verified via `/api/tags` and `/api/ps`).

Secondary validation vehicles (no network): `MockProviderAdapter`
(deterministic, the ECOS-D:5 real-wired vehicle) and transport-level
reachability failures. No provider-path component was mocked or stubbed.

## 4. Phase 1 — Reference Provider Validation (DV-1…DV-5)

**Artefacts:**

- Harness: `tests/unit/test_ecose6_reference_ai_provider_validation.py`
  (13 tests, real-wired mandate per the ECOS-D:5 P-S5 precedent)
- Evidence pair: `tests/results/ECOS/ECOS-E/ECOS-E-6-reference-ai-provider-validation.{log,xml}`
- Live evidence pack: `tests/results/ECOS/ECOS-E/ECOS-E-6-live-invocation-evidence.json`

**Result: 13 passed / 0 failed / 0 skipped** — including the live
invocation test.

### DV-1 Discovery — VALIDATED (with recorded dual-surface finding)

The runtime registry discovery surface was exercised through the real hub
(`build_runtime_hub()`): registration via
`register_ollama_production_provider` → `register_backend`, then discovery
via `list_providers()`, `backend_kind()` (→ `llm`), and
`get_capabilities()` — capabilities projected from the adapter
(`registry.py:344-366`), carrying `vendor: ollama`, `backend_kind: llm`,
`supports_streaming: true`.

Finding (recorded, not repaired): **two discovery surfaces exist and are
disjoint.** The declarative bundle ecosystem
(`ensemble/providers/loader.py`, canonical; `chorais/x10/providers/` is a
forwarding shim per `x10/providers/registry.py:1-10` with an unmigrated
duplicate schema) discovers `echo_basic` and `upper_ops` bundles, but
bundle provider ids never appear in the runtime invocation registry and
vice versa. Harness test:
`test_discovery_surfaces_are_disjoint`.

### DV-2 Admission — VALIDATED (with recorded enforcement-boundary evidence)

Admission through `register_backend` enforces protocol conformance loudly:
a conformant backend is admitted; a non-conformant object raises
`ProviderBackendConformanceError` (`provider/backend/interface.py:62-68`).
Harness test: `test_register_backend_enforces_protocol_conformance`.

Recorded enforcement boundary (evidence, not deficiency-resolution):

- **Certification is not an admission gate.** The certification engine is
  fully implemented (`certification.py`, `ProviderCertificationEngine`) and
  completely unwired from admission: an uncertified backend registers
  without any certificate artefact. Harness test:
  `test_admission_does_not_require_certification`.
- **Two registration paths with different enforcement depth.**
  `register()` (`registry.py:74-96`) admits adapter-shaped objects without
  the backend conformance assert; missing recommended metadata domains
  produce warning diagnostics only (`registry.py:298-310`). Harness test:
  `test_register_path_admits_adapter_without_backend_conformance`.

### DV-3 Selection — VALIDATED (with recorded selection-model evidence)

`select_provider` is deterministic, name- and priority-based
(`provider_runtime.py:102-134`): explicit request-level provider wins over
configured `priority`; unknown providers fail loudly
(`ProviderSelectionRuntimeError`, `provider_runtime.py:113`). Harness
tests: `test_selection_is_deterministic_name_and_priority_based`,
`test_unknown_provider_fails_loudly`.

Finding (recorded): **selection performs no capability-conditional or
model-profile matching.** A request naming a model outside the adapter's
declared `supported_models` (`"llama3.2"`, `"mistral"` —
`ollama_llm.py:33-39`) is selected and invoked without the declaration
being consulted. Harness test:
`test_selection_does_not_match_capabilities_or_models`. This is direct
runtime evidence for PR-1/PR-2 (§7).

### DV-4 Invocation — VALIDATED LIVE (real network, no mocks)

The live path executed the full accepted pipeline: X.9 gate → registry
capability lookup → request build → `ProviderExecutionRuntime` →
`OllamaLLMProviderBackend` → `OllamaHTTPTransport` (real HTTP POST to
`/api/generate`) → response normalisation.

Live observation (evidence pack JSON, captured 2026-11-05):

| Observable | Value |
|---|---|
| model | `llama3.1:8b` |
| done / done_reason | true / `stop` |
| total_duration | ~3.95 s |
| prompt_eval_count / eval_count | 24 / 9 |
| output_text | `ECOS-E6-LIVE-OK` |

Additional invocation-gate validation (deterministic, no network):

- **Streaming capability gate works**: a `supports_streaming=False` backend
  (test-defined conformant `_NoStreamBackend`) is blocked at invocation
  (`ProviderInvocationRuntimeError` "does not support streaming";
  `provider_runtime.py:276-280`). Harness test:
  `test_streaming_gate_blocks_non_streaming_capability`.
- **Fallback chain works end-to-end**: an unreachable transport
  (`http://127.0.0.1:9`) fails loudly; `fallback_to_next_provider` advances
  to the configured fallback and the mock provider serves the request;
  `provider_info["provider"]` reflects the advanced provider. Harness test:
  `test_fallback_chain_advances_after_transport_failure`.
- **X.9 governance gate works**: a persona outside `provider_allowlist` is
  blocked (`x9_enforcement_contract.py:82-92`); an allowlisted persona is
  admitted. Harness tests: `test_x9_blocks_provider_outside_persona_allowlist`,
  `test_x9_allows_provider_inside_persona_allowlist`.

Recorded capability-declaration divergence (live-verified): the invoked
model `llama3.1:8b` is **outside** the adapter's declared
`supported_models`, and nothing in the invocation path enforces the
declaration. The production transport additionally forces `stream:false`
(`ollama_runtime_transport.py:93`) while the adapter declares
`supports_streaming: true` (`ollama_llm.py:35`) — transport-level encoding
behaviour diverges from adapter-level capability declaration. Both facts
are evidence for CR-001 / PR-1 / PR-3 dispositions (§7); neither was
"fixed" (R1/R4 honoured).

### DV-5 Observation — VALIDATED

`context.provider_info` carries the observation family after invocation:
`provider`, `model`, `capabilities` (registry-projected), and
`last_response_metadata` (`provider_runtime.py:329-340`). The N6
completion-metadata handoff carried `completion_budget` plus real token
accounting (`completion_tokens`, `prompt_eval_count`) derived from the raw
payload (`completion_handoff.py:85-125`). Token usage recorded on
`provider_context.provider_token_usage`.

### Phase-1 sufficiency classification (per commission categories)

| DV | Surface | Classification |
|---|---|---|
| DV-1 | Discovery | BASELINE SUFFICIENT WITH GUIDANCE (dual disjoint surfaces; bundle runtime-compatibility declarations dead — `discovery.py:1807-1814`) |
| DV-2 | Admission | BASELINE SUFFICIENT WITH GUIDANCE (conformance enforced; certification engine present but unwired; two-path registration depth divergence) |
| DV-3 | Selection | BASELINE SUFFICIENT WITH GUIDANCE (deterministic and loud; no capability/model-profile consumption) |
| DV-4 | Invocation | BASELINE SUFFICIENT (live pipeline succeeded unmodified; gates fire loudly) |
| DV-5 | Observation | BASELINE SUFFICIENT (observation family + provenance-carried completion metadata) |

**No BASELINE DEFICIENCY and no ARCHITECTURAL CONCERN arose in Phase 1.**

## 5. Phase 2 — ADR-0102 §13 Obligations

### DV-6 Enforcement Surface Inventory

Per ADR-0102 §13.3: "Successor implementation work SHALL inventory
existing capability-enforcement surfaces before extending them, and SHALL
record a per-surface disposition (consume or supersede)." All line
references verified by direct reads this session.

| # | Surface | Verdict | Evidence | Per-surface disposition | Recorded gap |
|---|---|---|---|---|---|
| 1 | Provider Capability Admission | PARTIAL | `registry.py:98-119` (`register_backend`), conformance assert `:110` via `provider/backend/interface.py:62-68`; capability type validation `:282-288`; missing-domain warnings `:298-310` | **CONSUME** — retain as the admission enforcement point | Certification engine implemented and unwired (`certification.py` standalone); no capability *policy* (type checks only) |
| 2 | Evaluator Compatibility | PARTIAL | `CompatibilityEvaluator` (`execution/evaluators/compatibility.py`: required-subset, version-minimum, deprecated-capability rules); wired at entry resolution (`hub.py:393-401`) | **CONSUME** — retain as the compatibility contract surface | Registry-resolution subject hardcodes empty capability arrays (`hub.py:999-1002`): the evaluator can only block, never affirmatively match, at that surface |
| 3 | Governance Capability Checks | PARTIAL | X.9 contract enforces schema-version minimum + persona-provider authorization only (`execution/x9_enforcement_contract.py:56-92`); governor is quota-only (`governor/backend/interface.py:50-62`); governance-profile resolver enforces matrices at canonicalization (`runtime/governance_profile_resolver.py:33-107`) | **CONSUME** — retain; quota and authorization are correct scopes | X.9 performs no provider-capability checks; governor backend capabilities are tracking flags, not provider gates |
| 4 | Persona Routing Gates | PARTIAL | X.9 persona-provider authorization at both call sites (`persona_executor.py:383-392`; `provider_runtime.py:248-257`); security-posture persona gate `runtime_security_enforcement.py:142-159` | **CONSUME** — retain | Bundle `persona_compatibility` schema-validated at load but stripped at hub ingestion (`discovery.py:1807-1814`) — dead data at runtime |
| 5 | Tool Invocation Gates | PARTIAL | `DefaultToolGovernanceEnforcer.validate_request` (`tool_governance.py:72-115`): tool allow/deny, provider allowlist, per-stage budget, argument schema, sensitive-data block | **CONSUME** — retain as the tool-policy surface | `supports_tools` is declared end-to-end but enforced nowhere — used only as a diagnostic key list (`tool_governance.py:116`); tool calls against a `supports_tools=False` provider are not blocked |
| 6 | Provider Invocation Gates | PARTIAL | X.9 gate + streaming capability check in `invoke_provider` (`provider_runtime.py:248-265`, `:272-280`) | **CONSUME** — retain as the invocation enforcement point | Streaming gate is fail-open when capability lookup fails (`:272-274`, bare `except Exception`); tools/vision/model-membership ungated at invocation |

Additional surfaces inventoried (all CONSUME, no supersede): pipe
compatibility/security enforcement (`hub.py`, pipes only — no provider
analogue exists); security-posture asset gates (X8443-X8445);
governor registration conformance (`governor/registry.py:39-42`); scena
capability-contract subject construction (`hub.py:1014-1039`).

**Inventory conclusion:** six enforcement surfaces exist and are retained
(CONSUME); none superseded; no new surface introduced by ECOS-E:6. The
consistent pattern across gaps is *declaration consumption*, not missing
architecture: declarations exist (capabilities, compatibilities, model
membership) and enforcement points exist, but no surface consumes the
declaration into an enforcement decision.

### DV-7 ADR-0068 Disposition

**Disposition: SUPERSEDED — confirmed; no silent carry-forward.**

Evidence chain:

1. ADR-0068 (`docs/adr/0068-provider-capability-catalogue.md:5`) is
   `Status: Proposed` — never ratified, never promoted to Accepted.
2. Its own Decision scopes it as "documentation-only and not a runtime
   registry" (`:20-24`), and explicitly rejects runtime-registry
   implementation as out of scope (`:45`).
3. The ratified programme record already dispositioned it:
   `ECOS-CORE/CORE-D2-ADR-0068-DISPOSITION.md` records **"Disposition:
   SUPERSEDED"** under the ADR-0102 §13.3 Consumption Principle, with the
   rationale that ADR-0102's capability declaration + hydration + matching
   model subsumes the catalogue's purpose.
4. ECOS-E:6 evidence corroborates the supersession: the runtime capability
   surface (registry-projected adapter capabilities, X.9/invocation gates,
   evaluator compatibility contract) is the operative vocabulary; the
   documentation catalogue under `ecosystem/provider-capability-catalogue/`
   has no live register to migrate.
5. ECOS-E:6 introduces **no new capability catalogue or register** — the
   §13.3 gate ("SHALL additionally disposition ADR-0068 … before
   introducing any new capability register or catalogue") is therefore
   satisfied without controversy.

This record disposes ADR-0068 for ECOS-E purposes; ratification of the
disposition remains an authority act.

## 6. Phase 3 — FC-001: Provider Configuration, Admissibility, and Configuration Ownership

### 6.1 Configuration-surface evidence (verified file:line)

| Surface | Evidence | Can carry provider config? |
|---|---|---|
| Env vars (working precedent) | `COGNITION_LLM_PROVIDER` `cognition/provider/dispatcher.py:23`; `OLLAMA_ENDPOINT/MODEL/TEMPERATURE/MAX_TOKENS/TIMEOUT_SECONDS` `cognition/provider/ollama.py:24-28`; `OPENAI_API_KEY` `openai.py:20`; VLLM_*/GEMINI_*/ANTHROPIC_*/AZURE_* families `dispatcher.py:42-67` | Yes — endpoints, models, keys, tuning (7 provider families) |
| Constructor/runtime args | `ExternalRuntimeProvider(provider_id, …, endpoint_url, api_key)` `providers/external_adapter.py:20-33`; `register_ollama_production_provider(registry, name, endpoint, …)` `ollama_runtime_transport.py:176-199` | Yes — the mechanism actually used by the live validation |
| Chord providers block | `chorusProvidersBlock : PROVIDERS (COLON)? mapValue` `chord/grammar/Chord.g4:383-385` (scena variant `:567-571`, node field `:880-882`); `mapValue` is a free-form map (`~:940-943`); fixture carrying `vendor`/`model` values `tests/fixtures/scena/providers.chord:14-19` | Yes — grammatically unrestricted config maps, **no grammar modification needed** |
| Scena providers block (consumption) | `ScenaAST.from_effective_ir` never reads `effective_ir.providers`; only default binding `ast.py:318-319` | Parsed into IR but **unconsumed** on the AST path |
| Two-tier config files | `chord/defaults.py:253-294` (`~/.chorais/config.yaml` + `./chorais.yaml`); `defaults` keys: governance, scena, chorus, memory, cluster, assembly, persona — no provider section | **No** — provider config not routed |
| Provider bundle manifest | `ensemble/providers/schema.py` (`x10.provider.v1`): identity/version/capabilities/persona-compatibility/governance-compatibility/adapter entrypoint — **no connection, config, or secret fields** | No — by construction |
| Secret hygiene | Post-hoc key-name detection only: sensitive key list `runtime/trace_governance.py:106-125`, structural check `:227-253` (`TraceGovernanceViolation` on forbidden metadata keys) | Detection, not redaction; exact key-name match; metadata dict only; **no secret channel exists** |

### 6.2 Appendix A — FC-001 Decision Matrix (mandatory artefact)

Outcomes: SUPPORTED / SUPPORTED WITH PRESSURE / NOT SUPPORTED /
INSUFFICIENT EVIDENCE. Dimensions E1…E8 scored PASS / PARTIAL / FAIL.
No conclusion was pre-authorised; every cell below is grounded in §6.1
evidence or Phase-1 runtime evidence.

| Candidate | E1 Ownership | E2 Secrets | E3 Admissibility | E4 Chord | E5 Scenario | E6 Diversity | E7 EBA-P | E8 Memory | **Result** |
|---|---|---|---|---|---|---|---|---|---|
| C1 Manifest Values (connection values inside provider manifest) | FAIL | FAIL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | FAIL | PARTIAL | **NOT SUPPORTED** |
| C2 Manifest Schema + External Values (declaration carries requirements; deployment supplies values) | PASS | PARTIAL | PARTIAL | PASS | PARTIAL | PASS | PASS | PASS | **SUPPORTED WITH PRESSURE** |
| C3 Scenario (values in scenario definitions) | PARTIAL | FAIL | FAIL | PARTIAL | FAIL | PARTIAL | PARTIAL | PARTIAL | **NOT SUPPORTED** |
| C4 Chord (values in chord blocks) | PASS | PARTIAL | FAIL | PASS | PARTIAL | PASS | PARTIAL | PASS | **NOT SUPPORTED** (expressible, unconsumed) |
| C5 Runtime Configuration (env vars / constructor args — current reality) | FAIL | PARTIAL | FAIL | PASS | PASS | PASS | FAIL | PARTIAL | **NOT SUPPORTED** (as target model; only mechanism demonstrated end-to-end today) |
| C6 Hybrid (declaration-owned requirements + deployment-supplied values via existing channels + admission validation) | PASS | PARTIAL | PARTIAL | PASS | PARTIAL | PASS | PASS | PASS | **SUPPORTED WITH PRESSURE** |

Cell rationale (key cells):

- **C1 FAILs**: manifest is authoritative provider declaration
  (ADR-0101 §5.3); baking connection values into it collapses
  provider/deployment ownership (E1) and places secrets in repo artefacts
  with no secret channel (E2).
- **C5 FAILs**: provider declares nothing; the platform cannot determine
  whether a provider is correctly configured before invocation (E3);
  runtime args bypass admission (E7). It nevertheless **works** — it is
  the mechanism the live validation used — and is recorded as current
  reality, not as the target model.
- **C3/C4 FAIL on E3/E5**: values are grammatically expressible
  (`mapValue` free-form maps) but no consumption path routes them to
  admission or invocation; the scena providers block is parsed into IR and
  never read by AST construction.
- **C2/C6 PARTIAL pressures are the same trio** across both supported
  candidates: (a) no schema-validation mechanism exists for the
  declare→supply→**validate** hop (E3); (b) no platform secret channel
  exists (E2 — trust territory, ECOS-H / CR-005); (c) the scena providers
  block is unconsumed (E5).
- **E8 Memory Reusability**: C2/C6 score PASS — the requirements-declared
  / values-supplied / admission-validated shape transfers directly to
  memory providers (Redis endpoint, Qdrant URL, SQLite path), which is why
  this matrix is a mandatory ECOS-E:7 input.

### 6.3 DQ findings

- **DQ-C1 Configuration ownership (finding):** a three-way separation is
  achievable within the accepted model — *requirements* belong to provider
  declaration content (a home exists: the free-form `metadata` map of the
  bundle schema — unstructured today), *values* belong to deployment
  (chord map values or env precedent), *validation* belongs to admission
  (mechanism absent — the one missing hop).
- **DQ-C2 Configuration schema declaration (finding):** providers can
  declare requirements today only as unstructured declaration metadata.
  Typed schema declaration would be **new declaration content** — reserved
  by ADR-0101 §5.3 ("Declaration content is reserved for future ADRs";
  "This ADR does not define declaration schemas") and therefore belongs to
  a future ADR, not to ECOS-E.
- **DQ-C3 Chord compatibility (mandatory question — burden met):**
  existing Chord structures **can express provider configuration values**
  without syntax modification. The burden "prove existing Chord
  insufficient" was NOT met — and could not be met, because the grammar
  already carries free-form config maps (verified grammar + fixture). The
  insufficiency lies in *consumption* (no route from chord values to
  admission/invocation), not in chord syntax. **No Chord modification is
  recommended or required.**
- **DQ-C4 Admissibility (finding):** the declare→supply→validate chain is
  consistent with the accepted baseline (KD-2: conditions are
  declaration-level causes; ADR-0103 §9.2 availability states are
  observed outcomes — the vocabularies do not collide). The validation hop
  has no existing mechanism; admission is the natural home
  (`register_backend` boundary). No architecture change is implied by the
  pattern; implementation is a future concern.
- **DQ-C5 Secret ownership (finding):** declaration ownership — none
  exists; configuration ownership — env vars and bare constructor args
  (`external_adapter.py:29-33` holds `api_key` as a plain memory
  attribute); runtime ownership — same; sole control surface is post-hoc
  key-name detection (`trace_governance.py:106-125`, `:227-253`) which is
  detection-not-redaction, exact-key-name-only, and metadata-dict-scoped.
  Beyond this, **INSUFFICIENT EVIDENCE**; secret lifecycle is trust
  territory (CR-005; ECOS-H) and was not entered.
- **DQ-C6 Provider documentation (finding: YES):** validated reference
  providers should produce Configuration / Consumption / Validation
  Guides as future provider-delivery outputs. Evidence: the live validation
  required knowledge that exists nowhere in the platform — endpoint
  reachability, locally available model inventory, and that invocable
  model names extend beyond the adapter's declared `supported_models`.

### 6.4 FC-001 finding statement

The FC-001 working hypothesis (Provider Manifest → Configuration Schema →
Scenario/Chord → Configuration Values → Admission Validation → Hydration
→ Runtime Execution → Observation) is **consistent with the evidence and
not falsified**: every stage has either an existing home (declaration
metadata, chord value carriage, admission boundary, hydration) or a
recorded absence that is implementation-shaped rather than
architecture-shaped (schema-validation hop, secret channel). Per the
directive's Explicit Non-Decisions, no configuration architecture, no
Chord/Scenario modification, and no ADR action is authorised or
recommended by ECOS-E:6 beyond this recorded finding; the decision remains
with authority.

## 7. Phase 4 — Pressure Validation (DV-8…DV-10) and Concern Review

### PR-1 Conditional Capability Evaluation — DV-8

**Disposition: REMAIN OPEN (new evidence recorded).**

Evidence: the only condition-evaluation vocabulary in the provider path is
fallback-policy, error-type-scoped conditions
(`execution/provider/retry_fallback_runtime.py:156-170`,
`should_fallback` — `conditions: {"on": error_type}`). The
capability/selection path has no condition evaluation at all: adapter
capabilities are static per-process (`ollama_llm.py:33-39`), and
deployment-condition divergence is observable but unrepresentable — the
production transport forces non-streaming while the adapter declares
streaming, and both facts coexist without any condition mechanism
noticing. Not escalated: this is a consumption-vocabulary question
(CED-10); no architectural failure was demonstrated (R4: strain not shown
at architecture level).

### PR-2 Model Profile Matching — DV-9 (strongest AI-track escalation candidate)

**Disposition: REMAIN OPEN — escalation-candidate status RETAINED for
authority, evidence materially strengthened.**

Evidence (live-verified): no model-profile concept exists anywhere in the
invocation path; model is flat per-request config; selection ignores
declared `supported_models` (harness test
`test_selection_does_not_match_capabilities_or_models`); the live
invocation succeeded end-to-end with a model outside the adapter's
declared set; no gate consumed the declaration. The declaration is inert
at runtime — demonstrated, not hypothesised. Whether declaration
inertness of this kind constitutes architectural strain (vs a consumption
gap) is precisely the determination reserved to authority; no concern
record was self-created (per commission).

### PR-3 Surface-Annotated Candidate Production — DV-10

**Disposition: REMAIN OPEN (new evidence recorded).**

Evidence: per-surface capability reachability is not expressible —
candidate machinery (ADR-0104 `CandidatePossibility`) carries no surface
annotation; the selection-stage machinery is not wired into provider
invocation; the streaming gate operates on a single adapter-level boolean
even though reachability is transport-surface-specific (the production
transport's `stream:false` vs the adapter's `supports_streaming: true` —
live-observed divergence). Surface characteristics exist at the transport
layer but have no representation in candidate production.

### Concern Record Review (mandatory; no closure — authority act reserved)

| Record | Outcome | Evidence basis |
|---|---|---|
| CR-001 Transport / Encoding Declaration | **RETIREMENT CANDIDATE CONFIRMED** | The modelling position (transport/encoding is a surface characteristic, not a provider capability) was validated by live evidence: encoding behaviour (`stream:false`) lives at the transport (`ollama_runtime_transport.py:93`), diverges from the adapter capability declaration, and is invisible to the capability model — exactly the separation the position asserted. |
| CR-003 Provider Identity Granularity | **RETIREMENT CANDIDATE CONFIRMED** (new evidence recorded) | Modelling position (one registry identity; origin declaration-carried) holds; new evidence: registry entry version is hardcoded `"1.0.0"` (`registry.py:258-262`) so declared provider version is not consumable at admission; two registration paths carry different identity depth; bundle and runtime provider namespaces are disjoint (DV-1). Gap is consumption, not model. |
| CR-004 Deployment-Gated Capability Semantics | **RETIREMENT CANDIDATE CONFIRMED** | AE-4 outcome/cause separation held at runtime: availability states (ADR-0103 §9.2) describe observed outcomes; the deployment-condition divergence (transport-forced non-streaming vs adapter-declared streaming) is representable as declaration-level conditions without architecture change. |
| CR-002 Embedding Boundary | Not in scope (Memory-side); remains ROUTED / Remain Open — untouched. |
| CR-005 Authentication Posture Metadata | Declaration home established by ECOS-E:2; trust implications remain reserved (ECOS-H). DQ-C5 evidence adds: no secret channel exists anywhere in the platform — recorded as CR-005-relevant evidence, disposition unchanged. |

## 8. Contract Evolution Delta updates

Recorded in `contract-evolution-delta-ledger.md` §4.4 (CED-18…CED-21);
CED-10/11/12 rows updated with ECOS-E:6 validation outcomes. Summary:

- **CED-18** — Registry entry version hardcoded (`registry.py:258-262`);
  declared provider version not consumable at admission. CR-003 evidence.
- **CED-19** — Capability declarations inert at selection/invocation
  (`supported_models` unchecked — live-verified; `supports_tools` ungated
  `tool_governance.py:116`; streaming gate fail-open
  `provider_runtime.py:272-274`). PR-1/PR-2/PR-3 evidence.
- **CED-20** — Declarative bundle discovery disjoint from the runtime
  invocation registry; bundle persona/governance compatibility stripped at
  hub ingestion (`discovery.py:1807-1814`); `ensemble` canonical, `x10` a
  forwarding shim with unmigrated duplicate schema.
- **CED-21** — Provider configuration has no platform channel:
  env/constructor-args only; chord providers block free-form but
  unconsumed; no secret channel. FC-001 evidence.

No ledger entry resulted in an authorised architecture modification.

## 9. Explicit Non-Goals compliance

ECOS-E:6 did not: modify any ADR; create new architecture; redesign Chord
or Scenarios; resolve CR-002; define memory models; evaluate Abyss
(FC-002 remains consumer-assigned to ECOS-E:7/:8); modify governance
models. All platform gaps observed during validation were **recorded as
evidence or ledger pressure, never repaired** (R1/R2/R3/R4 honoured).

## 10. Successor Dependency Status (ECOS-E:7 / ECOS-E:8)

Mandatory inherited inputs delivered by this work unit:

1. Reference AI Provider Validation Report (this artefact)
2. Validation harness + evidence pair + live evidence JSON (§4 artefacts)
3. Enforcement Surface Inventory with per-surface dispositions (§5)
4. ADR-0068 disposition record (§5 DV-7)
5. Completed FC-001 Appendix A matrix + DQ-C1…C6 findings (§6)
6. Pressure validation dispositions PR-1/PR-2/PR-3 (§7)
7. Concern review outcomes CR-001/CR-003/CR-004 (§7)
8. Contract Evolution Delta updates CED-18…CED-21 (§8)

ECOS-E:7 additionally inherits validation of the Memory-track held items
(AE-6 retirement candidate, AE-7 fidelity vocabulary, CED-13…17
standardisation deferrals) per the ECOS-E:5 closure statement, plus the
FC-001 matrix as configuration-pattern input for memory provider
validation.

## 11. Closure Question

**Can the accepted platform host a real AI provider, configured through
accepted platform mechanisms, without architectural modification?**

**ANSWERED — YES.** A real provider (Ollama, live HTTP transport, real
model) was discovered, admitted, selected, resolved, invoked, and observed
through the accepted platform with zero architectural and zero platform
modification. Configuration today flows through runtime mechanisms (env
vars / registration arguments) that are recorded — via the completed
FC-001 matrix — as *current reality but not the target model*
(SUPPORTED WITH PRESSURE candidates exist: C2/C6). All observed gaps are
declaration-consumption gaps, recorded as CED-18…CED-21 and PR-1…PR-3
evidence, none of which demonstrates architecture failure.

ECOS-E:6 is recommended for reconciliation and closure.
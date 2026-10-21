# ECOS-C:2 — Semantic Resolution Model Assessment

```text
Work unit:      ECOS-C:2 (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  Semantic Resolution Model Assessment
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
Predecessors:   ECOS-C:1 (Registry-Family Census) · ECOS-C:1:A (Resolution Authority & Termination Analysis) · ECOS-C:1:B (Resolution Convergence & RegistryHub Participation Assessment)
```

**Constraints honored:** directive non-goals verbatim — **no new semantic-resolution system designed**; **no consolidation recommendation**; **no RegistryHub adoption recommendation**; **no RegistryHub replacement recommendation**; **no plugin architecture designed**; **no provider architecture designed**; **no ADR created or amended**; **no implementation commissioned**; **no refactoring commissioned**; **C-2 provenance work not commissioned (C-R7)**; **no new registry contracts created**; **no protected-area artefacts modified**. Rulings: **C-R1** classification-first throughout; **C-R2** resolution surfaces before any unification question; **C-R3** Single Resolution as interpretive lens only; **C-R4** classification before implementation; **C-R5** duplication lessons active (apparent duplication ≠ authority conflict; multiple paths ≠ multiple pipelines; multiple compositions ≠ multiple resolutions); **C-R6** ownership / authority / execution / resolution held as separate classifications in every authority row; **C-R8** FM-M1/M2/M3 trial posture, no version-header alignment; **C-R9** P-S4–P-S8 re-adopted, none engaged by this read-only unit. Routed-away estates observed as boundary evidence only, never absorbed (P-5/P-8 → DX Programme; P-6 + persistence surfaces → ECOS-E; Sutarti/distributed substrate/mesh/chaos domains non-goals; XM8 programme-close discipline unchanged). Read-only — no code, test, spec, grammar, or protected-area writes; suite untouched (static survey — nothing executed).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §10 R-3 stream + **APPROVED WITH AMENDMENTS** rulings C-R1…C-R6 (`DECOR.md` §Governance Rulings). Predecessor evidence: `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md`, `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md`, `ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md` (all COMPLETE). Commissioning authority act: "ECOS-C:2 — Semantic Resolution Model Assessment …" (2026-10-20, session-log §6) with core question, SR-1…SR-8, non-goals §4, deliverables D1–D6, success condition §6, strategic position §7 ("meaning must precede designation"). |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; exit expectation (d) engaged as an evidence question only (§3, SR-8) — determination remains authority's. |
| **Work unit** | This record. Commissioned by authority directive 2026-10-20 (session-log §6). FM-M2 canonical ID `ECOS-C:2`. |
| **Evidence** | §4–§8 below. Every determination carries `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

Predecessor chain: **ECOS-C:1** established *what registry families exist*; **ECOS-C:1:A** established *how authoritative resolution flows*; **ECOS-C:1:B** established *how resolution paths converge* and classified RegistryHub's evidenced role. **ECOS-C:2** investigates the next unanswered question per the directive: *what makes resolution semantic?* — identifying what information participates in resolution decisions, what authority interprets that information, and what semantic model already exists in the estate. The objective is meaning-classification, not registry-architecture design.

**Core investigation question (verbatim):** "What information participates in capability-aware resolution and how does that information influence authoritative resolution outcomes?"

**Definitions used:**

- **Identity lookup** — locating an entry by identity (category, name, semver variant) without appropriateness evaluation.
- **Semantic resolution** — decision-making about whether an entry/surface is appropriate for use, or which candidate is selected, consuming capability, trust, version, governance, or provenance information.
- **Capability-aware resolution** — resolution whose decisions consume capability descriptions of candidates or requirements (declared supports, allowed sets, required capabilities).
- **Semantic decision authority roles** (directive SR-4; a surface may hold multiple roles) — **Producer** (creates semantic information), **Carrier** (transports it), **Interpreter** (derives decisions from it), **Arbitrator** (orders/selects among candidates), **Enforcer** (binds outcomes).

## 2. Method — Survey Performed (read-only, with locators)

1. **Predecessor consumption:** census (`ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` §F1–F11, unknowns U-C1-1…3); 1:A (`ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md` RA-1…RA-7, HB-1…HB-3, OBS-1…OBS-6); 1:B (`ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md` RC-1…RC-7, convergence layers C1–C5, entry surfaces E1–E12, D1–D5, OBS-B1…B5).
2. **Evaluator-head reads (X.8.2 semantics):** `execution/evaluators/governance.py` L1–80 (postures, workspace boundaries, operation allow-lists); `execution/evaluators/security.py` L1–80 (trust boundary/immutability/isolation responsibilities, `SecurityPosture`, `_TRUST_RANK`, `allowed_operations_by_posture`); `execution/evaluators/precedence.py` L1–80 (`PrecedenceSourceType`, `source_priority`, `_Candidate` field set); `execution/evaluators/federation.py` L1–80 (`FederationPolicy.allowed_locations_by_posture`, `minimum_remote_trust_by_posture`); `execution/evaluators/compatibility.py` L1–80 (`compatibility_contract` consumption, lifecycle-state blocking); `execution/evaluators/replay_sealing.py` L1–80 (`replay_sealing_contract` consumption, hash verification responsibilities); `execution/evaluators/pipeline.py` L54–61 (`CANONICAL_EVALUATOR_ORDER`) and L43–81 (`EvaluatorInvocationContext` subsets).
3. **Canonical-contract reads:** `execution/canonical_registry_contract.py` L406–445 (`RegistryEntry.validate_invariants` body — seven invariant checks), L448–469 (`PrecedenceRule` layer order + `OverlayEntry`).
4. **Persona-domain reads:** `persona/capability_resolution.py` L120–470 (`CapabilityInference`/`CapabilityResolution`/`CapabilityBindings`, `infer_capabilities` seven-source inference, `resolve_capabilities` precedence-ordered graph walk, `build_bindings` three-surface bindings); `persona/semantic_enforcement.py` L1–120 (diagnostics/report types, `_REQUIRED_DISTRIBUTED_KEYS`, canonical-ordering helpers).
5. **Runtime-selection reads:** `runtime/admissibility.py` L200–270 (`ProviderSelectionRecord` nine-field record, `CeilingStateRecord`), L370–480 (`provider_selected` audit event, nine capability checks, `_resolve_deterministic_selection`), L2290–2375 (`_build_runtime_identity` deterministic execution-id note, `_provider_selection_record`, `_ceiling_state_record`); `runtime/orchestration_surface.py` L8755–8845 (`_build_chorus_provider_invocation_profile` named selection phases); `runtime/scena_invocation.py` L93–97 and `execution/provider/retry_fallback_runtime.py` L62–68 (selection producers).
6. **Package-wide greps (`chorais/chorais/**/*.py`, tests excluded):** `def capabilities\(` — 35 implementation sites across two grep pages (offsets 0/20; both pages reviewed, census closed): 11 category registries (cluster L130, memory L171, persona L131, governor L59, ingress L64, pipes L123, pipe_chains L80, providers L226, safety L180, scena L264, workspace L107), protocol/interface definitions (`execution/runtime_registry.py` L17; `provider/backend/interface.py` L42; `safety/backend/interface.py` L42; `providers/adapter.py` L52; `runtime/runtime_classes.py` L645), concrete provider backends ×7, memory backends ×3 + abstract, legacy shims ×4 (`execution/compat/provider_registry_shim.py` L89/L187/L228/L271), CLI backends ×2. `selected_provider\s*=` — 8 assignment sites, all reviewed (single page, closed).

## 3. Recorded Baseline Expectations (verbatim basis)

> "What information participates in capability-aware resolution and how does that information influence authoritative resolution outcomes?" — commissioning directive core question (session-log §6, 2026-10-20).

> "ECOS-C should optimise for Single Resolution, not Single Registry. … The objective is to understand whether authoritative semantic resolution occurs through a coherent, evidence-backed resolution model, regardless of how many supporting structures participate in that process." — Authority Context, session-log §5 (FM-M3 first live trial, 2026-10-20).

> "Registries exist to support: Lookup, Resolution, Capability discovery, Capability execution, Runtime activation, Lifecycle management … The strategic concern is whether all resolution ultimately follows one coherent and authoritative resolution model." — Authority Context 7 + ADR-seeding observation, session-log §5.

> RC-4: "evidence supports a **partially shared model**: hub-mediated runtime capability resolution is one shared model; the chord stdlib domain participates via governed handoff rather than structural sharing" and RC-6: "authoritative resolution becomes binding at a **combination** of layered points". — `ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md` §4.4, §4.6.

> O3: "One deterministic registry hub — registry family unified; semantic (capability-aware) resolution; RegistryHub as the definitive local registry entrypoint for a singular chorais instance; canonical registry layer serving blueprints, providers, capabilities, extensions" (`ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3; `programme-completion-model.md` §2). Exit (d): "semantic (capability-aware) resolution behaviour evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-C/`". Charter §6 scope item 3; §10 stream R-3. Engaged as evidence questions only; determinations remain authority's at tranche level.

## 4. Findings — SR-1 … SR-8

### 4.1 SR-1 — Lookup vs Semantic Resolution

**Identity substrate (KNOWN).** Category-level lookup is identity-shaped: exact match then semver-variant fallback, `KeyError` on miss; no evaluator or hook runs at this level (`registry/base_registry.py` L192–246; eight subclass overrides — 1:B §4.1 E3). Hub-level `get_entry` begins from the same identity contract (canonicalize → `get_registry` → category lookup, `execution/hub.py` L375–417).

**Semantic layer above lookup (KNOWN).** Appropriateness decisions occur after/beside identity lookup: X.8.2 evaluator pipeline consumes contract metadata on the located entry (`execution/hub.py` L375–417; `execution/evaluators/pipeline.py` L54–61); X.9 hooks enforce policy at the same surface (`execution/hub.py` L419–463).

**Semantic selection machinery outside lookup (KNOWN).** Candidate *selection* among capability-bearing surfaces is domain-distributed, not lookup-internal: persona capability binding selects among resolved capability IDs (`persona/capability_resolution.py` L393–410 — explicit `capability_id` > `kind.target` preference > first resolved); provider selection arbitrates among candidates through a named-phase chain (`runtime/orchestration_surface.py` L8817–8830); admissibility resolves unset selections deterministically from allowed sets (`runtime/admissibility.py` L439–474).

**Answer SR-1 — KNOWN, outcome class Hybrid:** the estate resolves by identity-then-validate (identity lookup substrate) with a semantic layer of evaluators, hooks, and domain-specific selection machinery layered above it. Capability-*ranking at lookup time* was not located at any lookup surface (selection occurs in the persona, provider-selection, and admissibility domains instead). No preferred outcome recorded.

### 4.2 SR-2 — Resolution Inputs Census (D1)

Producer, owner, consumer, and resolution significance recorded separately per directive. All rows KNOWN with locators.

| # | Resolution input | Producer | Owner | Consumer | Resolution significance | Locators |
|---|---|---|---|---|---|---|
| I1 | Capability metadata models (10 classes: `ClusterCapabilities`, `PersonaCapabilities`, `MemoryCapabilities`, `SafetyCapabilities`, `ProviderBackendCapabilities`, `GovernorBackendCapabilities`, `IngressBackendCapabilities`, `ProviderCapabilities` ×2, `SafetyBackendCapabilities`) | Backend/registry declaration and registration | Category registries + backend interfaces | `capabilities()` call-sites (35 sites, §2 item 6); admissibility checks | Declared support surface for appropriateness decisions | `cluster/registry.py` L28; `memory/registry.py` L24–30; `persona/registry.py` L28; `safety/registry.py` L25; `providers/models.py` L286–318; `governor/models.py` L387; `ingress/models.py` L322; `safety/models.py` L336; `runtime/provider_adapter.py` L17; `providers/version_negotiation.py` L78 |
| I2 | Canonical metadata domains (7: security/governance/provenance/federation/precedence/shim/capabilities contracts) | Registration paths (10 registries enforce mandatory domains) | `BaseCategoryRegistry` substrate | X.8.2 evaluators; X.9 gates | Semantic contract vocabulary carried on every entry | `registry/base_registry.py` L104–114 (aliases); `memory/registry.py` L46–49; `cluster/registry.py` L80/L230; `persona/registry.py` L81/L233; `pipes/registry.py` L53/L294; `pipes/chains/registry.py` L30–32/L141; `providers/registry.py` L62/L298; `safety/registry.py` L47/L249; `scena/registry.py` L148/L528; `workspace/registry.py` L49/L206 |
| I3 | `compatibility_contract` | Registration/scena machinery | Entry metadata extensions | CompatibilityEvaluator (missing → ERROR X7CP01) | Capability/parameter/version/metadata/lifecycle compatibility gating | `execution/evaluators/compatibility.py` L1–14, L61–77 |
| I4 | `replay_sealing_contract` | Scena/replay machinery | Entry metadata extensions | ReplaySealingEvaluator (missing → ERROR X7R01) | Replay determinism, divergence and tamper verification | `execution/evaluators/replay_sealing.py` L1–13, L56–72 |
| I5 | Trust level | Discovery-gate attach (loader theatre) + registration | Provenance/security surfaces | SecurityEvaluator (`_TRUST_RANK`); FederationEvaluator (`minimum_remote_trust_by_posture`); PrecedenceEvaluator (`_Candidate.trust_level`) | Semantic input to three evaluators; enforced in two theatres | `execution/evaluators/security.py` L41–49; `execution/evaluators/federation.py` L63–72; `execution/evaluators/precedence.py` L76; attach: `discovery_security_gate.py` L808–945 (1:B OBS-B1) |
| I6 | Precedence inputs (`precedence_rank`, `source_type`, provenance chain, `federation_rank`/`federation_scope`, version) | Registration + precedence contract | X.8.6.5 six-layer deterministic contract | PrecedenceEvaluator `_Candidate` (single-winner); `PrecedenceArbitrationEngine` | Deterministic candidate ordering and conflict arbitration | `execution/evaluators/precedence.py` L54–79; `registry_precedence_overlay_contract.py` L17–63 (1:B) |
| I7 | Governance posture + operation allow-lists | `GovernancePolicy` static config; workspace policy source | Governance evaluator | X.8.2.C governance evaluator (first in pipeline) | Operation-level semantic gate (e.g. LOCKED allows only `registry_resolution` + `scena_retrieval`) | `execution/evaluators/governance.py` L32–37, L71 |
| I8 | `required_tool_capabilities` (IR compatibility) | Effective-IR governance envelope | Effective-IR surface | `ProviderCapabilityEvaluationEngine` | Capability-requirement input to deterministic provider selection | `runtime/admissibility.py` L452–454 |
| I9 | Provider envelope allowed-sets (`allowed_providers/model_families/model_versions/memory_types/embedding_providers/external_api_classes/plugin_compatibility_classes`) | `RuntimeGovernanceEnvelope.provider_capabilities` | Runtime governance envelope | `_resolve_deterministic_selection` (first-allowed deterministic fallback) | Allowed-capability space from which unset selections resolve | `runtime/admissibility.py` L439–474 |
| I10 | `RuntimeContext.selected_*` (9 selection surfaces: provider, model_family, model_version, tool_classes, tool_capabilities, memory_type, embedding_provider, external_api_class, plugin_compatibility_class) | Orchestration selection chain; `ProviderInvocationEngine.invoke`; admissibility fallback; retry fallback records | `RuntimeContext` | Nine capability checks → `ProviderSelectionRecord` → `RuntimeAuditEvent` → CLI audit | Audited capability-relevant selection state carried through execution | `runtime/orchestration_surface.py` L8817–8830; `runtime/scena_invocation.py` L93–97; `runtime/admissibility.py` L377–393, L395–435, L224–234; `execution/provider/retry_fallback_runtime.py` L62–68 |
| I11 | Registry provider policy (`forced_provider`/`default_provider`, allowed/forbidden sets, aliases) | Provider registry entries | Provider registry | Orchestration selection chain (phase `registry`) | Registry-level override policy input | `runtime/orchestration_surface.py` L8766–8807 |
| I12 | Annotation provider effects (override/allow/deny) + scena `providers_surface.default` | Annotation semantics; scena lowering semantics | Authoring surfaces | Same selection chain (phases `annotation`, `scena`) | Authoring-level override inputs, ranked below registry force | `runtime/orchestration_surface.py` L8786–8815, L8817–8830 |
| I13 | Persona capability sources (`persona.capability` ids; scena invocation `capability_id`/`kind.target`; IR `capability` + `provider_candidates`; effective-IR distributed `capability_hints`/`required_capabilities`/`lineage_capabilities`) | Persona metadata; scena invocations; IR surfaces; distributed metadata | Persona/IR domain | `PersonaCapabilityResolutionEngine.infer_capabilities` | Seven-source capability inference feeding deterministic lineage resolution | `persona/capability_resolution.py` L157–266 |
| I14 | Routing-graph semantic fields (edge `precedence`, `match_all`, `capability_add`/`capability_remove`, `metadata_delta`, `active`) | `PersonaRouteNode`/`PersonaRouteEdge` | Persona routing graph | `resolve_capabilities` (precedence-ordered edge walk, cycle detection) | Lineage aggregation and ordering semantics | `persona/capability_resolution.py` L104–128, L268–372 |
| I15 | Namespace + version identity | Registration (default `namespace="workspace"`; semver variant cross-registration) | Category substrate + canonical contract | `validate_invariants` namespace set; `PrecedenceRule.layer_order`; X.6.2 compatibility levels | Ownership separation + version-selection semantic inputs | `execution/canonical_registry_contract.py` L433–434, L452–459; `registry/base_registry.py` L132, L178–186 |

**Answer SR-2 — KNOWN:** fifteen evidenced resolution-input families, each with distinct producer/owner/consumer/significance classifications (C-R6 columns held separate). No single input family spans all resolution decisions; the census is distributed across registration, envelope, authoring, and policy production.

### 4.3 SR-3 — Capability-Aware Behaviour (observed only)

1. **Capability declaration (KNOWN).** 35 `capabilities` implementation sites across 11 category registries, protocol/interface definitions, concrete backends, legacy shims, and CLI backends (§2 item 6). The `RuntimeRegistry` protocol makes `capabilities(name)` a first-class registry verb (`execution/runtime_registry.py` L17–19).
2. **Dual-shape declaration surfaces (KNOWN, observation).** Two `ProviderAdapter`-shaped protocols declare capability returns differently: `providers/adapter.py` L52 → `ProviderBackendCapabilities`; `runtime/runtime_classes.py` L645 → `list[str]`. Recorded as evidence of dual-shape capability declaration; no evaluation of that fact is made.
3. **Persona deterministic capability resolution (KNOWN).** `infer_capabilities` deduplicates and orders inference deterministically by `(capability_id, source, evidence)` (`persona/capability_resolution.py` L258–266); `resolve_capabilities` walks the routing graph with precedence-ordered, context-matched edge selection, aggregates `capability_add`/`capability_remove` along the lineage, detects cycles, and emits lexically ordered `CapabilityRecord`s with `precedence=index` (L268–372); `build_bindings` emits `"selection_profile": "deterministic.lexical"` explicitly (L450–453).
4. **Per-invocation capability binding (KNOWN).** `build_bindings` binds each scena invocation to a capability: explicit `capability_id` > `kind.target` preference if present in resolved set > first resolved ID (L393–410).
5. **Provider deterministic selection chain (KNOWN).** `_build_chorus_provider_invocation_profile` records named selection phases — `registry` (forced provider) > `annotation` (override) > `scena` (default) > `lexicographic` (first sorted candidate) (`runtime/orchestration_surface.py` L8817–8830); candidate sets are narrowed by registry allow/deny and annotation allow/deny before arbitration (L8797–8812).
6. **Admissibility deterministic fallback + checks (KNOWN).** `_resolve_deterministic_selection` resolves each unset selection surface to the first entry of the corresponding allowed set and normalizes tool classes/capabilities to sorted tuples (`runtime/admissibility.py` L439–480); nine capability checks then validate the selection against the envelope and emit diagnostics/violation events (L395–435); the selection is recorded in a `provider_selected` audit event (L377–393) and a nine-field `ProviderSelectionRecord` (L224–234).
7. **Evaluator-level capability checks (KNOWN).** CompatibilityEvaluator responsibilities include capability, scena-step, parameter, metadata, version, federated and lifecycle compatibility checks (`execution/evaluators/compatibility.py` L1–14).

**Answer SR-3 — KNOWN (observed behaviour only):** capability-aware behaviour is evidenced in three domain families — persona capability resolution (deterministic, explicitly labelled `deterministic.lexical`), provider selection (named-phase deterministic chain + admissibility fallback/checks), and evaluator-level compatibility gating. This classification is persona/admissibility/provider-selection domain evidence; it is not recorded as a hub-wide property (that generalization remains authority's exit-(d) determination).

### 4.4 SR-4 — Semantic Decision Authorities (D2)

C-R6 columns held distinct. Multiple roles per surface recorded.

| Role | Evidenced surfaces | Locators |
|---|---|---|
| **Producer** | Registration paths attaching mandatory semantic domains (10 registries, I2); backend capability declarations (35 sites, I1); policy configs (`GovernancePolicy`, `SecurityPolicy`, `FederationPolicy`, `PrecedencePolicy`); authoring sources (persona metadata, scena invocations, IR, annotation effects); provider envelope builder (`rge.provider_capabilities`) | §4.2 I1/I2/I7/I9/I12/I13 locators; `execution/evaluators/precedence.py` L50–63; `execution/evaluators/security.py` L52–72 |
| **Carrier** | `RegistryEntry.metadata_extensions` + hub transport through the `get_entry` pipeline; `EvaluatorMetadata` (evaluator contract); `PersonaRoutingGraph` nodes/edges + `CapabilityBindings`; `RuntimeContext.selected_*`; IR surfaces | `execution/hub.py` L375–417; `execution/evaluators/contract.py` (EvaluatorMetadata, 1:B evidence); `persona/capability_resolution.py` L124–152; `runtime/admissibility.py` L224–234 |
| **Interpreter** | Six canonical evaluators in fixed order (governance → security → precedence → federation → compatibility → replay_sealing); `PersonaCapabilityResolutionEngine` (infer → resolve → bind); `ProviderCapabilityEvaluationEngine` (deterministic selection + nine checks); orchestration selection chain | `execution/evaluators/pipeline.py` L54–61; `persona/capability_resolution.py` L154–462; `runtime/admissibility.py` L370–480; `runtime/orchestration_surface.py` L8762–8830 |
| **Arbitrator** | PrecedenceEvaluator (deterministic conflict resolution, single-winner, tie-breaking); `PrecedenceArbitrationEngine` (block-on-conflict); `_resolve_deterministic_selection` (first-allowed); orchestration selection-phase chain; persona edge-precedence walk | `execution/evaluators/precedence.py` L1–12, L66–79; `execution/precedence_engine.py` (1:B); `runtime/admissibility.py` L439–474; `runtime/orchestration_surface.py` L8817–8830; `persona/capability_resolution.py` L276–318 |
| **Enforcer** | Registration guards + `validate_registry_entry`/`validate_invariants`; mandatory-domain validation (`_validate_metadata_extensions`); evaluator BLOCK diagnostics; X.9 enforcement hooks (last retrieval-time rejection-capable gate); coercion arbitration `RuntimeError`; governance allow-lists; persona `semantic_enforcement` diagnostics; security evaluator trust/immutability | `execution/canonical_registry_contract.py` L406–445, L787–797; `execution/hub.py` L337–358, L419–463 (1:B); `execution/compat/provider_registry_shim.py` L406–411; `execution/evaluators/governance.py` L71; `persona/semantic_enforcement.py` L20–26, L29–44; `execution/evaluators/security.py` L1–13 |

**Answer SR-4 — KNOWN:** all five semantic-decision roles are evidenced with distinct surface populations; several surfaces hold multiple roles (e.g. the six evaluators are both Interpreter and Enforcer; the precedence layer is both Producer-consumer and Arbitrator/Enforcer). No single surface holds all five roles exclusively. Classification only — no role designation or recommendation.

### 4.5 SR-5 — Trust, Precedence and Semantics

1. **Trust (KNOWN — enforcement layer consuming semantic inputs).** Trust levels are produced at discovery/registration (I5), carried on entries, interpreted by three evaluators, and enforced in two theatres (loader gate; runtime federation gate + coercion trust posture). Trust is not itself capability semantics; it constrains resolution outcomes.
2. **Precedence (KNOWN — arbitration layer consuming semantic inputs).** Rank/source/version/trust ordering fields (I6) are consumed by the PrecedenceEvaluator for single-winner deterministic ordering and by the arbitration engine under block-on-conflict. Precedence binds outcomes rather than describing capability.
3. **Namespaces (KNOWN — ownership separation with invariant enforcement).** The namespace field is invariant-checked against the canonical set {stdlib, plugins, workspace, scena} (`execution/canonical_registry_contract.py` L433–434) and participates in precedence layering (`PrecedenceRule.layer_order`, L452–459); chord-domain namespace reservation is domain-local (1:B OBS-B3).
4. **Version (KNOWN — semantic input to compatibility and ordering).** Version participates in X.6.2 compatibility levels, semver-variant lookup, and PrecedenceEvaluator ordering (`_Candidate.version`, L77).
5. **Governance/security gates (KNOWN — enforcement layers).** Postures, allow-lists, tamper/signature invariants, and lifecycle-state blocking consume policy/contract metadata and bind outcomes (`governance.py` L32–37, L71; `security.py` L1–13; invariants L439–443; `compatibility.py` L36–41).

**Answer SR-5 — KNOWN:** trust, precedence, governance, and security function as **enforcement layers consuming semantic inputs**; version compatibility and namespace function as **semantic inputs with enforcement backings**. They are independent concerns with their own contracts, and they influence outcomes at registration (`base_registry.py` L134–158), evaluator pipeline (`hub.py` L375–417), X.9 hooks (L419–463), coercion boundary (`shim.py` L406–411), and domain arbiters. None was found to be a semantic *source* of capability-appropriateness; that role belongs to the capability metadata and selection machinery of SR-3.

### 4.6 SR-6 — Resolution Lifecycle Mapping (D3)

Staged per the Authority Context lifecycle model (session-log §5, "Registry Lifecycle Responsibilities"). Classification per stage: **influences** semantic resolution / **supports** it / **precedes** / **follows** it.

| Lifecycle stage | Relation to semantic resolution | Evidence (locator) |
|---|---|---|
| Registration | **Influences** — mandatory semantic-domain attachment, capability validation, identity hash | `registry/base_registry.py` L134–158, L189–190; I2 locators |
| Discovery | **Precedes** — build-time ingestion; trust metadata attach | `discovery_security_gate.py` L808–945 (1:B OBS-B1) |
| Lookup | **Supports** — identity substrate feeding semantic layers | `registry/base_registry.py` L192–246 (SR-1) |
| Resolution | **The stage itself** — evaluator pipeline + domain selection machinery | `execution/hub.py` L375–417; SR-3 machinery |
| Instantiation | **Follows** — unwrap after gates pass | `execution/hub.py` L1767–1770 (1:B) |
| Activation | **Not located** as a distinct registry-side stage (U-C2-2) | — |
| Execution Routing | **Follows** — engine factory / executor dispatch | `execution/factory.py` L15–19 (1:B) |
| Caching | **Supports** — evaluator cache store; shim adapter cache | `execution/evaluators/cache.py` L15–25 (1:B) |
| Eviction | **Not located** registry-side (U-C2-2) | — |
| Persistence | **ECOS-E boundary** — `ScenaRegistry.persist_to_store` existence recorded; ownership routed (P-6) | `scena/registry.py` L392 (1:B boundary note) |
| Recovery | **Thin** — provenance/replay contracts + assimilated vocabulary (U-C1B-1 carried) | 1:B §4.3 |
| Replay | **Follows/supports** — replay sealing verifies contracts; replay resolution via hub | `execution/evaluators/replay_sealing.py` L1–13; `execution/runtime_replay.py` L658–659 (1:B) |
| Version Selection | **Influences** — semver variants + X.6.2 levels + precedence ordering | `registry/base_registry.py` L178–186; `execution/registry_version_compatibility_contract.py` L18–70 (1:B) |
| Namespace Enforcement | **Influences** — invariant set + precedence layers + chord reservation | `canonical_registry_contract.py` L433–434, L452–459 |
| Trust Enforcement | **Influences** — two theatres + evaluator consumption | SR-5 item 1 |
| Ownership Separation | **Supports** — namespace/trust/workspace boundaries | SR-5 item 3; `docs/registry-contract.md` §4.1 (1:B) |
| Provenance Recording | **Influences** — X.6.1 on every entry; evaluator diagnostics provenance; `ProviderSelectionRecord` audit | `execution/registry_provenance_contract.py` L44–55 (1:B); `runtime/admissibility.py` L224–234 |

**Answer SR-6 — KNOWN:** of the seventeen staged responsibilities, semantic resolution is directly influenced by registration, version selection, namespace enforcement, trust enforcement, and provenance recording; supported by lookup, caching, and ownership separation; preceded by discovery; followed by instantiation, execution routing, and replay. Activation and eviction are not located registry-side (U-C2-2); persistence sits at the ECOS-E boundary; recovery depth is carried (U-C1B-1). Mapping only — no re-attribution or recommendation.

### 4.7 SR-7 — Resolution Information Flow (D4)

```text
ORIGIN (semantic/capability information created)
  registration paths        : mandatory semantic domains + capability validation + identity hash
  backend declarations      : capabilities() metadata models (35 sites)
  runtime envelopes         : provider allowed_* sets · IR compatibility (required_tool_capabilities)
  authoring surfaces        : persona.capability · scena invocation capability_id · IR capability + provider_candidates
  policy surfaces           : GovernancePolicy · SecurityPolicy · FederationPolicy · PrecedencePolicy
        ↓
ENRICHMENT (attached / carried)
  RegistryEntry.metadata_extensions (7 canonical domains, alias-normalised)
  trust attach at discovery · aliases · adapter_config · provider_candidates · lineage_digest
        ↓
INTERPRETATION (semantic decisions derived)
  X.8.2 evaluators (governance → security → precedence → federation → compatibility → replay_sealing)
  PersonaCapabilityResolutionEngine (infer → resolve → build_bindings; deterministic.lexical)
  ProviderCapabilityEvaluationEngine (deterministic first-allowed selection + nine capability checks)
  orchestration selection chain (registry → annotation → scena → lexicographic)
        ↓
ENFORCEMENT (outcomes bound)
  registration guards · evaluator BLOCK diagnostics · block-on-conflict arbitration
  X.9 hooks (last retrieval-time rejection-capable gate) · coercion arbitration RuntimeError
  persona semantic_enforcement (canonical ordering + required distributed keys)
        ↓
TERMINATION (typed outcomes + records)
  RegistryEntry / adapter instance / typed failure
  CapabilityBindings (persona / scena / IR) · ProviderSelectionRecord · RuntimeAuditEvent
```

**Answer SR-7 — KNOWN:** semantic information originates in five evidenced producer families, is enriched onto entries/bindings at registration and discovery, is interpreted by the evaluator pipeline and three domain selection machineries, is enforced at guards/gates/hooks, and terminates in typed resolution outcomes and audited selection records. The flow describes semantic-information movement, not execution flow; no ungated semantic path was located between enrichment and enforcement for hub-mediated resolution (1:B C1/C2; the CLI extraction composition binds later at registration/lookup — 1:B C3/RC-6).

### 4.8 SR-8 — O3 Evidence Assessment (D6)

**Evidenced semantic-resolution elements (KNOWN).**

1. Capability metadata models + `capabilities()` registry verb, 35 sites (SR-3 item 1).
2. Persona deterministic capability resolution with explicit `selection_profile: "deterministic.lexical"` (`persona/capability_resolution.py` L450–453).
3. Provider deterministic selection: named phases (`orchestration_surface.py` L8817–8830) + admissibility first-allowed fallback and nine checks (`runtime/admissibility.py` L439–480, L395–435).
4. Evaluator-level capability/compatibility gating (`execution/evaluators/compatibility.py` L1–14) within the one canonical pipeline (`execution/evaluators/pipeline.py` L54–61).
5. Seven-domain canonical semantic-contract vocabulary on every entry (I2).

**Not evidenced (KNOWN negatives).**

1. Capability-*ranked lookup at lookup time* — no lookup surface ranks candidates by capability match; the substrate is identity + semver variant (SR-1).
2. A single hub-wide semantic-selection mechanism spanning all registries — capability selection is domain-distributed (persona, provider-selection, admissibility); hub lookup itself validates rather than selects (SR-1, SR-3).

**Exit-(d) artefact layer (KNOWN, boundary fact).** `tests/results/ECOS/ECOS-C/` exists and is empty at survey time (terminal `ls -la`, 2026-10-20: directory present, zero entries). This read-only unit executed no tests and recorded no validation artefacts. Whether exit (d) — "semantic (capability-aware) resolution behaviour evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-C/`" — is satisfied is a tranche-level determination for authority.

**Answer SR-8 — classification only: Partly Evidenced** (outcome class **Partially Evidenced**). Capability-aware resolution behaviour is evidenced in the persona, provider-selection, admissibility, and evaluator-gating domains; a hub-wide capability-aware selection semantics and capability-ranked lookup are not evidenced. No recommendation, no designation, no exit determination.

## 5. Deliverables Index (D1–D6)

| Deliverable | Location in this record |
|---|---|
| D1 — Semantic Resolution Input Census | §4.2 (I1–I15, producer/owner/consumer/significance) |
| D2 — Semantic Authority Map | §4.4 (Producer/Carrier/Interpreter/Arbitrator/Enforcer) |
| D3 — Resolution Lifecycle Mapping | §4.6 (17-stage table) |
| D4 — Semantic Information Flow Diagram | §4.7 (origin → enrichment → interpretation → enforcement → termination) |
| D5 — Capability-Aware Resolution Assessment | §4.1 + §4.3 (Hybrid class; three evidenced domain families) |
| D6 — O3 Semantic Posture Assessment | §4.8 (Partially Evidenced, classification only) |

## 6. Success Condition Check (directive §6)

| Directive question | Recorded answer | Recommendation made? |
|---|---|---|
| What information participates in semantic resolution? | Fifteen input families (I1–I15): capability metadata, seven canonical contract domains, compatibility/replay-sealing contracts, trust, precedence inputs, governance posture, IR compatibility, envelope allowed-sets, selection state, registry/annotation/scena policy, persona/IR sources, routing-graph fields, namespace+version identity (SR-2) | No |
| What makes resolution capability-aware? | Consumption of capability descriptions/requirements by selection and gating machinery — persona inference + deterministic binding, provider allowed-set selection, nine admissibility checks, evaluator compatibility checks (SR-3) | No |
| Who interprets those semantics? | Six canonical evaluators (fixed order); `PersonaCapabilityResolutionEngine`; `ProviderCapabilityEvaluationEngine`; orchestration selection chain (SR-4 Interpreter row) | No |
| Who enforces those semantics? | Registration guards + invariants + mandatory domains; evaluator BLOCK; arbitration (block-on-conflict); X.9 hooks; coercion `RuntimeError`; persona semantic enforcement (SR-4 Enforcer row) | No |
| How does semantic information move through the resolution model? | Origin (5 producer families) → enrichment → interpretation → enforcement → typed termination + audit records (SR-7/D4) | No |
| What semantic-resolution capability already exists relative to O3? | **Partially Evidenced** — capability-aware behaviour evidenced in persona/provider-selection/admissibility/evaluator domains; hub-wide selection semantics and capability-ranked lookup not evidenced; exit-(d) artefact layer empty at survey (SR-8/D6) | No |

## 7. Unknowns

| ID | Unknown | Evidence boundary |
|---|---|---|
| U-C2-1 | Whether any lookup surface ranks candidates by capability match at lookup time | None located (SR-1); selection evidenced only in persona/provider-selection/admissibility domains |
| U-C2-2 | Registry-side activation and eviction lifecycle depth | No distinct activation stage or eviction machinery located beyond cache scopes (SR-6); adjacency to persistence/memory noted at the ECOS-E boundary |
| U-C2-3 | Full consumer set of `required_tool_capabilities` | Single consumer located (`runtime/admissibility.py` L452–454); no exhaustive consumer census performed |
| U-C2-4 | Exit-(d) validation-artefact population | `tests/results/ECOS/ECOS-C/` empty at survey (2026-10-20); this unit is read-only and executed no tests |
| U-C1B-1 (carried) | Recovery-lifecycle depth beyond provenance/replay contracts + assimilated vocabulary | 1:B §7 |
| U-C1A-2 (carried) | Runtime enforcement site of the documented hub→stdlib actor fallback | 1:B §7 |
| U-C1-1 (carried) | Legacy-vs-hub production usage share | Census §U |
| U-C1A-1 (**CLOSED this session**) | Intra-pipeline evaluator ordering beyond arbitration-last | Answered: `execution/evaluators/pipeline.py` L54–61 — `CANONICAL_EVALUATOR_ORDER` = governance → security → precedence → federation → compatibility → replay_sealing; `EvaluatorInvocationContext` subsets at L43–81. Closure recorded here; predecessor record not modified. |

## 8. Consistency Verification

| # | Claim | Primary locator | Cross-check | Result |
|---|---|---|---|---|
| 1 | SR-1 Hybrid: identity lookup substrate + semantic layer above | `registry/base_registry.py` L192–246; `runtime/orchestration_surface.py` L8817–8830 | 1:B §4.1 E3 (lookup ungated at category level); hub pipeline `execution/hub.py` L375–417 | PASS |
| 2 | Capability verb uniformity (35 sites) | `execution/runtime_registry.py` L17–19 + grep pages (offsets 0/20) | 11 category registries + interfaces + backends + shims + CLI §2 item 6 | PASS |
| 3 | Deterministic persona selection, explicit profile | `persona/capability_resolution.py` L450–453 (`"selection_profile": "deterministic.lexical"`) | Deterministic sorts L258–266, L276–282 | PASS |
| 4 | Deterministic provider selection chain + fallback | `runtime/orchestration_surface.py` L8817–8830; `runtime/admissibility.py` L439–474 | `provider_selected` audit event L377–393; retry record `execution/provider/retry_fallback_runtime.py` L62–68 | PASS |
| 5 | Canonical evaluator order (closes U-C1A-1) | `execution/evaluators/pipeline.py` L54–61 | Positional docstrings: governance L1–5 "first evaluator"; security L3–4 "second"; precedence L3–4 "third"; federation L3–4 "fourth"; compatibility L3–4 "fifth"; replay_sealing L3–4 "final" | PASS |
| 6 | Nine capability checks align with `ProviderSelectionRecord` fields | `runtime/admissibility.py` L395–435 vs L224–234 | Audit event field set L377–393 | PASS |
| 7 | Mandatory semantic domains at registration (10 registries) | I2 locators (§4.2) | Alias normalisation `registry/base_registry.py` L104–114 | PASS |
| 8 | Canonical invariant set | `execution/canonical_registry_contract.py` L406–445 | `validate_registry_entry` docstring L787–797 ("single authoritative validation function") | PASS |
| 9 | Trust consumed by three evaluators | `security.py` L41–49; `federation.py` L63–72; `precedence.py` L76 | Attach theatre `discovery_security_gate.py` L808–945 (1:B OBS-B1) | PASS |
| 10 | Exit-(d) artefact layer empty at survey | Terminal `ls -la tests/results/ECOS/ECOS-C/` (2026-10-20, zero entries) | `find_path` match (directory only) | PASS |
| 11 | Non-goals honored (wording audit: no design/consolidation/adoption/replacement/ADR/implementation language in findings) | Full-record audit (this §8 row) | §4–§6 checked — classification vocabulary only | PASS |

## 9. Reconciliation

**PENDING** — disposition occurs at tranche reconciliation (DECOR-ECOS.3). No reconciliation claim is made in this record.
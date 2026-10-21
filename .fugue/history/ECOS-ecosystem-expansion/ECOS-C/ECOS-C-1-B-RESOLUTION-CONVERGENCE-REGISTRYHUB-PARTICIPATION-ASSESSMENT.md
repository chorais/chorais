# ECOS-C:1:B — Resolution Convergence & RegistryHub Participation Assessment

```text
Work unit:      ECOS-C:1:B (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  Resolution Convergence & RegistryHub Participation Assessment
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
Predecessors:   ECOS-C:1 (Registry-Family Census) · ECOS-C:1:A (Resolution Authority & Termination Analysis)
```

**Constraints honored:** directive non-goals verbatim — **no consolidation recommendation**; **no RegistryHub adoption recommendation**; **no RegistryHub replacement recommendation**; **no ADR created or amended**; **no implementation commissioned**; **no refactoring commissioned**; **C-2 untouched (C-R7)**; **no new registry architecture defined**; **no plugin architecture defined**; **ECOS-D concerns not absorbed**; **ECOS-E concerns not absorbed**. Rulings: **C-R1** classification-first throughout; **C-R2** resolution surfaces before any unification question; **C-R3** Single Resolution as interpretive lens only; **C-R4** classification before implementation; **C-R5** duplication lessons active (apparent duplication ≠ authority conflict; multiple paths ≠ multiple pipelines; multiple compositions ≠ multiple resolutions); **C-R6** ownership / authority / execution / resolution held as separate classification columns in every census row; **C-R8** FM-M1/M2/M3 trial posture, no version-header alignment; **C-R9** P-S4–P-S8 re-adopted, none engaged by this read-only unit. Routed-away estates observed as boundary evidence only, never absorbed (P-5/P-8 → DX Programme; P-6 + persistence surfaces → ECOS-E; Sutarti/distributed substrate/mesh/chaos domains non-goals; XM8 programme-close discipline unchanged). Read-only — no code, test, spec, grammar, or protected-area writes; suite untouched (static survey — nothing executed, suite-green clause not exercised).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §10 R-1 stream + **APPROVED WITH AMENDMENTS** rulings C-R1…C-R6 (`DECOR.md` §Governance Rulings). Predecessor evidence: `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` + `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md` (both COMPLETE). Commissioning authority act: "This is how I would draft it for commissioning — ECOS-C:1:B …" (2026-10-20, session-log §6) with core question, RC-1…RC-7, non-goals §4, deliverables D1–D5, success condition §6. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; exit expectations (b)/(c) engaged as evidence questions only (§3, §6). |
| **Work unit** | This record. Commissioned by authority directive 2026-10-20 (session-log §6). FM-M2 canonical ID `ECOS-C:1:B`, variant of `ECOS-C:1`. |
| **Evidence** | §4–§8 below. Every determination carries `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

Predecessor chain: **ECOS-C:1** established *what registry families exist*; **ECOS-C:1:A** established *how authoritative resolution flows* (begin/terminate/decide/precedence/trust/mediation/competition). **ECOS-C:1:B** investigates *how and where those resolution paths converge*, *whether a single authoritative resolution model exists*, and *what role RegistryHub actually plays within that model* — per the commissioning directive. The objective is resolution-model classification, not registry consolidation.

**Core investigation question (verbatim):** "Can multiple registry-entry and capability-resolution paths participate in one authoritative resolution model, and if so, where does authoritative resolution become binding?"

**Definitions used:**

- **Convergence point** — an evidenced layer at which independently-entered resolution paths come to share machinery, data, or governance.
- **Binding point** — the evidenced last rejection-capable gate after which a resolution outcome is authoritative and further participation is impossible (success or typed failure).
- **Resolution model** — the evidenced composition of entry surfaces, contracts, trust, precedence, and pipeline through which resolution outcomes are produced.

## 2. Method — Survey Performed (read-only, with locators)

1. **Predecessor consumption:** `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` (families §F1–F11, C-R2 answer, unknowns U-C1-1…3) and `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md` (RA-1…RA-7, handoff boundaries HB-1…HB-3, observations OBS-1…OBS-6). **Locator audit:** a path-verification `find` (2026-10-20) confirmed true locations of all cited files; four locator imprecisions in the 1:A record (and mirrored census/session-log citations) were corrected in place: `runtime/node_executor.py` → `execution/node_executor.py`; `execution/execution_engine_factory.py` → `execution/factory.py`; `runtime/runtime_replay.py` → `execution/runtime_replay.py`; `compat/provider_registry_shim.py` → `execution/compat/provider_registry_shim.py`. No finding text changed — locator precision only.
2. **New targeted reads:** `cli/registry_loader.py` L120–200 (stdlib extraction + hub supplementary + fallback semantics); `execution/compat/provider_registry_shim.py` L100–200 (LegacyProviderRegistryShim facade) and L340–470 (`coerce_runtime_registry_hub`: security gate → arbitration → governance projection → hub construction); `registry/base_registry.py` L90–265 (register guards, identity contract, semver variants, get/get_entry); `runtime/scena_executor.py` L405–440 (`_resolve_scena`: full-pipeline `get_scena` then subordinate direct category access); `execution/registry_version_compatibility_contract.py` L1–70 (X.6.2); `execution/registry_provenance_contract.py` L1–55 (X.6.1).
3. **Entry-surface call-site census (package-wide greps, `chorais/chorais/**/*.py`, tests excluded):** `\.get_entry\(` — 27 matches across 3 pages (offsets 0/20/40; all pages reviewed, census closed): 11 hub-accessor internal sites (`execution/hub.py` L1781–L2434), hub-side callers (`execution/runtime_replay.py` L658, `scena/execution_envelope.py` L1296, `runtime/scena_executor.py` L423 subordinate), 8 category-registry overrides (cluster L124, memory L150, persona L125, pipes L102, providers L201, safety L121, scena L257, workspace L101), category-internal lifecycle/registration uses (`pipes/registry.py` L164; `scena/registry.py` L281/L335/L347/L392). `\.get_backend\(` — 4 matches: `execution/node_executor.py` L88 (sole production consumer), shim L147/L162 (bridge), `execution/registry.py` L14 (docstring). `recover|restart` (case-insensitive) — first page (20 matches) reviewed: recovery/restart evidence located in provenance/replay contracts and assimilated vocabulary; mesh/chaos matches flagged as non-goal domain, not absorbed.
4. **Execution-factory locate:** `class ExecutionEngineFactory` → `execution/factory.py` L15–19 ("Factory for creating execution engines by mode", `SUPPORTED_MODES = ("sync", "mock")`).

## 3. Recorded Baseline Expectations (verbatim basis)

> "Can multiple registry-entry and capability-resolution paths participate in one authoritative resolution model, and if so, where does authoritative resolution become binding?" — commissioning directive core question (session-log §6, 2026-10-20).

> "ECOS-C should optimise for Single Resolution, not Single Registry. … The objective is to understand whether authoritative semantic resolution occurs through a coherent, evidence-backed resolution model, regardless of how many supporting structures participate in that process." — Authority Context, session-log §5 (FM-M3 first live trial, 2026-10-20).

> OBS-1 "The evidenced runtime capability-resolution composition is hub-funnelled: every production runtime caller located begins at hub accessors" and OBS-2 "Four evidenced surfaces resolve authoritative content outside hub accessors … None is classified as a competing authoritative capability-resolution path under C-R5 tests." — `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md` §6.

> Exit (b): "One deterministic resolution model demonstrated across the unified registry surfaces — no competing authoritative resolution paths (Single Resolution)." / Exit (c): "RegistryHub evidenced as the definitive local registry entrypoint." — `DECOR.md` §Exit Expectations. Engaged as evidence questions only; determinations remain authority's at tranche level.

## 4. Findings — RC-1 … RC-7

### 4.1 RC-1 — Entry Surface Census (existence only)

| # | Entry surface | Locator | Begin form |
|---|---|---|---|
| E1 | Hub typed accessors (get_provider / get_memory_backend / get_safety_pipeline / get_persona / get_cluster / get_pipe / get_chain / get_scena / execute_pipe / execute_chain / get_metadata) — all internally call `self.get_entry(category, name)` | `execution/hub.py` L1781, L1796, L1811, L1821, L1831, L1843, L1861, L1927–1928, L1938, L2335–2336, L2433–2434 | Runtime object / metadata request |
| E2 | Hub generic accessor `get_entry(category, name)` | `execution/hub.py` L375–379 | Runtime metadata request |
| E3 | Category-registry entrypoints — `get` / `get_entry` overrides on 8 subclasses (exact-match then semver-variant, `KeyError` on miss; no evaluators/hooks at this level) | `registry/base_registry.py` L192–246; overrides: `cluster/registry.py` L124, `memory/registry.py` L150, `persona/registry.py` L125, `pipes/registry.py` L102, `providers/registry.py` L201, `safety/registry.py` L121, `scena/registry.py` L257, `workspace/registry.py` L101 | Direct category-level lookup |
| E4 | CLI `RegistryLoader.load()` — stdlib-primary extraction + hub supplementary extraction into loader-owned entries | `cli/registry_loader.py` L161–195 | CLI load composition |
| E5 | Chord stdlib resolution — `StdlibRegistry` / `StandardLibrary`, `namespace.Name@version` grammar (same grammar enforced in shim `_split_ref` L460–466) | `chord/stdlib/loader.py` L645, L1764 | Chord-domain identity load/lookup |
| E6 | Legacy engine path — `NodeExecutor.execute_node` → `registry.get_backend(provider_name)`; `ExecutionEngineFactory.create` (modes sync/mock). Sole production `get_backend` consumer (plus shim bridge L147/L162 and docstring `execution/registry.py` L14) | `execution/node_executor.py` L86–90 (call at L88); `execution/factory.py` L15–19+ | Backend resolution for node execution |
| E7 | Scena-facing paths — `_resolve_scena`: full-pipeline `self._hub.get_scena(run_id)` first (L421), then subordinate direct `scena_registry.get_entry(run_id)` (L422–423) inside try/except for metadata/adapter-binding extraction only; plus `scena/execution_envelope.py` `_safe_get_entry` → `hub.get_entry` (L1294–1298) | `runtime/scena_executor.py` L419–433; `scena/execution_envelope.py` L1296 | Run-scoped scena resolution |
| E8 | Hydration paths — `hub.get_provider` / `hub.get_persona` | `runtime/hydration.py` L872–874, L918–920 | Startup hydration |
| E9 | Runtime replay path — `hub.get_entry("scenas", run_id)` | `execution/runtime_replay.py` L658–659 | Replay reconstruction |
| E10 | CLI-effective-IR path — `_CliScenaRegistry` (minimal scena→chorus contract) consumed by `EffectiveIRBuilder` via `_load_effective_ir_parts` | `cli/runtime_cli.py` L177–187, L230–234 | CLI IR-build resolution |
| E11 | Build-time ingestion entries — loader/discovery machinery feeding category registries (workspace overlays, provider adapters, manifest discovery) | `execution/discovery.py` builder/discover machinery (census §F5/F6); `discovery_security_gate.py` L538–542 | Registration-time ingestion |
| E12 | Governance-profile resolver — `DefaultGovernanceProfileResolver` (governance domain; existence recorded, domain-peripheral per 1:A OBS-5, excluded from convergence analysis) | `runtime/governance_profile_resolver.py` L161 | Governance profile resolution |

**Answer RC-1 — KNOWN:** twelve evidenced entry surfaces (E1–E12), enumerated existence-only per the directive. The package-wide `get_entry` grep is closed (27 sites, all accounted in the table); the `get_backend` grep is closed (4 sites). No additional resolution entry surface was located beyond E1–E12.

### 4.2 RC-2 — Resolution Convergence Analysis

**C1 — Hub-internal convergence (KNOWN).** All hub accessors (E1) converge into the single `get_entry` pipeline (`execution/hub.py` L375–417): canonicalize → `get_registry` → category lookup → assert valid → X.8.2 evaluators → arbitration → X.9 hooks → return entry. Convergence layer: **hub resolution pipeline**.

**C2 — Legacy→hub convergence, governed coercion (KNOWN).** `coerce_runtime_registry_hub` (`execution/compat/provider_registry_shim.py` L330–457): (i) a value already a `RuntimeRegistryHub` is returned as-is (L434–435); (ii) a duck-typed hub (providers/memory/safety[/personas/clusters]) is normalized into a `RuntimeRegistryHub` (L437–446); (iii) a legacy surface (`get_backend`) is wrapped — `LegacyProviderRegistryShim` / `LegacyPersonaRegistryShim` / `LegacyClusterRegistryShim` ("Read-only ProviderRegistry-compatible facade over the legacy execution registry", L113–114) — and a **new `RuntimeRegistryHub` is constructed** from the wrapped registries (L448–457). The coercion is governed end-to-end: X.7.4 loader security gate (`run_loader_discovery_security_gate_authoritative`, L357–365), precedence arbitration with `security_trust_level="guest"` and **`RuntimeError` unless `terminal_state == DOMINANT`** ("Precedence conflict for governor:coerce_runtime_registry_hub in runtime_hub_coercion", L366–411), governance projection `governance_override_semantics: ["legacy_compatibility_posture"]` with deprecation stage `active` (L413–432). Convergence layer: **hub composition (coercion terminates in hub construction)**.

**C3 — CLI loader dual-source extraction (KNOWN).** `RegistryLoader.load()` extracts entries from the stdlib registry (`_extract_from_stdlib_registry`, L166) **and** from a built hub (`_load_via_hub` → `RuntimeRegistryHubBuilder` → `_extract_entries_from_hub`, L173–195); if stdlib is missing, the hub builder is the fallback with a warning (L167–171); hub loading is optional and failure-swallowed (L174–178). Convergence layer: **CLI extraction composition** (both sources consumed into loader-owned entries).

**C4 — Chord↔runtime governed handoff (KNOWN, docstring-level; U-C1A-2 carried).** "Actor resolution still falls back to the stdlib scope inside the single resolver path when the hub does not carry the requested actor" (`cli/cognition_integration.py` L108–120); chord→runtime derivation is a single authoritative chain (`runtime/scena_persona_builder.py` L92–106, S7 posture). The chord stdlib authority itself shows **no convergence into hub machinery** — it remains a sibling authority joined by documented handoff.

**C5 — Runtime caller convergence (KNOWN).** Hydration (E8), replay (E9), executors, and the execution envelope all begin at hub accessors (1:A §4.2); their convergence layer is the **hub resolution pipeline**.

**Convergence map (D1):**

| Entry surface | Begins at | Converges at | Governing gates passed on the way | Termination |
|---|---|---|---|---|
| E1/E2 hub accessors | hub accessor | `get_entry` pipeline (C1) | evaluators → arbitration → X.9 hooks | `RegistryEntry` / adapter instance / typed failure |
| E7 scena (run-scoped) | `hub.get_scena` full pipeline; direct category access subordinate (metadata only, try/except) | `get_entry` pipeline (C1) | full pipeline first; direct access post-gate | `ScenaConfig` binding check / metadata |
| E8 hydration, E9 replay | hub accessors | `get_entry` pipeline (C1) | as E1 | as E1 |
| E6 legacy engine path | `NodeExecutor` → `get_backend` | **hub composition via coercion** (C2) | X.7.4 security gate → arbitration (guest, block-on-conflict) → governance projection | wrapped adapter inside constructed `RuntimeRegistryHub` |
| E4 CLI loader | `load()` | **CLI extraction composition** (C3) consuming stdlib AND hub | registration-time guards apply when entries re-register; extraction itself ungated | loader-owned entry set |
| E5 chord stdlib | `StandardLibrary.load_all` / `Name@version` lookup | **no convergence into hub machinery** — governed handoff only (C4) | chord load-order + namespace reservation (domain-local) | chord-domain artifact / runtime handoff |
| E10 CLI effective-IR | `_CliScenaRegistry` | none located (CLI-local) | none evidenced | chorus keys / effective IR |
| E11 build-time ingestion | loader/discovery | **category registries** (registration) | `register()` guards + identity hash + validation diagnostics (`registry/base_registry.py` L134–158, L189–190); trust metadata attach (`discovery_security_gate.py` L876–945) | registered entry |
| E12 governance profiles | resolver | none (separate governance domain) | — | profile object |

**Answer RC-2 — KNOWN:** independently-entered paths evidence convergence at a **combination** of layers: the hub `get_entry` resolution pipeline (E1/E2/E7/E8/E9), hub composition via governed coercion (E6), and the CLI extraction composition consuming both stdlib and hub (E4). The chord stdlib domain (E5) evidences no structural convergence — only a governed handoff — and E10/E12 remain composition-local/separate-domain. No convergence layer was located that is ungated where paths meet: every evidenced meeting point passes either the resolution pipeline, the coercion governance set, or registration-time guards.

### 4.3 RC-3 — Responsibility Distribution (D2)

C-R6 columns held distinct in every row. Owner = owning surface/package; Authority = deciding rules; Execution surface = where the work happens; Resolution surface = role in producing resolution outcomes.

| Responsibility | Owner | Authority | Execution surface | Resolution surface | Locators |
|---|---|---|---|---|---|
| Discovery | `chorais/execution/` loader machinery | trust defaults by source type; static-over-discovered rule | `execution/discovery.py` builder/discover; `discovery_security_gate.py` (package root) | Build-time ingestion into category registries | `discovery.py` L854–856, L2113, L2188–2192; `discovery_security_gate.py` L7–11, L538–542, L808–945 |
| Lookup | `chorais/registry/` substrate + 8 category subclasses | exact-then-semver-variant order; `KeyError` on miss | `BaseCategoryRegistry.get/get_entry`; overrides | Entry-existence supply for all pipelines | `registry/base_registry.py` L192–246; override locators §4.1 E3 |
| Trust evaluation | gate machinery (loader theatre) + hub (runtime theatre) | GUEST/TRUSTED/AUTHORIZED defaults; X.8.3 stage; federation gate | `discovery_security_gate.py`; `execution/hub.py` `_enforce_entry_federation` | Trust gate before termination | `discovery_security_gate.py` L808–865; `hub.py` L556–560; `registry_security_gate_contract.py` L44–54; X.6.1 trust levels `execution/registry_provenance_contract.py` L18–24 |
| Precedence arbitration | `chorais/execution/` | `_CATEGORY_RANK`; block-on-conflict; six-layer deterministic contract | `PrecedenceArbitrationEngine`; five invocation sites; `_enforce_entry_precedence` | Arbitration authority for evaluator signals | `execution/precedence_engine.py` L159+; `registry_precedence_overlay_contract.py` L17–63; 1:A §4.5 |
| Namespace management | `chord/stdlib/` (domain) + registration defaults | `namespace.Name@version` grammar; stdlib/plugin/workspace reservation; registration `namespace="workspace"` default | `chord/stdlib/loader.py` reservation; `BaseCategoryRegistry.register` | Namespace isolation for chord identities and registrations | `chord/stdlib/loader.py` L391–420; `registry/base_registry.py` L132; `docs/registry-contract.md` §4.1 |
| Version selection | category substrate + X.6.2 contract | compatibility levels STRICT/MINOR_FLEXIBLE/PATCH_FLEXIBLE; deprecation stages ACTIVE→SOFT→HARD→REMOVED | semver variant cross-registration + variant lookup | Version-tolerant lookup across formats | `registry/base_registry.py` L178–186, L192–246; `execution/registry_version_compatibility_contract.py` L18–70 |
| Instantiation | hub unwrap + engine factory | adapter_config adapter, fallback registry.get; mode selection sync/mock | `_unwrap_adapter`; `construct_registry_entry`; `ExecutionEngineFactory.create` | Metadata→instance termination | `execution/hub.py` L1767–1770, L395–406; `execution/factory.py` L15–19+ |
| Execution routing | engine factory + runtime executors | SUPPORTED_MODES (sync/mock); executor selection | `NodeExecutor.execute_node`; persona/scena executors | Post-resolution dispatch (not registry resolution itself) | `execution/factory.py` L15–19+; `execution/node_executor.py` L86–90; `runtime/persona_executor.py` L440–442 |
| Caching | hub + evaluator store + shim cache | scope-keyed cache scopes; adapter cache in shim | hub evaluator/runtime caches; `EvaluatorCacheStore`; `LegacyProviderRegistryShim._adapter_cache` | Performance surface parallel to resolution | `execution/hub.py` L203–221 (census §F1); `execution/evaluators/cache.py` L15–25; `execution/compat/provider_registry_shim.py` L118, L153 |
| Replay | replay machinery + scena registry | X7R replay-sealing domain; behavioural replay validation | `execution/runtime_replay.py`; `evaluators/behavioral.py` L116+; `RestartEventChain` replay contracts | Replay reconstruction through hub resolution | `execution/runtime_replay.py` L658–659; `execution/evaluators/contract.py` L42; `cli/runtime_cli.py` L748 |
| Recovery | provenance/replay contracts + assimilated vocabulary | recovery-action vocabulary with one authority (ECOS-A WU-3D D3 assimilation); restart chain in provenance | `RegistryProvenance.restart_chain`; `RestartEventChain`; admissibility vocabulary | Restart/recovery metadata carried by resolution provenance — **no dedicated registry-side recovery engine located** (the dormant recovery-engine ladder was assimilated; depth UNKNOWN → U-C1B-1) | `execution/canonical_registry_contract.py` L156; `runtime/admissibility.py` L672–673; `cli/runtime_cli.py` L662, L748 |
| Provenance | X.6.1 contract + registration identity | trust/signature/tamper status models; identity-contract hash at registration | `RegistryProvenanceSource`; `DiagnosticProvenance`; `build_identity_contract` + `compute_identity_hash` | Provenance recorded on every registered entry and diagnostic | `execution/registry_provenance_contract.py` L44–55; `execution/evaluators/contract.py` L57–76; `registry/base_registry.py` L149–157 |

**Boundary note (flagged, not absorbed):** `ScenaRegistry` carries category-level lifecycle machinery — `get_scena` L281, `promote_scena` L335, `_transition` L347, `persist_to_store` L392 (`scena/registry.py`). The `persist_to_store` surface touches persistence; persistence/memory ownership is routed to ECOS-E (P-6 boundary). Recorded as existence evidence only; the ownership question is not adjudicated here.

**Answer RC-3 — KNOWN (one UNKNOWN):** the twelve resolution-lifecycle responsibilities are distributed across distinct named surfaces with separable owner/authority/execution/resolution classifications; no single surface owns all twelve. Recovery depth beyond provenance/replay contracts and the assimilated vocabulary is UNKNOWN (U-C1B-1).

### 4.4 RC-4 — Resolution Model Assessment (D4)

**Shared elements (KNOWN).** One evaluator pipeline + one arbitration engine + one X.9 hook set + one unwrap serve every hub-mediated path (C1). Legacy surfaces, when they meet the runtime boundary, are wrapped **into** hub composition under the full governance set (C2). Canonical contracts are common: X.6.1 provenance and X.6.2 version compatibility apply to registry entries generally (`execution/registry_provenance_contract.py` L1–5; `execution/registry_version_compatibility_contract.py` L1–5), and registration-time identity hashing is uniform (`registry/base_registry.py` L149–157).

**Partially shared elements (KNOWN).** The chord stdlib domain resolves chord identities under its own load-order/namespace machinery with a governed handoff to the runtime composition (C4) — shared at the contract/handoff level, structurally separate. The CLI loader composes both sources at extraction time but its extraction act is itself ungated (gates apply at registration/lookup) (C3).

**Competing models (none evidenced).** The 1:A RA-7 negative finding stands and is reinforced: the coercion path actively prevents competing authority — arbitration raises on non-dominant state and the legacy surface enters with `security_trust_level="guest"` (`execution/compat/provider_registry_shim.py` L374, L406–411).

**Answer RC-4 — KNOWN (descriptive):** evidence supports a **partially shared model**: hub-mediated runtime capability resolution is one shared model; the chord stdlib domain participates via governed handoff rather than structural sharing; the legacy estate participates via governed coercion into hub form. The "competing models" outcome is not evidenced; "fully shared" is not evidenced either (chord structural separation and CLI extraction-composition boundaries are real). No recommendation is made.

### 4.5 RC-5 — RegistryHub Classification (D3, evidence-only)

Evidenced roles of `RuntimeRegistryHub`:

1. **Category-registry composition** — holds one registry per category (9 core + optional ingress/governors + extensible extras), immutable after construction (`execution/hub.py` L191–195, L264–284, L314–318).
2. **Resolution-enforcement pipeline host** — `get_entry` runs the X.8.2 evaluator pipeline and X.8.6.5 arbitration inside the retrieval path (L375–417; `execution/runtime_evaluator_invocation.py` L1894–1910).
3. **X.9 enforcement choke point** — governance, protected-core identity, precedence-policy, shim-lifecycle, and federation gates at `_run_entry_enforcement_hooks` (L419–463, L450–560).
4. **Termination/unwrap surface** — typed accessors terminate at `_unwrap_adapter` instances (L1767–1847).
5. **Convergence target** — coercion of legacy/duck-typed surfaces terminates in `RuntimeRegistryHub` construction (C2, L434–457); the hub is additionally a supplementary source in the CLI extraction composition (C3, L173–195).

Explicitly **not** evidenced, and therefore not classified as:

- **Registry-of-registries** — no meta-registration semantics (registries registering registries) were located; the hub holds category registries directly and exposes accessors.
- **Discovery surface** — discovery is build-time loader machinery feeding category registries (`execution/discovery.py`; census §F5/F6); the hub consumes discovered/registered state.
- **The authority** — authority designation is exit expectation (c), withheld per directive.

**Answer RC-5 — KNOWN (classification only):** on the evidence, RegistryHub is best classified as a **composite responsibility** surface: category-registry composition + resolution-enforcement pipeline host + X.9 choke point + termination/unwrap + convergence target. No designation, no promotion, no architectural recommendation.

### 4.6 RC-6 — Resolution Binding Point

**Registration-time binding (KNOWN).** `BaseCategoryRegistry.register` enforces capability validation, registration guards, canonical identity contract with computed hash, and metadata validation, then emits authoritative validation diagnostics (`registry/base_registry.py` L134–158, L189–190). An entry that survives `register()` is bound at the category level.

**Retrieval-time binding, hub pipeline (KNOWN).** Within `get_entry`, the last evidenced rejection-capable gate before termination is the X.9 enforcement-hook set (`execution/hub.py` L419–463; PermissionError families L450–560) — after evaluators (BLOCK severity, L337–358) and arbitration (block-on-conflict). Once hooks pass, `_unwrap_adapter` terminates the resolution (L1767–1770).

**Arbitration binding at the coercion boundary (KNOWN).** For legacy surfaces entering via coercion, binding occurs at arbitration: `RuntimeError` unless `PrecedenceResultState.DOMINANT` (`execution/compat/provider_registry_shim.py` L406–411) — followed by hub construction.

**Extraction is not binding (KNOWN).** CLI `RegistryLoader` extraction (C3) composes entries without retrieval-time gates; binding for those entries occurs when they are registered/looked up through gated surfaces.

**Answer RC-6 — KNOWN (classification, no selection):** authoritative resolution becomes binding at a **combination** of layered points — registration-time guards (category level), evaluator/arbitration gates, and the X.9 enforcement-hook set as the last retrieval-time rejection-capable gate in the hub pipeline, with arbitration as the binding gate at the coercion boundary. This is a classification exercise; no single binding point is selected or promoted.

### 4.7 RC-7 — Single Resolution Assessment (descriptive; C-R3 lens)

Evidenced structure:

```text
Multiple entry surfaces (E1–E12, RC-1)
        ↓
Shared canonical contracts (X.6.1 provenance · X.6.2 version compatibility · registration identity hash)
        ↓
Shared trust model — two theatres (loader gate → X.8 runtime enforcement)
        [chord domain: separate namespace protection, governed handoff]
        ↓
Shared precedence model — six-layer deterministic contract + one arbitration engine, block-on-conflict
        [chord domain: separate load-order/shadowing, domain-local]
        ↓
Shared resolution pipeline — get_entry: evaluators → arbitration → X.9 hooks → unwrap
        [legacy estate: coerced INTO hub composition under security gate + arbitration + governance projection]
        ↓
Deterministic typed outcome (RegistryEntry / adapter instance / typed failure)
```

- **Multiple entrypoints:** evidenced, yes (RC-1, twelve surfaces).
- **Shared trust model:** substantially shared for hub-mediated and coerced paths; chord domain separate-with-handoff.
- **Shared precedence model:** same shape — shared for the hub estate; chord domain-local.
- **Shared resolution model:** shared for runtime capability resolution; **partially shared** overall (RC-4).
- **Deterministic outcome:** every evidenced termination is typed; the coercion boundary raises on non-dominant arbitration; no silent fallback termination was located in the hub chain (1:A RA-2).

**Answer RC-7 — KNOWN (descriptive only, not normative):** the evidence supports the structure *multiple entrypoints → shared contracts → shared trust/precedence → shared pipeline → deterministic outcome* for the hub-mediated estate, with the chord stdlib domain participating via governed handoff and the legacy estate via governed coercion. Alternative structures (competing authoritative resolution models) are not evidenced. Whether this satisfies exit expectation (b) at tranche level is authority's determination.

## 5. ADR-Seeding Observations (D5 — observations only, not recommendations)

- **OBS-B1 — Trust boundaries (evidence).** Trust is enforced in two theatres with a no-throw loader gate that prepares X.8 hooks (`discovery_security_gate.py` L7–11), source-type defaults (shim→GUEST, stdlib→TRUSTED, plugin→AUTHORIZED shadow-accepted, L808–865), and a runtime federation gate (`hub.py` L556–560); coercion enters at GUEST with arbitration binding (shim L374, L406–411). Recorded for future ADR consideration if authority elects; no recommendation.
- **OBS-B2 — Precedence (evidence).** One deterministic six-layer contract, one arbitration engine, five block-on-conflict invocation sites, one hub precedence-policy gate, and a documentary no-self-tie-breaking rule (1:A §4.5; `registry_precedence_overlay_contract.py` L17–63). Granularity note (documentary 4-layer vs contract 6-layer) carried from 1:A, same direction.
- **OBS-B3 — Namespace ownership (evidence).** Registration defaults to `namespace="workspace"` (`registry/base_registry.py` L132); chord identities are `namespace.Name@version` with stdlib/plugin/workspace reservation (`chord/stdlib/loader.py` L391–420); the reference grammar carries namespaced forms (`docs/registry-contract.md` §4.1). Namespace semantics are split between registration defaults and domain-local reservation.
- **OBS-B4 — Resolution-lifecycle responsibilities (evidence).** The twelve-responsibility census (RC-3) shows a distributed ownership pattern with separable owner/authority/execution/resolution columns; recovery is the thinnest evidenced responsibility (provenance/replay contracts + assimilated vocabulary; U-C1B-1).
- **OBS-B5 — Convergence behaviour (evidence).** Where independently-entered paths meet, the evidenced meeting points are gated: pipeline (C1), governed coercion into hub construction (C2), registration guards (E11). The one evidenced ungated composition act is CLI extraction (C3), whose entries bind later at registration/lookup. Chord stdlib evidences handoff, not structural convergence (C4).

## 6. Success Condition Check (directive §6)

| Directive question | Recorded answer | Recommendation made? |
|---|---|---|
| Where does authoritative resolution become binding? | Layered combination — registration guards; evaluator/arbitration gates; X.9 hooks as last retrieval-time rejection-capable gate; arbitration binding at the coercion boundary (RC-6) | No |
| What role does RegistryHub play? | Composite responsibility: composition + enforcement pipeline host + X.9 choke point + termination/unwrap + convergence target (RC-5) | No |
| Do multiple resolution paths compose into one authoritative resolution model? | Partially shared model — hub estate shared; chord via governed handoff; legacy via governed coercion (RC-4, RC-7) | No |
| Or do competing authoritative resolution models exist? | Not evidenced; coercion actively binds competing entry at GUEST trust with block-on-conflict arbitration (RC-4; 1:A RA-7) | No |

## 7. Unknowns

| ID | Unknown | Evidence boundary |
|---|---|---|
| U-C1B-1 | Recovery-lifecycle depth: whether a fuller recovery/restart lifecycle exists beyond `RegistryProvenance.restart_chain`, `RestartEventChain` replay contracts, and the assimilated recovery-action vocabulary | First grep page reviewed (20 matches); remaining matches in mesh/chaos and memory domains are non-goal territory; no dedicated registry-side recovery engine located |
| U-C1A-2 (carried) | Runtime enforcement site of the documented hub→stdlib actor fallback | Docstring-level only (`cli/cognition_integration.py` L108–120); 1:A §7 |
| U-C1A-1 (carried) | Intra-pipeline evaluator ordering beyond arbitration-last | 1:A §7 |
| U-C1-1 (carried) | Legacy-vs-hub production usage share | Census §U |

## 8. Consistency Verification

| # | Claim | Primary locator | Cross-check | Result |
|---|---|---|---|---|
| 1 | Twelve entry surfaces enumerated, existence-only | §4.1 table (locators per row) | `get_entry` grep closed (27 sites, 3 pages); `get_backend` grep closed (4 sites) | PASS |
| 2 | Hub accessors internally funnel to `get_entry` | `execution/hub.py` L1781–L2434 (11 internal sites) | 1:A §4.2 production callers | PASS |
| 3 | Coercion terminates in hub construction under governance | `execution/compat/provider_registry_shim.py` L330–457 (gate L357–365, arbitration L366–411, governance L413–432, construction L434–457) | 1:A HB-2 (block-on-conflict) | PASS |
| 4 | CLI loader dual-source extraction with fallback | `cli/registry_loader.py` L161–195 | 1:A HB-3 (hub supplementary/fallback) | PASS |
| 5 | Category-level lookup ungated (exact+semver, KeyError) | `registry/base_registry.py` L192–246 | 8 subclass overrides §4.1 E3 | PASS |
| 6 | Scena direct access subordinate to full pipeline | `runtime/scena_executor.py` L419–433 (`get_scena` L421 precedes direct L422–423, try/except) | 1:A §4.7 | PASS |
| 7 | Twelve-responsibility distribution, C-R6 columns distinct | §4.3 table (locators per row) | Census §F families; 1:A RA-3/RA-4/RA-5 | PASS |
| 8 | Partially shared model; competition not evidenced | §4.4 | 1:A RA-7 negative finding + shim guest/arbitration reinforcement | PASS |
| 9 | Composite RegistryHub classification, no designation | §4.5 | `hub.py` L191–195, L264–284, L314–318, L375–463, L1767–1847 | PASS |
| 10 | Layered binding points | §4.6 | `base_registry.py` L134–158/L189–190; `hub.py` L419–463; shim L406–411 | PASS |
| 11 | Locator audit corrections applied to predecessor records, findings unchanged | §2 item 1; terminal sed + residual grep (0 residual wrong locators) | Session-log correction note | PASS |
| 12 | Non-goals honored (wording audit: no consolidation/adoption/replacement/ADR/implementation language in findings) | Full-record audit (this §8 row) | §4–§6 checked — classification vocabulary only | PASS |

## 9. Reconciliation

**PENDING** — disposition occurs at tranche reconciliation (DECOR-ECOS.3). No reconciliation claim is made in this record.
# ECOS-C:1 — Registry-Family Census & Authority Classification

```text
Work unit:      ECOS-C:1 (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  Registry-Family Census & Authority Classification
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** read-only census work unit — no code, test, spec, grammar, or protected-area (`docs/design|architecture|adr`) writes; **C-R1 classification-first** — no consolidation, unification, or semantic-resolution implementation assumption is recorded or recommended anywhere in this record; **C-R2** answered factually ("what authoritative resolution surfaces exist" — before any "how unified" question); **C-R3** Single Resolution used as interpretive lens only, never as mandate; **C-R4** families, registries, resolution paths and canonical entry surfaces classified before any implementation consideration; **C-R5** duplication lessons active (apparent duplication ≠ authority conflict; multiple paths ≠ multiple pipelines; multiple compositions ≠ multiple resolutions); **C-R6** ownership / authority / execution / resolution held as **separate classification columns** throughout; **C-R7** the adopted C-2 successor input is untouched and uncommissioned; **C-R8** FM-M1/M2/M3 remain trial status; routed-away estates observed as boundary evidence only, never absorbed (P-5/P-8 → DX Programme; P-6 → ECOS-E; Sutarti/distributed substrate non-goals; XM8 programme-close discipline unchanged); suite untouched (static survey — nothing executed, suite-green clause not exercised).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §10 R-1 (stream definition: "Evidence-first inventory of the registry family — authorities, resolution paths, executed/dormant, ownership, competition — before any consolidation commissioning") consumed under charter-evaluation ruling **APPROVED WITH AMENDMENTS** (Ask 1 → C-R1…C-R6, 2026-10-20; `DECOR.md` §Governance Rulings). The ruling is the authority act; the charter authorises nothing itself. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; routed DECOR items §Routed DECOR Items (P-2 registry-lifecycle boundary absorbed into this census). |
| **Work unit** | This record. Commissioned by authority: "Commence ECOS-C:1" (2026-10-20, session-log §6). FM-M2 canonical ID `ECOS-C:1`. |
| **Evidence** | §4–§8 below. Every determination carries `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

ECOS-C:1 answers the primary opening question (**C-R2**): **"What authoritative resolution surfaces exist?"** It inventories the registry family — every registry-bearing surface in the live tree — and classifies each by ownership, authority role, execution status, and resolution role (**C-R4, C-R6**). Output feeds the tranche exit expectation (a) ("registry family's authority/ownership/competition classification recorded on evidence before consolidation commissioning" — `DECOR.md` §Exit Expectations) and the eventual O3/O8 assessment (programme-completion-model §2). It classifies; it commissions nothing; it recommends no consolidation (**C-R1**).

**Surface definitions used (execution-status vocabulary for this census):**

- **EXECUTED** — at least one production entry point wires the surface (CLI, runtime pipeline, or engine path).
- **FENCED** — surface exists with implemented machinery but is deliberately blocked by a raised fence (structured error); fence tested in suite.
- **CONTRACT-ONLY** — protocol/contract/dataclass definitions without a located runtime executor of their own; they classify behaviour of other surfaces.
- **DORMANT** — present in live tree, no production consumer located.
- **RETIRED** — archived (none found in this census; `archive/` not part of registry family).

## 2. Method — Survey Performed (read-only, with locators)

1. **Class inventory (repo-wide, paginated):** `^class \w*(Registry|Hub|Catalog|Discovery)\w*` across `chorais/chorais/**/*.py` — five pages (offsets 0–180), plus targeted `^class (ProviderRegistry|PersonaRegistry|GovernorRegistry|ScenaRegistry|IngressRegistry|PipeRegistry|PipeChainRegistry|WorkspaceRegistry|MemoryRegistry|SafetyRegistry|StdlibRegistry|StandardLibrary)\b` greps.
2. **Core resolution reads:** `execution/hub.py` L190–330 (hub composition), `execution/discovery.py` L851–960, L2029–2120, L1122–1175 (builder, discover, distributed fence), `execution/precedence_engine.py` class inventory, `registry_precedence_overlay_contract.py` L1–75, `chorais/registry/base_registry.py` L1–120, `execution/registry.py` L1–125 (legacy head).
3. **Contract-family inventory:** class enumerations in `registry_governance_metadata_contract.py`, `registry_provenance_contract.py`, `registry_security_gate_contract.py`, `registry_version_compatibility_contract.py`, `registry_shim_boundary_migration_contract.py`, `registry_federation_readiness_contract.py`, `registry_contract_test_matrix.py`, `canonical_registry_contract.py`, `registry_entry_boundary_adapter.py`, `runtime_registry.py`.
4. **Wiring evidence:** `RuntimeRegistryHubBuilder|build_runtime_hub|build_integration_hub|with_workspace_overlays|.discover(` across `chorais/chorais/cli/*.py`; `ExecutionEngineFactory`/`get_backend(` for the legacy path; workspace-overlay/precedence metadata greps in `discovery.py`.
5. **Test-execution evidence:** `RuntimeRegistryHubBuilder|BaseCategoryRegistry|with_workspace_overlays` across `chorais/tests/**/*.py`.
6. **Chord-side resolution authority:** class inventory of `chord/stdlib/loader.py`.
7. **Documentary contracts:** `docs/registry-contract.md` (section map), `docs/design/registry/registry-protected-core-vs-overrideable-surfaces.md` (read L1–50).
8. **Resolver-surface trace:** `single resolver|resolver path|Resolver\b` across `chorais/chorais/**/*.py`.
9. `graphify-out/` is empty; graph-aided discovery was skipped (census performed by direct search; recorded as method note, not a gap).

## 3. Recorded Baseline Expectations (verbatim basis)

> "ECOS-C should optimise for Single Resolution, not Single Registry. … The objective is to understand whether authoritative semantic resolution occurs through a coherent, evidence-backed resolution model, regardless of how many supporting structures participate in that process." — Authority Context, session-log §5 (FM-M3 first live trial, 2026-10-20).

> "Registries exist to support Lookup, Resolution, Capability discovery, Capability execution, Runtime activation, Lifecycle management … Separation is a feature, not automatically a problem." — Authority Context Context 7, session-log §5.

> Exit (a): "The registry family's authority/ownership/competition classification recorded on evidence before consolidation commissioning" — `DECOR.md` §Exit Expectations.

> O3 "registry-hub gap" and O8 "discovery-model anchor" absorbed as mandate per approved charter — `DECOR.md` §Routed DECOR Items.

## 4. Registry-Family Census

### F1 — Hub composition layer — **EXECUTED (KNOWW…KNOWN)**

| Surface | Locator | C-R6 Ownership | Authority role | Execution | Resolution role |
|---|---|---|---|---|---|
| `RuntimeRegistry` (protocol) | `chorais/execution/runtime_registry.py` L10–20 | `chorais/execution/` | Base contract all runtime category registries satisfy: `get`/`list`/`capabilities` | CONTRACT-ONLY | Defines the category-resolution verb set |
| `RegistryProvider` (protocol) | `chorais/execution/runtime_registry.py` L24–32 | `chorais/execution/` | Plugin interface supplying a registry category to the hub | CONTRACT-ONLY | Category-supply extension point |
| `BaseCategoryRegistry` | `chorais/registry/base_registry.py` L97–120 (package `chorais/registry/` holds only this file) | `chorais/registry/` | "Shared mechanical substrate for runtime category registries. Subclasses own all category semantics via abstract hooks" (L98–101). Metadata aliases normalise legacy side-channels to canonical `*_contract` domains (L104–114) | EXECUTED (substrate of 10+ subclasses) | Shared registration/lookup machinery |
| `RuntimeRegistryHub` | `chorais/execution/hub.py` L190–330 | `chorais/execution/` | "Unified runtime registry facade. Holds one registry per category. Immutable after construction" (L191–195, L314–318). Core 9 categories: providers, memory, safety, personas, clusters, pipes, pipe_chains, workspace, scenas (L264–274); optional ingress, governors (L275–278); extensible via `extra_registries` (L280–284). Carries boundary/precedence/governance/shim/federation diagnostics and evaluator+runtime caches (L203–221) | EXECUTED (all CLI wirings, §F8; test corpus §6) | **Composition point for resolution** — INFERRED as the de-facto authoritative resolution composition from: per-category aggregation + immutability + evaluator pipeline + precedence diagnostics; the inference and its basis are recorded, the authority designation itself is an ECOS-C exit-expectation question (c) and is not adjudicated here |
| `RuntimeRegistryHubBuilder` | `chorais/execution/discovery.py` L851–960+ | `chorais/execution/` | Fluent construction; "Static (manual) registrations always take precedence over any adapter discovered with the same name" (L854–856; enforced at L2113) | EXECUTED | Ingestion-order authority for hub assembly |
| `RegistryExtensionLoader` | `chorais/execution/discovery.py` L149+ | `chorais/execution/` | Entry-point scan (`importlib.metadata`, Python 3.12 dict API, L149–159) with isolated load-error accumulation | EXECUTED via `.discover()` | Plugin/adapter discovery source |
| `RegistryCategoryLoader` | `chorais/execution/discovery.py` L683+ | `chorais/execution/` | "Discover plugin-provided runtime registry categories" via `{group_prefix}.registry_providers` entry points (default prefix `chorus`, L683–693) | EXECUTED via `.discover()` | Whole-category discovery source |
| `.discover()` | `chorais/execution/discovery.py` L2048–2120 | `chorais/execution/` | Scans `chorus.providers|memory|safety|pipes`; `override_precedence="static"` (default) keeps manual registrations dominant; precedence metadata records layer `loader_discovery` vs `runtime_registry_hub` (L2115–2120) | EXECUTED | Discovery-to-hub precedence decision point |

### F2 — Category registry family (runtime resolution registries) — **EXECUTED**

All are `BaseCategoryRegistry` subclasses except the two noted. Required metadata domains per class are the category's declared governance surface:

| Registry | Locator | category_name | Required metadata domains | C-R6 Ownership | Notes |
|---|---|---|---|---|---|
| `ProviderRegistry` (current) | `chorais/providers/registry.py` L57 | `providers` | version, security, provenance, federation, governance (+ more, L67–73) | `chorais/providers/` | Supersedes legacy ABC (§F7); `_entry_category: "provider"` |
| `MemoryRegistry` | `chorais/memory/registry.py` L41 | `memory` | security, provenance | `chorais/memory/` | |
| `SafetyRegistry` | `chorais/safety/registry.py` L42 | `safety` | security, governance | `chorais/safety/` | |
| `PersonaRegistry` | `chorais/persona/registry.py` L76 | `personas` | governance, security | `chorais/persona/` | Persona→provider mapping metadata |
| `ClusterRegistry` | `chorais/cluster/registry.py` L75 | `clusters` | (per class definition) | `chorais/cluster/` | |
| `PipeRegistry` | `chorais/pipes/registry.py` L48 | `pipes` | security, provenance | `chorais/pipes/` | `_PROTECTED_CORE_PIPES = {"sanitize", "extract"}` (L53) — protected-core enforcement |
| `PipeChainRegistry` | `chorais/pipes/chains/registry.py` L29 | `pipe_chains` | security, provenance, compatibility | `chorais/pipes/chains/` | |
| `WorkspaceRegistry` | `chorais/workspace/registry.py` L44 | `workspace` | governance, security, provenance, federation, precedence (+ more) | `chorais/workspace/` | "Structural registry for workspace-scoped entries across categories" (L46); `_entry_category: "governor"` (L47) — workspace entries enter the boundary taxonomy as governor-category entries |
| `ScenaRegistry` | `chorais/scena/registry.py` L139 | `scenas` | governance (+ more) | `chorais/scena/` | HOT-tier; "run_id as the canonical key. No two scenas may share a run_id" per ADR-0058 §1 (L141–143) |
| `GovernorRegistry` | `chorais/governor/registry.py` L21 | — (plain class) | — | `chorais/governor/` | "Conforms to unified registry contract: get/list/capabilities" (L23–27) without BaseCategoryRegistry inheritance |
| `IngressRegistry` | `chorais/ingress/registry.py` L23 | — (plain class) | — | `chorais/ingress/` | Same conforming-without-inheritance posture (L25–29) |

**Known label:** all eleven locators verified this session. **INFERRED:** Governor/Ingress non-inheritance is consistent with the protocol-first design (`RuntimeRegistry` protocol is the hub's actual assertion target — `assert_runtime_registry` at `hub.py` L250–262); inheritance in `BaseCategoryRegistry` is optional mechanics, not membership.

### F3 — Precedence authority layer — **CONTRACT + EXECUTED**

| Surface | Locator | C-R6 Ownership | Authority role | Execution | Resolution role |
|---|---|---|---|---|---|
| `RegistryPrecedenceLayer` | `chorais/execution/registry_precedence_overlay_contract.py` L17–25 | `chorais/execution/` | **Canonical precedence hierarchy, highest to lowest:** RUNTIME_HUB > WORKSPACE_OVERLAY > SCENA_OVERLAY > PLUGIN_OVERRIDE > LOADER_DISCOVERY > STDLIB_DEFAULT | CONTRACT-ONLY | The codified layer model — directly matches the Authority Context trust-layer expectation (session-log §5) |
| `RegistryPrecedenceRule` | same file L46–63 | `chorais/execution/` | Default `layer_order` = the full six-layer tuple; `deterministic: True`; `immutable_after_resolution: True`; `canonical_hash()` (L73–74) | CONTRACT-ONLY | Deterministic precedence rule contract |
| `RegistryOverlayKind` / `RegistryOverrideKind` / `RegistryOverlay` / `RegistryOverride` | same file L28–43, L98–134 | `chorais/execution/` | Overlay categories (workspace/scena/governance_metadata/compatibility/provenance/security); override categories (explicit/implicit); override carries `approver`, `security_validated`, `compatibility_validated` | CONTRACT-ONLY | Overlay/override record structure |
| `PrecedenceArbitrationEngine` | `chorais/execution/precedence_engine.py` L159–169 | `chorais/execution/` | "Deterministic precedence arbitration engine (X.8.6.5)"; `_CATEGORY_RANK`: governance 0 > security 1 > precedence 2 > federation 3 > performance 4 > diagnostic 5 > compatibility 6 | EXECUTED via hub evaluator pipeline (precedence diagnostics at `hub.py` L210, L292) | Arbitrates competing evaluator signals to a terminal state |
| `PrecedenceResultState` | `chorais/execution/precedence_engine.py` L25–32 | `chorais/execution/` | DOMINANT / FALLBACK / SUPPRESSED / AMBIGUOUS / ESCALATE (X.8.6.3/X.8.6.4) | CONTRACT-ONLY | Canonical arbitration outcome labels |
| `PrecedenceResolver` (protocol) | `chorais/execution/canonical_registry_contract.py` L643–653 | `chorais/execution/` | "Select canonical entry from list based on precedence rule. Raises PrecedenceError if ambiguous" | CONTRACT-ONLY | Canonical-entry selection contract |

### F4 — Canonical entry & metadata contract layer (X.6/X.7) — **CONTRACT-ONLY**

| Surface | Locator | Content |
|---|---|---|
| `canonical_registry_contract.py` (X.6.0) | `chorais/execution/canonical_registry_contract.py` L1–200 head; Protocols L559–632 | "X.6.0 Foundational Contract — authoritative source of truth" for RegistryEntry structure/invariants, RegistryMetadata (7 governance pillars + compatibility + provenance), `SemanticVersion` major-match compatibility (L56–93), `RegistrySecurity.trust_boundary` internal/external/cross-tenant (L110–129), `RegistryProvenance` with 6 audit chains + deterministic `canonical_hash()` (L136–183), `CompatibilityPolicy` (L190+). Implementation tickets X.6.1–X.6.8. Canonical Protocol family: Loader/Validator/Normalizer/GovernanceChecker/ProvenanceAttributor/VersionChecker/SecurityChecker (L559–632) |
| `RegistryCategory` (canonical, 8-value) | `chorais/execution/canonical_registry_contract.py` L39–49 | PROVIDER, MEMORY, SAFETY, PERSONA, CLUSTER, INGRESS, GOVERNOR, SCENA |
| `RegistryCategory` (boundary adapter, 8-value) | `chorais/registry_entry_boundary_adapter.py` L15–23 | Identical 8 values. Module head: "X.7.1 Canonical RegistryEntry boundary adapter. **Self-contained shadow-mode adapter to avoid runtime import cycles**" (L1–5) — the duplication is a deliberate cycle-breaking shadow, not an accidental fork (C-R5 test applied and passed) |
| `RegistryEntry` (boundary) | `chorais/registry_entry_boundary_adapter.py` L53–63 | id / category / namespace / version / adapter_config / metadata_extensions / created_at / updated_at; `validate_invariants()` |
| Governance metadata contract | `chorais/execution/registry_governance_metadata_contract.py` L17–140 | `RegistryTrustBoundary` (INTERNAL/EXTERNAL/CROSS_TENANT, L31–34); `RegistryGovernanceMetadata` composition: identity, capability, behavioral, lifecycle, ethics, compatibility, forensics, envelope + risk/impact classes (L98–108) |
| Provenance contract | `chorais/execution/registry_provenance_contract.py` L18–113 | `RegistryProvenanceTrustLevel` TRUSTED/AUTHORIZED/GUEST/UNTRUSTED (L18–24); signature status; tamper status; `RegistryProvenance` with import/transformation chains (L103–113) |
| Security gate contract | `chorais/execution/registry_security_gate_contract.py` L18–160 | `RegistryVerificationStage` — 8 canonical stages: SIGNATURE, TAMPER, PROVENANCE, TRUST, VERSION, GOVERNANCE, PRECEDENCE, SHIM (L44–54); gate input/result at loader/discovery boundary (L128–149) |
| Version compatibility contract | `chorais/execution/registry_version_compatibility_contract.py` L18–112 | `RegistryCompatibilityLevel` STRICT/MINOR_FLEXIBLE/PATCH_FLEXIBLE; `RegistryDeprecationStage` ACTIVE→SOFT→HARD→REMOVED; `RegistryCompatibilityOverride` with approver + expiry (L91–101) |
| Shim boundary migration contract | `chorais/execution/registry_shim_boundary_migration_contract.py` L17–228 | `RegistryShimLifecycleStage` INTRODUCTION → ACTIVE_COMPATIBILITY → CONSTRAINED_COMPATIBILITY → SOFT_DEPRECATION → HARD_DEPRECATION → REMOVAL (L17–23); `RegistryShimRemovalCriteria` (L42–52); `RegistryShimRemovalTimeline` x7_partial_removal / x8_full_removal / x9_governance_tooling_validation (L90–93); validator Protocol family |
| Federation readiness contract | `chorais/execution/registry_federation_readiness_contract.py` L19–172 | `RegistrySourceType` LOCAL/REMOTE/TENANT/FEDERATED/EPHEMERAL (L19–24); `RegistryFederationTrustLevel` UNTRUSTED/LIMITED/TRUSTED/ANCHORED (L27–31); `RegistryFederationConflictPolicy` FAIL_CLOSED/LOCAL_AUTHORITY_FIRST/TRUST_THEN_PRECEDENCE (L34–37); `RegistryFederationMetadata` default precedence hierarchy `("local", "tenant", "federated", "remote", "ephemeral")` with FAIL_CLOSED default (L64–74); validator/evaluator/arbitrator Protocols (L134–172) |
| Contract test matrix | `chorais/execution/registry_contract_test_matrix.py` L18–161; `registry_contract_matrix_runner.py` | 10-category test taxonomy (contract, invariant, error_semantic, governance, provenance, version_compatibility, security_gate, precedence, metadata, shim_lifecycle); matrix + evaluator Protocols |
| Runtime shim bridge | `chorais/execution/shim_lifecycle_bridge.py` L18–74 | Runtime `RegistryShimMetadata` (source/version/stage/reason/path/deprecation-level/override-flags); `RegistryShimForbiddenError` (L65–74) |
| Runtime provenance metadata | `chorais/execution/runtime_evaluator_invocation.py` L637–647 | `RegistryRuntimeMetadata`: registry_hash / registry_version / registry_provenance carried into evaluator invocation |
| Error taxonomy | `chorais/registry_errors.py` L4–9; `chorais/pipes/adapter.py` L27 | `RegistryError` base + per-category errors (`ProviderRegistryError`, `PipeRegistryError`, …) |

### F5 — Ingestion & discovery surfaces (workspace/manifest/overlay machinery) — **EXECUTED**

| Surface | Locator | C-R6 Ownership | Behaviour |
|---|---|---|---|
| `with_workspace_overlays` | `chorais/execution/discovery.py` L2031–2042 | `chorais/execution/` | Alias for workspace overlay ingestion over existing layers → `with_workspace_assets` |
| `with_workspace_assets` | `chorais/execution/discovery.py` L2006–2011 | `chorais/execution/` | Records precedence metadata: layer `workspace_overlay`, source_type `workspace`, overlay_depth 4 |
| `with_workspace_pipe_manifest` | `chorais/execution/discovery.py` L1285–1293 | `chorais/execution/` | Ingests pipe manifest with layer `workspace_overlay`, trust_level `authorized`, boundary `workspace_pipe_ingestion` |
| `_ingest_pipe_chain_manifest` | `chorais/execution/discovery.py` L1488–1492 | `chorais/execution/` | precedence_contract: layer `workspace_overlay` (workspace) vs `stdlib_default`; **`no_override_protected_core: True`** |
| `with_ensemble_ecosystem_loaders` | `chorais/execution/discovery.py` L1861–1866 | `chorais/execution/` | precedence metadata: layer `workspace_overlay`, source_type `plugin`, overlay_depth 3 |
| Scena-layer mapping | `chorais/execution/discovery.py` L3092–3098 | `chorais/execution/` | `_build_scena_metadata_extensions`: `{runtime: runtime_hub, workspace: workspace_overlay, stdlib: stdlib_default, plugin: plugin_override, distributed: distributed_overlay}` — the trust-layer model expressed in ingestion code |
| Scena manifest ingestion | `chorais/execution/discovery.py` L1148+ (`_ingest_scena_manifest`); stdlib L1075–1085, workspace L1091–1101, plugin L1108–1118, payload L1199–1201, build L2673–2683 (ECOS-B:3 P-2 locators, reverified) | `chorais/execution/` | Parse→validate→register scena entries per source layer |

### F6 — Chord-domain stdlib resolution authority — **EXECUTED**

| Surface | Locator | C-R6 Ownership | Authority role | Resolution role |
|---|---|---|---|---|
| `ResolutionLayer` | `chord/stdlib/loader.py` L101–107 | `chord/` | "Describes a recognized artifact resolution layer" (name, path, enabled, present) | Source-artifact layer descriptor |
| `discover_standard_library` | `chord/stdlib/loader.py` L142–146 | `chord/` | Directory-convention discovery of stdlib artifacts | Discovery entry |
| `StdlibRegistry` | `chord/stdlib/loader.py` L645–649 | `chord/` | `StdlibRegistry(BaseCategoryRegistry[object, StdlibCapabilityContract])` — "Holds all loaded standard-library personas and clusters, keyed by their qualified name (``namespace.Name@version`` or ``Name@version``)" | **The chord-domain persona/cluster resolution registry** — reuses the same `BaseCategoryRegistry` substrate as the chorais runtime family (cross-domain substrate sharing is a recorded fact) |
| `StandardLibrary` | `chord/stdlib/loader.py` L1764–1768 | `chord/` | "Discovers and loads all standard-library chord files into a `StdlibRegistry`" | Loader orchestration |
| Namespace protection family | `chord/stdlib/loader.py` L278–520 | `chord/` | `NamespaceCollisionError` (L278), `DuplicateStdlibError` (L365), `ExpansionLoadOrderError` (L379), `PluginLoadOrderError` — "plugin loading attempted before standard library loading" (L383), `WorkspaceLoadOrderError` (L387), `ExpansionNamespaceProtectedError` (L391), `PluginNamespaceProtectedError` (L403), `WorkspaceNamespaceProtectedError` (L413), `ExpansionShadowingError` (L423), `PluginShadowingError` (L436), `WorkspaceShadowingError` (L445), `StandardLibraryOverrideError` — "Cannot override Standard Library {kind}" (L454), `CategoryEnforcementError` (L462), `DeclaredIdentityMismatchError` (L486), `ReservedCategoryError` (L512) | **Deterministic layering enforcement:** load order stdlib→plugins→workspace; namespace reservation; shadowing prohibition; category enforcement; identity/path agreement. This is the trust-and-precedence boundary set described in Authority Context Context 7, existing in the chord domain |
| Consumers | `tests/mvp/test_xm7_full_system_validation.py` L29–33 (`from chord.stdlib.loader import StandardLibrary, discover_standard_library`, `StdlibRegistry`); `tests/golden/x69_asset_generators.py` L392 (`from chord.stdlib.loader import StdlibRegistry`) | test corpus + golden generators | |

### F7 — Legacy execution-registry family (deprecated-by-contract, live wiring) — **EXECUTED (legacy path)**

| Surface | Locator | Status |
|---|---|---|
| `ProviderRegistry` (ABC, legacy) | `chorais/execution/registry.py` L125–135 | **Deprecated-by-contract** (Batch M, HITL-3 R-E): "superseded by the hub-backed provider registry (`chorais.providers.registry.ProviderRegistry` / runtime registry hub). Retained for the legacy ExecutionEngine wiring path; migration surface: `chorais.execution.compat.provider_registry_shim`. New provider integrations must bind through the hub" (L127–134) |
| Module role | `chorais/execution/registry.py` L1–19 | "The ProviderRegistry is the only coupling point between the ExecutionEngine and external providers/backends" — engine-purity boundary of the legacy engine |
| `MockProviderRegistry` | `chorais/execution/mock_engine.py` L108–118 | Test/mock registry (legacy ABC subclass), "delegates persona/cluster payload responsibilities to dedicated category registries" |
| `NodeExecutor` | `chorais/execution/node_executor.py` L86–90 | `backend = registry.get_backend(provider_name)` — the legacy engine execution path calls the legacy registry API |
| `ExecutionEngineFactory` | `chorais/execution/factory.py` L21–43 | `create(mode, registry=...)`: sync mode **requires** legacy `ProviderRegistry` (L37–38); mock mode requires `MockProviderRegistry` (L41–43) |
| Shim family | `chorais/execution/compat/provider_registry_shim.py` L113 (`LegacyProviderRegistryShim`), `get` L145–149 bridges `self._legacy_registry.get_backend(name)`, persona shim L193, cluster shim L236 | "Read-only ProviderRegistry-compatible facade over the legacy execution registry" — AO-5 assimilation-not-adaptation surface: bridges legacy registry into hub-era interfaces |
| Distributed state classes in legacy file | `chorais/execution/registry.py` L196–249 (`RegistryEntryTamperProofing`, `RegistryEntrySourceProvenance` with trust_rank 0–7, `DistributedRegistryState`) | Legacy-file-resident distributed state definitions; distributed territory is a non-goal (B-R8/C-R8 posture) — existence recorded, not absorbed |

**Known:** all locators verified. **UNKNOWN (recorded as U-C1-1):** the relative production usage share of the legacy engine path (`ExecutionEngineFactory` sync/mock + `NodeExecutor`) versus the hub path. Both are wired; which carries production traffic predominantly is not established by this census.

### F8 — CLI census surfaces — **EXECUTED**

| Surface | Locator | Wiring evidence |
|---|---|---|
| `build_runtime_hub` (runtime CLI) | `chorais/cli/runtime_cli.py` L145–155 | "Build a deterministic runtime hub with CLI backends" (providers openai-gpt4/google, memory, personas, scenas); consumed by `run_runtime_pipeline` L364–368 |
| `build_integration_hub` | `chorais/cli/exec_scena.py` L66–78 | `ProviderRegistry` + `MemoryRegistry` → `RuntimeRegistryHub`; consumed by `cli/main.py` L1141–1146 (`exec-scena`) |
| Main CLI hub | `chorais/cli/main.py` L1123–1125 | `RuntimeRegistryHubBuilder().with_workspace_overlays(workspace_roots=[Path(args.workspace_root)])` |
| Cognition integration hub | `chorais/cli/cognition_integration.py` L108–120 | cwd workspace overlays; docstring: "Actor resolution still falls back to the stdlib scope inside the **single resolver path** when the hub does not carry the requested actor" — the phrase `single resolver path` recurs at `chorais/runtime/chorus_executor.py` L14–18 ("member resolution through the single resolver path, the authoritative orchestrator pipeline") |
| `GovernanceInspector.load_hub` | `chorais/cli/governance_utils.py` L23–31 | Builder + workspace overlays for governance inspection |
| `RegistryLoader` | `chorais/cli/registry_loader.py` L64; `_load_via_hub` L181–189 | Hub path documented as **fallback** ("Load registries via RuntimeRegistryHubBuilder (fallback)") — primary loader path is non-hub; recorded as fact |
| `RegistryInspector` | `chorais/cli/registry_inspector.py` L121 | Inspection surface incl. `DistributedRegistryTopology` |
| `_CliScenaRegistry` | `chorais/cli/runtime_cli.py` L177 | "Minimal registry contract for EffectiveIRBuilder scena→chorus resolution" — a CLI-local minimal registry |
| `TextFormatterRegistry` | `chorais/cli/text_formatters.py` L12 | UI formatter selection — peripheral, outside capability resolution |
| Governance profile resolver | `chorais/runtime/governance_profile_resolver.py` L161–171 (`DefaultGovernanceProfileResolver`) | Governance-profile resolution consumed by `runtime/executable_plan.py` L329–335 |
| Cluster executor mapping hook | `chorais/runtime/cluster_executor.py` L202–206 | Calls `registry.resolve_provider_mapping` when present — resolution-through-registry hook on the orchestrator path |

### F9 — Extra-taxonomy registries (outside the 8-value `RegistryCategory` and the hub category set) — **EXECUTED or CONTRACT-ONLY (per row)**

These are real registry-named surfaces in non-capability domains. Recorded as findings in their own right, **not** forced into the canonical taxonomy (FM-M2/work-model discipline: classify what exists).

| Surface | Locator | Domain | Execution |
|---|---|---|---|
| `GovernanceCommandRegistry` | `chorais/governance/cli_commands.py` L259–269 | Governance CLI command table | EXECUTED (CLI) |
| `DeprecationRegistry` | `chorais/governance/deprecation_policy.py` L88–98 | Deprecation records | EXECUTED (governance tooling) |
| `SchemaRegistry` | `chorais/governance/drift.py` L88–98 | Expected envelope schemas (drift detection) | EXECUTED (governance tooling) |
| `SLORegistry` | `chorais/governance/slo.py` L92–102 | SLO definitions (incl. `_init_registry_slos`) | EXECUTED (governance tooling) |
| `VersionRegistry` (natos) | `chorais/natos/abyss.py` L502–512 | Abyss object version map — **ECOS-E boundary** (P-6 routing: versioning/persistence belongs to ECOS-E; observed, not absorbed) | EXECUTED (natos) |
| `VersionRegistry` (distributed schema) | `chorais/distributed/schema/envelope_versioning.py` L73 | Envelope version negotiation — **ECOS-E boundary** (same routing rationale) | EXECUTED (distributed schema) |
| `DefaultsRegistry` family | `chorais/execution/defaults_registry.py` (HITL-3 H.2) | Defaults entries/loaders/validators | EXECUTED (defaults domain) |
| `RegistrySummary` | `chorais/cli/logging.py` L174 | Logging record type (registry-named, not a registry) | EXECUTED (logging) |
| `SutartiRegistryProjection` | `chorais/execution/sutarti_bridge.py` L93–101 | "Registry projection from Sutarti distributed execution" — **non-goal territory** (Sutarti work excluded per standing rulings); existence recorded as boundary evidence | EXECUTED (bridge) |

### F10 — Distributed & federation surfaces — **FENCED / CONTRACT-ONLY / EXECUTED (non-goal territory)**

All distributed-registry machinery is censused for existence and boundary status. **None of it is absorbed; no distributed work is commissioned or recommended** (standing rulings; certified-surface authority requirement per DECOR §Programme Alignment).

| Surface | Locator | Status |
|---|---|---|
| `with_distributed_scena_manifest` | `chorais/execution/discovery.py` L1124–1146 | **FENCED** — raises `UnsupportedRuntimeSurfaceError` (surface `RuntimeRegistryHubBuilder`, code `runtime.discovery.unsupported_mode`, supported surfaces `("workspace", "stdlib", "runtime", "plugin")`, L1130–1137); the ingestion body below the raise (L1138–1146) is dead-by-fence. Fence is suite-tested: `tests/mvp/test_xm7_full_system_validation.py` L333–334; `tests/test_hitl_3_batch_p_p1_unfencing_act.py` L221–227 (P-R2 expired-unexercised posture unchanged). Dormancy here is **intentional governance fencing**, not neglect |
| Conflict resolver | `chorais/execution/distributed_registry_conflict_resolver.py` L24–257 | CONTRACT-ONLY + pure functions; `ConflictResolutionStrategy` LAST_WRITE_WINS / HIGHEST_VERSION / MAJORITY_VOTE (+ consensus, + **CANONICAL_ORDERING default** — deterministic); `resolve_registry_conflict` L56 |
| Sync engine | `chorais/execution/distributed_registry_sync_engine.py` L31–81 (`RegistrySyncProtocol`, `RegistryUpdateMetadata`, `RegistrySyncResult`) | CONTRACT-ONLY machinery |
| Consistency contract | `chorais/execution/distributed_registry_consistency_contract.py` L25–63 (`RegistryConsistencyInvariant`, `RegistryConsistencyReport`) | CONTRACT-ONLY |
| Distributed schema registry objects | `chorais/distributed/schema/registry.py` (RegistryEntry/RegistrySchema); `chorais/distributed/endpoints/contracts.py` L91/L105 (RegistryRequest/RegistryResponse) | CONTRACT-ONLY |
| Federation metadata bridge | `chorais/execution/federation_metadata_bridge.py` L26–186 | EXECUTED (called from shim path, `execution/compat/provider_registry_shim.py` L145); `_normalize_source_type` (L164–174) maps plugin/stdlib/workspace/scena/shim source families; `_default_trust_level` (L179–186): shim→`shim-legacy`, stdlib/workspace→`local`, plugin/scena→`trusted` |
| Sutarti projection | `chorais/execution/sutarti_bridge.py` L93–101 | See §F9 — non-goal boundary |

### F11 — Documentary contracts (cited, not written) — **AUTHORITATIVE RECORDS**

| Document | Locator | Content |
|---|---|---|
| Registry & Standard Library Contract | `chorais/docs/registry-contract.md` (Status: Authoritative) | §1 Identity model — canonical identity `category:name@version`, namespaced names, version rules (L8–51); §2 Namespace model — stdlib layout, workspace/plugin namespaces (L53–82); §3 Protection & precedence — 3.1 stdlib namespace impersonation, 3.2 protected core artifacts, 3.3 version gazumping prevention, 3.4 layering & precedence (L83–115); §4 Reference grammar & resolution — reference forms, resolution rules, error behaviour (L116–181); §5 Chord integration (L182+) |
| Registry design note | `chorais/docs/design/registry/registry-protected-core-vs-overrideable-surfaces.md` (Status: Authoritative, code-derived) | §1 Protected core surfaces — "The strongest protected core is the mandatory runtime enforcement path, not static name immutability"; hub retrieval always runs canonicalization + validation + evaluator pipeline + enforcement hooks (L6–23, citing `execution/hub.py` L360–446 et al.); §2 Overrideable surfaces — name-keyed maps re-registerable by design (L25–47); §3 Precedence rules (L49+) |

---

## 5. C-R2 Answer — What Authoritative Resolution Surfaces Exist (classification, C-R6 columns)

**Answer (KNOWN, evidence-derived):** the live tree contains one hub-centred runtime resolution composition plus one chord-domain artifact-resolution authority, both operating over a shared mechanical substrate, governed by one codified precedence hierarchy and one deterministic arbitration engine, with a deprecated-but-live legacy engine registry path behind an official shim, one fenced distributed ingestion surface, and a set of extra-taxonomy registries in non-capability domains. In detail:

1. **Runtime resolution composition — KNOWN.** `RuntimeRegistryHub` (9 core + 2 optional + extensible categories, immutable post-construction) composed by `RuntimeRegistryHubBuilder` with static-over-discovered precedence (`hub.py` L190–330; `discovery.py` L851+, L2113). Category resolution occurs through the 9 `BaseCategoryRegistry`-family registries plus 2 protocol-conforming registries (§F2).
2. **Precedence authority — KNOWN.** `RegistryPrecedenceLayer` six-layer canonical hierarchy (runtime_hub > workspace_overlay > scena_overlay > plugin_override > loader_discovery > stdlib_default) with deterministic, immutable-after-resolution rules (`registry_precedence_overlay_contract.py` L17–63); `PrecedenceArbitrationEngine` X.8.6.5 with category rank governance-first (`precedence_engine.py` L159–169); the same layer model appears in ingestion code (`discovery.py` L3092–3098) — contract and code agree.
3. **Chord-domain artifact resolution authority — KNOWN.** `StdlibRegistry`/`StandardLibrary`/`discover_standard_library` with deterministic load-order (stdlib→plugins→workspace), namespace reservation, shadowing prohibition and category enforcement (`chord/stdlib/loader.py` L101–520, L645, L1764). Shares the `BaseCategoryRegistry` substrate with the chorais runtime family.
4. **Legacy engine registry path — KNOWN.** Legacy `ProviderRegistry` ABC + `NodeExecutor.get_backend` + `ExecutionEngineFactory` sync/mock wiring remain live but are deprecated-by-contract with the official migration shim (`execution/registry.py` L125–135; `node_executor.py` L86–90; `factory.py` L21–43; `execution/compat/provider_registry_shim.py` L113+). Assimilation-not-adaptation posture (AO-5) is visible in the shim design.
5. **Fenced distributed ingestion — KNOWN.** `with_distributed_scena_manifest` raises structurally; fence tested (§F10). Intentional governance fence, matching the standing distributed non-goal.
6. **Extra-taxonomy registries — KNOWN.** Governance/CLI/natos/distributed-schema registries (§F9) exist in non-capability domains; they are separate classification objects, not fragmentation of capability resolution by default (C-R5 applied).
7. **Documentary authority — KNOWN.** `docs/registry-contract.md` (§1–§5) and `docs/design/registry/registry-protected-core-vs-overrideable-surfaces.md` are the authoritative written contracts; code locators agree with their claims where both were read.

**INFERRED (basis stated):** the hub is the de-facto authoritative resolution composition for the chorais runtime — basis: per-category aggregation, construction immutability, evaluator/precedence/shim/federation diagnostic pipelines attached to resolution (`hub.py` L203–221, L290–312), and universal production wiring (§F8). Whether the hub is **the** definitive registry entrypoint is exit expectation (c) and remains an authority-level determination, not a census conclusion.

**UNKNOWN items:**

- **U-C1-1** — production usage share: legacy engine path vs hub path (§F7). Both wired; predominance not established.
- **U-C1-2** — whether `RegistryCategoryLoader`-supplied plugin categories (`{prefix}.registry_providers`) are exercised by any installed distribution in this workspace (mechanism KNOWN, instances UNKNOWN).
- **U-C1-3** — whether the X.6 canonical Protocol family (Loader/Validator/Normalizer/…, `canonical_registry_contract.py` L559–632) has concrete implementations wired in the live tree, or remains protocol-stage. Not established by this census.

## 6. Executed / Fenced / Dormant Classification Summary (B-R3-pattern status answers, C-R2/C-R4)

| Surface group | Status | Basis |
|---|---|---|
| Hub + builder + extension loaders | **EXECUTED** | §F1, §F8 production wirings; §7 test corpus |
| 9 BaseCategoryRegistry registries + Governor/Ingress | **EXECUTED** | §F2; hub defaults construct them (`hub.py` L240–248) |
| Precedence contract + arbitration engine | **EXECUTED** (engine) / CONTRACT-ONLY (rule objects) | §F3 |
| X.6/X.7 canonical contract layer | **CONTRACT-ONLY** (+ boundary adapter active in diagnostics) | §F4; U-C1-3 open |
| Workspace/manifest ingestion machinery | **EXECUTED** | §F5 + §F8 wirings |
| Chord stdlib resolution authority | **EXECUTED** | §F6 (+ golden/test consumers) |
| Legacy engine registry path | **EXECUTED (legacy, deprecated-by-contract)** | §F7 |
| CLI inspection/loader surfaces | **EXECUTED** | §F8 |
| Extra-taxonomy registries | **EXECUTED** (their own domains) | §F9 |
| Distributed scena-manifest ingestion | **FENCED** (intentional; tested) | §F10 |
| Distributed conflict/sync/consistency machinery | **CONTRACT-ONLY** (non-goal territory) | §F10 |
| Federation metadata bridge | **EXECUTED** (shim path) | §F10 |
| Retired registry surfaces | **NONE FOUND** in the registry family (no `archive/` registry estates located in this census) | §2 method scope |

**Dormancy observation (KNOWN):** no registry-family surface was found dormant-by-neglect. The one blocked surface (distributed scena ingestion) is fenced deliberately with suite-verified structured errors and standing authority posture (P-R2 expired-unexercised). This contrasts with the ECOS-B lowering census findings (P-5/P-6/P-8 dormancy) and is recorded without any retirement reasoning — no surface here is classified by dormancy alone.

## 7. Census Observations (classification only — no consolidation recommendation, C-R1)

1. **One precedence hierarchy, two enforcement theatres.** The `RegistryPrecedenceLayer` contract and the chord stdlib load-order/namespace-protection machinery are different mechanisms at different layers — ingestion order (load-time, chord domain) versus resolution precedence (lookup-time, runtime domain). They are recorded as **complementary classification objects**, not as competing authorities (C-R5: multiple mechanisms ≠ multiple resolutions). Any interpretation that they should be unified is an authority-level question and is deliberately not raised here (C-R1).
2. **The trust-layer model exists in code exactly as the Authority Context described.** Workspace→plugin→stdlib layering with protected cores (`no_override_protected_core: True`, `discovery.py` L1488–1492; protected core pipes, `pipes/registry.py` L53; `StandardLibraryOverrideError`, `chord/stdlib/loader.py` L454) and the layer vocabulary in `_build_scena_metadata_extensions` (L3092–3098) match Authority Context Context 7's "deliberate architectural behaviour rather than duplication" framing. Separation-with-precedence is evidenced as designed behaviour.
3. **Substrate unification is already partial and real.** Ten+ registries across two domains (chorais runtime + chord stdlib) share `BaseCategoryRegistry`; eleven surfaces conform to the `RuntimeRegistry` verb set. This is an existing coherence fact, recorded as such — it is **not** a recommendation that further consolidation is needed or unnecessary (C-R1).
4. **The deprecated-by-contract legacy path is a governed compatibility surface, not hidden architecture.** Its deprecation is declared in-contract (`registry.py` L127–134), its lifecycle is contract-managed (`registry_shim_boundary_migration_contract.py` L17–23, L90–93), and its bridge is the official shim (AO-5 assimilation posture). Zero hidden-compatibility-pattern concern arises from this census reading; a formal prohibited-pattern sweep remains a tranche-level exit check (exit g), not a census claim.
5. **The 8-value `RegistryCategory` exists at two code sites.** Both verified identical (PROVIDER…SCENA); the boundary adapter declares itself a self-contained shadow to avoid import cycles (`registry_entry_boundary_adapter.py` L1–5). C-R5 test: apparent duplication, explained mechanism, no authority conflict evidenced. Recorded for the C-R4 classification; no action implied.
6. **Hub category names and boundary taxonomy differ deliberately.** Hub categories are plural runtime keys (`providers`, `personas`, `clusters`, `scenas`, …) while the entry taxonomy is singular (`provider`, `persona`, …); `WorkspaceRegistry._entry_category = "governor"` (`workspace/registry.py` L47) shows cross-category entry classification is by design. Recorded as a naming/classification fact for any later semantic-resolution work; no normalization recommendation is made (C-R1).
7. **"Single resolver path" language already exists in runtime code** (`chorus_executor.py` L14–18; `cognition_integration.py` L109–115). The census records the phrase and its locators; interpreting it as the resolution-model anchor (O8) is ECOS-C interpretation work that follows from authority direction, not from this census (C-R1/C-R3).
8. **Extra-taxonomy registries cluster in governance/ops/natos/distributed-schema domains** (§F9). Under the Authority Context lifecycle-responsibility lens, these own non-capability lifecycle concerns (deprecation records, SLOs, schema expectations, command tables, Abyss versions). They are classified as distinct-domain registries — neither absorbed nor condemned (C-R5).

## 8. Unknowns & Open Items for Authority

| ID | Item | Suggested disposition path (not commissioned) |
|---|---|---|
| U-C1-1 | Legacy-path vs hub-path production usage share | Await authority direction; potentially resolvable via ECOS-C evidence work or declared out of scope |
| U-C1-2 | Plugin-category entry points (`{prefix}.registry_providers`) — installed instances | Census-grade UNKNOWN; only relevant if plugin-ecosystem scope is commissioned (ECOS-D territory per Authority Context) |
| U-C1-3 | X.6 Protocol family concrete implementations | Candidate question for a follow-on ECOS-C work unit **if** authority commissions one; no unit is requested here |

No work unit, stream, or investigation is requested by this record. The census is complete on its commissioned scope (charter §10 R-1 + C-R2/C-R4).

## 9. Consistency Verification

| # | Check | Result |
|---|---|---|
| 1 | Every listed surface carries a verified `<path> <locator>` from this session's reads/greps | PASS (all §F1–F11 rows) |
| 2 | No consolidation/unification/merge recommendation appears anywhere | PASS (C-R1 audit of §5/§7 wording) |
| 3 | C-R6 columns kept separate in every classification table | PASS (ownership / authority role / execution / resolution role distinct) |
| 4 | Routed-away estates flagged and not absorbed (P-5/P-8→DX, P-6→ECOS-E, Sutarti/distributed non-goals, XM8) | PASS (§F9, §F10 boundary rows) |
| 5 | C-2 remainder untouched and uncommissioned | PASS (no C-2/provenance work referenced as scope) |
| 6 | KNOWN/INFERRED/UNKNOWN labels present on every determination | PASS (§5, §6, §8) |
| 7 | Duplication findings tested against C-R5 lessons | PASS (§7 items 1, 5, 6) |
| 8 | Single Resolution used as lens only | PASS (§3 quotes context; §7 item 7 defers interpretation) |
| 9 | Protected areas unwritten; suite untouched | PASS (read-only session; no `docs/` writes) |
| 10 | Canonical identifiers used; no version-header alignment performed | PASS (FM-M2 `ECOS-C:1`; C-R8/FM directive §7) |

## 10. Reconciliation Section (PENDING)

Reconciliation disposition for ECOS-C:1 occurs at tranche reconciliation. Nothing in this section is asserted yet.

---

**End of record.** Census complete on commissioned scope. Status: COMPLETE. Awaiting authority review and any subsequent commissioning decision.
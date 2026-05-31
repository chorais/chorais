# X.10.N-1 Registry Loading, Discovery & Precedence Diagnostic

Date: 2026-05-30  
Scope: Pre-consolidation diagnostic before X.11 registry/runtime unification

## 0) Scope Integrity Notes

- Requested path chorais/execution/precedence_shadow_adapter.py does not exist in this repository. Discovery and precedence behavior are implemented in [chorais/execution/discovery.py](../execution/discovery.py#L1422), [chorais/execution/registry_precedence_overlay_contract.py](../execution/registry_precedence_overlay_contract.py#L17), and [chorais/execution/precedence_engine.py](../execution/precedence_engine.py#L159).
- Legacy shim surfaces for CLI/onboarding are present and currently redirect to ensemble implementations: [chord/cli_extensions.py](../../chord/cli_extensions.py#L5), [chord/chord_onboard.py](../../chord/chord_onboard.py#L5).

## 1) Registry Loading Map

| Category | Registry Type | Primary Loader/Ingress | Registration Surface | Retrieval Surface | Notes |
|---|---|---|---|---|---|
| providers | [ProviderRegistry](../providers/registry.py#L57) | Builder, entry-point discovery | [register](../providers/registry.py#L74), [register_backend](../providers/registry.py#L98), [register_capabilities](../providers/registry.py#L121) | [get](../providers/registry.py#L126), [get_entry](../providers/registry.py#L132), [capabilities](../providers/registry.py#L160) | BaseCategory-backed entry model |
| persona | [PersonaRegistry](../persona/registry.py#L76) | Builder/manual and metadata paths | [register](../persona/registry.py#L95), [register_provider_mapping](../persona/registry.py#L149) | [get](../persona/registry.py#L116), [resolve_provider_mapping](../persona/registry.py#L163) | Provider mapping bridge |
| cluster | [ClusterRegistry](../cluster/registry.py#L75) | Builder/manual and metadata paths | [register](../cluster/registry.py#L94), [register_persona_mapping](../cluster/registry.py#L148) | [get](../cluster/registry.py#L115), [resolve_persona_mapping](../cluster/registry.py#L160) | Persona routing bridge |
| pipes | [PipeRegistry](../pipes/registry.py#L42) | Builder manifests + entry points | [register](../pipes/registry.py#L55), [register_capabilities](../pipes/registry.py#L76) | [get](../pipes/registry.py#L80), [get_entry](../pipes/registry.py#L86) | Manifest-first + plugin override |
| memory | [MemoryRegistry](../memory/registry.py#L41) | Builder + entry-point discovery | [register](../memory/registry.py#L54), [register_capabilities](../memory/registry.py#L75) | [get](../memory/registry.py#L79), [get_entry](../memory/registry.py#L85) | BaseCategory-backed |
| safety | [SafetyRegistry](../safety/registry.py#L42) | Builder + entry-point discovery | [register](../safety/registry.py#L59), [register_backend](../safety/registry.py#L80) | [get](../safety/registry.py#L114), [get_entry](../safety/registry.py#L120) | Pipeline semantics |
| ingress | [IngressRegistry](../ingress/registry.py#L23) | Direct registration | [register](../ingress/registry.py#L37), [register_backend](../ingress/registry.py#L41) | [get](../ingress/registry.py#L51), [capabilities](../ingress/registry.py#L66) | Lightweight, not BaseCategory-backed |
| governor | [GovernorRegistry](../governor/registry.py#L21) | Direct registration | [register](../governor/registry.py#L35), [register_backend](../governor/registry.py#L39) | [get](../governor/registry.py#L50), [capabilities](../governor/registry.py#L61) | Lightweight, not BaseCategory-backed |
| scena | [ScenaRegistry](../scena/registry.py#L139) | Manifests + canonical ingestion | [register](../scena/registry.py#L166), [ingest_scena](../scena/registry.py#L197) | [get](../scena/registry.py#L250), [get_entry](../scena/registry.py#L256) | HOT/WARM/COLD lifecycle operations |
| workspace | [WorkspaceRegistry](../workspace/registry.py#L44) | Manual and builder materialization | [register](../workspace/registry.py#L68) | [get](../workspace/registry.py#L92), [get_entry](../workspace/registry.py#L98) | Generic Any/Any layer |

Substrate and entry boundary:
- Category substrate and metadata normalization: [chorais/registry/base_registry.py](../registry/base_registry.py#L18)
- Registry entry envelope and diagnostics: [chorais/registry_entry_boundary_adapter.py](../registry_entry_boundary_adapter.py#L53)
- Provenance attach/merge/hash: [chorais/registry_provenance_attacher.py](../registry_provenance_attacher.py#L89)

## 2) Discovery Mechanisms

| Mechanism | Trigger | Source | Coverage | Precedence Behavior |
|---|---|---|---|---|
| Runtime extension entry-point scan | Builder discover call | [scan_entry_points](../execution/discovery.py#L250) and groups [providers/memory/safety/pipes/scenas](../execution/discovery.py#L272) | Adapter classes and optional metadata/capabilities | Controlled by discover override mode |
| Registry category provider scan | Builder discover call | [RegistryCategoryLoader.scan_entry_points](../execution/discovery.py#L709) with group [registry_providers](../execution/discovery.py#L716) | Dynamic category registries | Merged into hub category map |
| Builder discover orchestration | Runtime setup | [RuntimeRegistryHubBuilder.discover](../execution/discovery.py#L1422) | All extension + category loaders | static vs dynamic via [override_precedence](../execution/discovery.py#L1425) |
| Workspace scena manifest ingestion | Explicit builder call | [with_workspace_scena_manifest](../execution/discovery.py#L1073) | Workspace scena definitions | Current layer tagged as workspace-scena source |
| Plugin scena manifest ingestion | Explicit builder call | [with_plugin_scena_manifest](../execution/discovery.py#L1090) | Plugin/bundle scenas | Subject to dynamic override |
| Stdlib pipe manifest ingestion | Explicit builder call | [with_stdlib_pipe_manifest](../execution/discovery.py#L1242) | Core shipped pipes | Base layer unless superseded |
| Workspace pipe manifest ingestion | Explicit builder call | [with_workspace_pipe_manifest](../execution/discovery.py#L1259) | Local user/workspace pipes | Overlay candidate |
| X10 metadata registry roots | Registry constructor/load | Provider roots [x10/providers/registry.py](../x10/providers/registry.py#L29), Persona roots [x10/personas/registry.py](../x10/personas/registry.py#L28), Scena roots [x10/scena_library/registry.py](../x10/scena_library/registry.py#L29) | Bundle metadata under bundles directories | Deterministic file-order load |

Security/compatibility hooks active in discovery and admission paths:
- Discovery security gate canonical eval: [chorais/discovery_security_gate.py](../discovery_security_gate.py#L257)
- Loader gate authoritative runner: [chorais/discovery_security_gate.py](../discovery_security_gate.py#L375)
- Compatibility resolution gate: [chorais/compatibility_gate.py](../compatibility_gate.py#L307)

## 3) Precedence & Overlay Rules

| Rule Area | Contract/Engine | Implemented In | Diagnostic |
|---|---|---|---|
| Canonical precedence layers | [RegistryPrecedenceLayer enum](../execution/registry_precedence_overlay_contract.py#L17) | Precedence metadata contract | Layer vocabulary is centralized and reusable |
| Entry precedence metadata construction | [build_precedence_metadata](../execution/registry_precedence_overlay_contract.py#L77) | Discovery/builder attach path | Correct place to normalize overlay claims |
| Precedence validation | [validate_precedence_contract](../execution/registry_precedence_overlay_contract.py#L297) | Contract checks | Fails malformed precedence envelope |
| Discovery-time override mode | [discover override_precedence](../execution/discovery.py#L1425) + dynamic branch logic [discovery.py](../execution/discovery.py#L1487) | Builder discovery merge | static preserves incumbent, dynamic allows override |
| Arbitration semantics | [PrecedenceArbitrationEngine](../execution/precedence_engine.py#L159), [arbitrate](../execution/precedence_engine.py#L213) | Runtime conflict handling | Supports dominant/fallback/suppressed/ambiguous/escalate outcomes |
| Hub enforcement hook | [_enforce_entry_precedence](../execution/hub.py#L437) | Runtime access path | Enforces admissibility before returning entries |

Absence note:
- No dedicated precedence_shadow_adapter module exists. Shadow behavior is distributed across contract + arbitration + hub enforcement. See [registry_precedence_overlay_contract.py](../execution/registry_precedence_overlay_contract.py#L17), [precedence_engine.py](../execution/precedence_engine.py#L159), and [hub.py](../execution/hub.py#L437).

## 4) RuntimeRegistryHub Integration

Narrative:
- The builder materializes discovered/manual/manifest assets into typed registries and then into a single hub facade at [build](../execution/discovery.py#L1728).
- Runtime resolution is mediated through typed getters in hub, with policy checks run before handoff.
- Governance, precedence, lifecycle, and federation are all enforced in hub-level choke points, making hub the authoritative runtime access surface.

| Concern | Entry Point | Enforcement/Bridge |
|---|---|---|
| Provider resolution | [get_provider](../execution/hub.py#L1681) | Governance + precedence + lifecycle + federation checks |
| Persona resolution | [get_persona](../execution/hub.py#L1726) | Same hub enforcement chain |
| Cluster resolution | [get_cluster](../execution/hub.py#L1736) | Same hub enforcement chain |
| Pipe resolution | [get_pipe](../execution/hub.py#L1746) | Same hub enforcement chain |
| Scena resolution | [get_scena](../execution/hub.py#L1758) | Same hub enforcement chain |
| Generic category access | [get_registry](../execution/hub.py#L1775) | Category-level retrieval path |
| Governance enforcement | [_enforce_entry_governance](../execution/hub.py#L424) | Uses governance bridge/profile logic |
| Precedence enforcement | [_enforce_entry_precedence](../execution/hub.py#L437) | Uses precedence metadata/admissibility |
| Lifecycle enforcement | [_enforce_entry_lifecycle](../execution/hub.py#L449) | Blocks invalid lifecycle states |
| Federation enforcement | [_enforce_entry_federation](../execution/hub.py#L477) | Validates federation policy |
| Boundary diagnostics collection | [_collect_boundary_diagnostics](../execution/hub.py#L1933) | Aggregates entry-boundary issues |

Supporting policy components:
- Governance metadata projection/validation: [chorais/execution/governance_metadata_bridge.py](../execution/governance_metadata_bridge.py#L75)
- Runtime governance profile admissibility: [chorais/runtime/governance_profile_resolver.py](../runtime/governance_profile_resolver.py#L33)
- Provider/pipe/persona compatibility matrices: [chorais/runtime/governance_provider_pipe_contract.py](../runtime/governance_provider_pipe_contract.py#L98)

## 5) Resolution Order (Deterministic)

Provider resolution order:
1. Persona-level provider mapping resolve in [persona registry mapping](../persona/registry.py#L163).
2. Runtime/provider selection path in [select_provider](../runtime/provider_runtime.py#L101).
3. Hub typed fetch and enforcement in [get_provider](../execution/hub.py#L1681).
4. Invocation and fallback in [invoke_provider](../runtime/provider_runtime.py#L238) and [fallback_to_next_provider](../runtime/provider_runtime.py#L335).

Persona resolution order:
1. Cluster persona mapping in [resolve_persona_mapping](../cluster/registry.py#L160).
2. Persona execution resolution in [PersonaExecutor.execute](../runtime/persona_executor.py#L108).
3. Provider/model sub-resolution in [_resolve_provider](../runtime/persona_executor.py#L625) and [_resolve_model](../runtime/persona_executor.py#L667).

Cluster resolution order:
1. Cluster fetch from hub [get_cluster](../execution/hub.py#L1736).
2. Persona routing in [_route_personas](../runtime/cluster_executor.py#L117).
3. Arbitration in [_arbitrate](../runtime/cluster_executor.py#L233).

Pipe resolution order:
1. Base and overlay ingestion from [with_stdlib_pipe_manifest](../execution/discovery.py#L1242) then [with_workspace_pipe_manifest](../execution/discovery.py#L1259).
2. Plugin entry-point merge in [discover](../execution/discovery.py#L1422) according to override mode.
3. Hub retrieval and enforcement in [get_pipe](../execution/hub.py#L1746).

Scena resolution order:
1. Workspace/plugin manifest ingestion via [with_workspace_scena_manifest](../execution/discovery.py#L1073) and [with_plugin_scena_manifest](../execution/discovery.py#L1090).
2. Registry persistence/lifecycle in [ScenaRegistry.ingest_scena](../scena/registry.py#L197), [promote_scena](../scena/registry.py#L304), [archive_scena](../scena/registry.py#L292).
3. Hub retrieval and enforcement in [get_scena](../execution/hub.py#L1758).

Workspace/ecosystem/runtime precedence order:
1. Static base: stdlib and builder-seeded entries.
2. Workspace overlays via explicit workspace manifests.
3. Plugin discovery overlays (entry points/category providers).
4. Runtime admissibility checks (governance/compatibility/security).
5. Arbitration and fallback when contention remains.

## 6) Post-Split Impact Analysis (x10 -> ensemble)

Observed split posture:
- Ensemble has active CLI/LSP surfaces, while chord keeps compatibility shims.
- Core runtime registry discovery remains under chorais execution/discovery + hub stack.

Preserve as-is:
- Registry substrate and hub enforcement architecture in [chorais/execution/hub.py](../execution/hub.py#L1681) and [chorais/registry/base_registry.py](../registry/base_registry.py#L18).
- Discovery entry-point and manifest APIs in [chorais/execution/discovery.py](../execution/discovery.py#L1422).
- X10 metadata registries for deterministic bundle loading in [chorais/x10/providers/registry.py](../x10/providers/registry.py#L25), [chorais/x10/personas/registry.py](../x10/personas/registry.py#L24), and [chorais/x10/scena_library/registry.py](../x10/scena_library/registry.py#L25).

Adapt for ensemble-centric future:
- LSP workspace symbol source currently takes externally provided tuples in [workspace_symbols_from_assets](../../ensemble/lsp/metadata_extractors.py#L64). It should consume RuntimeRegistryHub snapshots (or a canonical export) to avoid drift between editor view and runtime registry truth.
- CLI execution still routes through run_chord pipeline in [ensemble/cli/cli_extensions.py](../../ensemble/cli/cli_extensions.py#L141). Introduce a hub-introspection subcommand that prints active registry entries by layer/category for diagnostics.
- Compatibility shims in [chord/cli_extensions.py](../../chord/cli_extensions.py#L5) and [chord/chord_onboard.py](../../chord/chord_onboard.py#L5) are correct transitional behavior; maintain until X.11 cutover gates complete.

Risk if unchanged:
- Editor symbol/search surfaces may show metadata artifacts not matching effective runtime overlays/admissibility outcome.
- Operational diagnostics for registry precedence remain runtime-internal, limiting supportability for marketplace-style bundle installs.

## 7) X.11 Readiness Checklist

Ready now:
- Canonical discovery + precedence contract layers are implemented and linked to runtime hub enforcement.
- Category registries are mostly substrate-consistent with explicit typed get/get_entry/list/capabilities APIs.
- Security/governance/compatibility checks are present on the hot path.

Blockers before X.11:
- Missing explicit precedence shadow adapter contract module (requested surface absent); decision needed: formalize a dedicated adapter API or ratify distributed model as final.
- Ingress/Governor are not BaseCategory-backed; decide whether X.11 requires substrate unification for metadata/provenance parity.
- No first-class registry export endpoint for CLI/LSP to consume authoritative effective registry state.

Required pre-X.11 actions:
1. Define and freeze a canonical registry snapshot/export schema at hub level for tool consumers.
2. Bind ensemble LSP workspace symbol discovery to hub snapshot instead of externally assembled tuples.
3. Add CLI diagnostics command for precedence/layer visibility and conflict explanations.
4. Decide and document whether precedence-shadow adapter remains virtual (distributed) or becomes a concrete module.
5. Normalize ingress/governor metadata handling to match boundary/provenance expectations where needed.

Confidence:
- High for discovery/loading/precedence implementation mapping.
- Medium for long-term tooling alignment until hub snapshot API is formalized.

## 1) Registry Inventory Table

| Registry Surface | Class or Protocol | Stores | File Path | Registration | Resolution | Precedence and Overlay | Provenance | Compatibility, Security, Governance |
|---|---|---|---|---|---|---|---|---|
| Core registry substrate | BaseCategoryRegistry | Canonical RegistryEntry plus adapter and capability maps | [chorais/registry/base_registry.py](chorais/registry/base_registry.py) | register(name, adapter, capabilities, metadata_extensions, boundary, source, namespace) | get, get_entry, iter_entries, get_capabilities | No category policy here; overlay and precedence are enforced upstream in hub | Normalizes and persists metadata_extensions; emits boundary diagnostics via validate_registry_entry | Alias normalization for legacy metadata keys; category-specific validators are delegated to subclasses |
| Provider registry | ProviderRegistry | ProviderBackend adapters plus ProviderBackendCapabilities | [chorais/providers/registry.py](chorais/providers/registry.py) | register and register_backend, optional projection from backend.capabilities | get, get_entry, get_capabilities, list_providers | Uses hub-level precedence metadata and enforcement | RegistryEntry metadata carries provenance_contract | Required metadata domains include version, security, provenance, federation, governance; strict checks for trust_level and governance risk and impact |
| Persona registry | PersonaRegistry | Persona payload dict plus PersonaCapabilities and provider mapping | [chorais/persona/registry.py](chorais/persona/registry.py) | register payload, register_capabilities, register_provider_mapping | get, get_entry, capabilities, resolve_provider_mapping | Uses hub precedence contract and arbitration | Provenance carried in metadata_extensions and can be attached by hub bridge | Required governance and security domains; compatibility declaration is represented in PersonaMetadataExtension and runtime compatibility gates |
| Cluster registry | ClusterRegistry | Cluster payload dict plus ClusterCapabilities and persona mapping | [chorais/cluster/registry.py](chorais/cluster/registry.py) | register payload, register_capabilities, register_persona_mapping | get, get_entry, capabilities, resolve_persona_mapping | Uses hub precedence contract and arbitration | Provenance carried in metadata_extensions and bridge-attached by hub | Required governance and security domains; compatibility declaration in ClusterMetadataExtension and runtime admissibility |
| Pipe registry | PipeRegistry | PipeAdapter plus PipeCapabilityContract | [chorais/pipes/registry.py](chorais/pipes/registry.py) | register and register_capabilities | get, get_entry, get_capabilities, list_pipes | Precedence policy enforced by hub; policy must be authoritative when present | Provenance domain is required by pipe registry contract | Requires security and provenance domains; security trust_level is validated |
| Memory registry | MemoryRegistry | MemoryAdapter plus MemoryCapabilities | [chorais/memory/registry.py](chorais/memory/registry.py) | register and register_capabilities | get, get_entry, get_capabilities, list_backends | Hub-level precedence policy | Provenance domain is required | Requires security and provenance metadata domains with trust-level checks |
| Safety registry | SafetyRegistry | SafetyAdapter plus SafetyCapabilities or SafetyBackendCapabilities | [chorais/safety/registry.py](chorais/safety/registry.py) | register or register_backend, register_capabilities | get, get_entry, get_capabilities, get_backend_capabilities | Hub precedence and evaluator pipeline | Provenance optional but supported via metadata extensions | Requires security and governance domains; pipeline config validation against capabilities |
| Workspace registry | WorkspaceRegistry | Cross-category workspace entries with WorkspaceStoredAdapter envelope | [chorais/workspace/registry.py](chorais/workspace/registry.py) | register with workspace_category and metadata_extensions | get, get_entry, list, capabilities | Behaves as workspace overlay container over category entries | Carries provenance_contract and category source in workspace_category | Requires governance, security, provenance, federation, precedence; enforces allowed workspace categories |
| Scena registry | ScenaRegistry | ScenaConfig and ScenaCapabilityContract, plus warm and cold stores | [chorais/scena/registry.py](chorais/scena/registry.py) | register or ingest_scena with lifecycle metadata | get, get_entry, get_scena, capabilities | Includes lifecycle-aware tier materialization; hub still enforces precedence metadata | Provenance is required metadata domain | Requires governance, security, provenance, federation, precedence, and scena_lifecycle_contract |
| Ingress registry | IngressRegistry | Backend object plus IngressBackendCapabilities | [chorais/ingress/registry.py](chorais/ingress/registry.py) | register or register_backend and optional register_capabilities | get, list, capabilities | No internal precedence logic; hub can apply category-level enforcement | No canonical provenance attachment inside this class | No internal metadata gate; lighter legacy-style contract |
| Governor registry | GovernorRegistry | GovernorBackend plus GovernorBackendCapabilities | [chorais/governor/registry.py](chorais/governor/registry.py) | register or register_backend with conformance assertion | get, list, capabilities | No internal precedence logic; hub applies cross-category rules | No canonical provenance attachment inside this class | No internal metadata domains; conformance is enforced via backend protocol |
| Runtime registry protocol | RuntimeRegistry protocol and assert_runtime_registry | Protocol for category registries | [chorais/execution/runtime_registry.py](chorais/execution/runtime_registry.py) | N/A | get, list, capabilities contract | N/A | N/A | Protocol gate for hub construction |
| Runtime registry facade | RuntimeRegistryHub | Registry map by category with enforcement metadata stores | [chorais/execution/hub.py](chorais/execution/hub.py) | Constructor wires registries and validates protocol compliance | get_entry plus typed getters get_provider, get_persona, get_cluster, get_pipe, get_registry | Canonical precedence and overlay enforcement path; authoritative-only policies, arbitration engine, evaluator pipeline | Seeds and normalizes provenance_contract defaults; bridges to federation and shim metadata | Runs X9 enforcement, governance validation, security gate, shim lifecycle, federation checks, precedence policy checks |
| Legacy execution registry contract | ProviderRegistry ABC plus ProviderBackend ABC | Legacy provider backend abstraction | [chorais/execution/registry.py](chorais/execution/registry.py) | Legacy-oriented abstractions | get_backend abstraction | Not handled here | Not handled here | Legacy contract, superseded by category registries and hub |
| x10 provider ecosystem registry | ProviderRegistryX101 | Provider bundle metadata and adapter entrypoints | [chorais/x10/providers/registry.py](chorais/x10/providers/registry.py) | load from bundle roots and metadata discovery | get_provider, select_provider, load_adapter | Deterministic selection; not runtime hub precedence | Metadata includes governance compatibility and persona compatibility checks | Ecosystem-level contract validations via bundle schema |
| x10 persona ecosystem registry | PersonaRegistryX102 | Persona bundle metadata and adapter entrypoints | [chorais/x10/personas/registry.py](chorais/x10/personas/registry.py) | load from persona.json bundles | get_persona, select_persona, load_adapter | Deterministic selection; outside runtime hub precedence engine | Governance and provider compatibility held in metadata | Ecosystem bundle schema governs admissibility |
| x10 scena library ecosystem registry | ScenaLibraryRegistryX103 | Scena template and macro metadata | [chorais/x10/scena_library/registry.py](chorais/x10/scena_library/registry.py) | load discovered library.json bundles | get_template, get_macro, select_template, render | Deterministic template and macro selection | Metadata-driven lineage and schema in library bundle | Ecosystem validation via schema and deterministic parameter checks |

### Requested-path coverage notes

- Requested runtime registry module is represented by [chorais/execution/runtime_registry.py](chorais/execution/runtime_registry.py) in this codebase.
- Requested execution pipe registry module is not present under chorais execution; active runtime pipe registry implementation is [chorais/pipes/registry.py](chorais/pipes/registry.py).
- Requested category registries are all present and covered: [chorais/providers/registry.py](chorais/providers/registry.py), [chorais/persona/registry.py](chorais/persona/registry.py), [chorais/pipes/registry.py](chorais/pipes/registry.py), [chorais/ingress/registry.py](chorais/ingress/registry.py), [chorais/governor/registry.py](chorais/governor/registry.py), [chorais/cluster/registry.py](chorais/cluster/registry.py), plus registry substrate [chorais/registry/base_registry.py](chorais/registry/base_registry.py).

---

## 2) Persona System Report

### Persona registry structure
- Runtime persona registry is [chorais/persona/registry.py](chorais/persona/registry.py).
- It stores payload dictionaries keyed by persona identifier, usually Name@Version keys.
- It supports:
  - Capability contract storage via PersonaCapabilities
  - Provider/model binding via PersonaProviderMapping
  - Metadata envelope via PersonaMetadataExtension

### Persona metadata
- PersonaMetadataExtension includes identity, governance, behavioral, lifecycle, lifecycle_governance, forensics, ethics, compatibility_profile, compatibility, posture, and metadata.
- Registry metadata_extensions is canonicalized through boundary entry construction in [chorais/registry_entry_boundary_adapter.py](chorais/registry_entry_boundary_adapter.py).

### Persona compatibility rules
- Structural compatibility contract: [chorais/compatibility_gate.py](chorais/compatibility_gate.py) evaluates semantic version compatibility in shadow mode.
- Runtime governance compatibility checks: [chorais/runtime/governance_profile_resolver.py](chorais/runtime/governance_profile_resolver.py) validates:
  - governanceId to profile id matching
  - governance schema compatibility
  - provider to persona compatibility matrix
  - pipe to persona compatibility matrix
- Canonical compatibility matrices are declared in [chorais/runtime/governance_matrices.py](chorais/runtime/governance_matrices.py) and [chorais/runtime/governance_provider_pipe_contract.py](chorais/runtime/governance_provider_pipe_contract.py).

### Persona to scena to runtime integration
- Scena to runtime context materialization is deterministic in [chorais/runtime/context_builder.py](chorais/runtime/context_builder.py).
- Assembly graph orchestration dispatches node execution through persona and cluster executors in [chorais/runtime/assembly_executor.py](chorais/runtime/assembly_executor.py).
- Persona execution lifecycle in [chorais/runtime/persona_executor.py](chorais/runtime/persona_executor.py):
  - resolve provider and model
  - pre safety checks
  - memory retrieval
  - provider invoke
  - post safety checks
  - memory writeback

### Persona execution surfaces
- Provider surface via hub get_provider and provider backend invoke path:
  - [chorais/runtime/persona_executor.py](chorais/runtime/persona_executor.py)
  - [chorais/runtime/provider_runtime.py](chorais/runtime/provider_runtime.py)
  - [chorais/provider/backend/interface.py](chorais/provider/backend/interface.py)
- Safety surface via [chorais/safety/registry.py](chorais/safety/registry.py)
- Memory surface via [chorais/memory/registry.py](chorais/memory/registry.py)

### Persona governance metadata
- Governance family normalization and legacy-field rejection is enforced in [chorais/governance_metadata_family.py](chorais/governance_metadata_family.py).
- Authoritative governance bridge projection and validation is in [chorais/execution/governance_metadata_bridge.py](chorais/execution/governance_metadata_bridge.py).
- Runtime context requires explicit governance_profile_id and governanceMetadata shape in [chorais/runtime/runtime_classes.py](chorais/runtime/runtime_classes.py).

---

## 3) Cluster System Report

### Cluster registry
- Implemented in [chorais/cluster/registry.py](chorais/cluster/registry.py).
- Stores cluster payload dictionaries and supports capability contracts and persona mapping contracts.

### Cluster metadata
- ClusterMetadataExtension mirrors persona metadata pillars: identity, governance, behavioral, lifecycle, lifecycle_governance, forensics, ethics, compatibility, posture.
- Required metadata domains include governance_contract and security_contract.

### Cluster execution semantics
- Multi-persona routing and deterministic execution order are in [chorais/runtime/cluster_executor.py](chorais/runtime/cluster_executor.py).
- Routing behavior:
  - Uses context persona bindings when present
  - Else resolves personas from cluster payload references
- Arbitration behavior:
  - first_success strategy, deterministic by sorted persona keys

### Cluster to scena to runtime integration
- Assembly executor node kind resolution can dispatch to cluster execution in [chorais/runtime/assembly_executor.py](chorais/runtime/assembly_executor.py).
- Cluster context metadata is initialized and propagated via runtime metadata fields in [chorais/runtime/cluster_executor.py](chorais/runtime/cluster_executor.py).
- Scena lifecycle container is represented by [chorais/runtime/scena_runtime.py](chorais/runtime/scena_runtime.py).

---

## 4) Provider System Report

### Provider registry
- Runtime provider registry: [chorais/providers/registry.py](chorais/providers/registry.py).
- Legacy execution provider abstraction: [chorais/execution/registry.py](chorais/execution/registry.py).
- Hub-level provider resolution and metadata enforcement: [chorais/execution/hub.py](chorais/execution/hub.py).

### Provider backend interface
- Canonical backend protocol is ProviderBackend with invoke and capabilities in [chorais/provider/backend/interface.py](chorais/provider/backend/interface.py).
- Request, response, signal, error, and capability typed models in [chorais/providers/models.py](chorais/providers/models.py).

### Provider runtime surfaces
- Deterministic provider selection and invocation pipeline in [chorais/runtime/provider_runtime.py](chorais/runtime/provider_runtime.py).
- Runtime adapter protocol and default adapter in [chorais/runtime/provider_adapter.py](chorais/runtime/provider_adapter.py).
- Optional lifecycle hooks are supported by maybe_load_model and maybe_shutdown in [chorais/provider/backend/interface.py](chorais/provider/backend/interface.py).

### Provider fidelity
- Provider drift and fidelity evaluation is explicit in [chorais/runtime/provider_fidelity.py](chorais/runtime/provider_fidelity.py), using total variation distance thresholding.

### Provider provenance
- Provenance metadata construction and merge mechanics are in [chorais/registry_provenance_attacher.py](chorais/registry_provenance_attacher.py).
- Runtime provenance bundle and replay equivalence chain logic is in [chorais/runtime/provenance_chain.py](chorais/runtime/provenance_chain.py) and [chorais/runtime/provenance_lifecycle.py](chorais/runtime/provenance_lifecycle.py).

### Provider governance metadata
- Provider contracts are carried as governance_contract and validated by hub and governance bridge:
  - [chorais/execution/hub.py](chorais/execution/hub.py)
  - [chorais/execution/governance_metadata_bridge.py](chorais/execution/governance_metadata_bridge.py)
- Provider and pipe governance schema and compatibility matrices are formalized in [chorais/runtime/governance_provider_pipe_contract.py](chorais/runtime/governance_provider_pipe_contract.py).

---

## 5) Pipes System Report

### Pipe registry
- Main runtime pipe registry is [chorais/pipes/registry.py](chorais/pipes/registry.py).
- Pipe adapter callable contract and pipe-specific errors are in [chorais/pipes/adapter.py](chorais/pipes/adapter.py).

### Pipe adapter
- PipeAdapter is callable with input and optional PipeContext.
- PipeContext carries session_id, trace_id, metadata.

### Pipe invocation semantics
- Registry semantics:
  - register pipe adapters
  - retrieve by name
  - optionally resolve capability contracts
- Runtime orchestration currently treats pipe references as governance and metadata surfaces in several places; there is no dedicated execution module named execution pipe registry in chorais execution.
- Assembly fallback behavior for unknown and tool and pipe node kinds currently routes through persona executor path in [chorais/runtime/assembly_executor.py](chorais/runtime/assembly_executor.py).

### Pipe to scena to runtime integration
- Pipe compatibility and governance constraints are represented in canonical matrices and metadata:
  - [chorais/runtime/governance_provider_pipe_contract.py](chorais/runtime/governance_provider_pipe_contract.py)
  - [chorais/runtime/governance_profile_resolver.py](chorais/runtime/governance_profile_resolver.py)
- Hub exposes pipe retrieval and capability methods and enforces governance, security, and compatibility checks on pipe entries in [chorais/execution/hub.py](chorais/execution/hub.py).

---

## 6) Stdlib Classification Table

| Module or Area under chorais | Classification | Why |
|---|---|---|
| [chorais/runtime](chorais/runtime) | Runtime surface, frozen-oriented | Core runtime contracts, execution classes, governance contracts, canonical runtime objects, runtime loop and tracing |
| [chorais/execution](chorais/execution) | Runtime surface, frozen-oriented | Runtime hub, evaluator pipeline, precedence arbitration, security and governance bridges, runtime protocol contracts |
| [chorais/providers](chorais/providers) | Runtime surface | Canonical provider registry and provider typed models |
| [chorais/provider](chorais/provider) | Adapter and interface surface | Provider backend protocol contracts |
| [chorais/persona](chorais/persona) | Runtime surface | Persona registry and runtime identity payload handling |
| [chorais/cluster](chorais/cluster) | Runtime surface | Cluster registry and persona-routing payload handling |
| [chorais/pipes](chorais/pipes) | Runtime surface and adapter surface | Pipe registry and callable adapter contract |
| [chorais/memory](chorais/memory) | Runtime surface | Memory registry and runtime adapter wiring |
| [chorais/safety](chorais/safety) | Runtime surface and governance surface | Safety registry and policy surface integration |
| [chorais/scena](chorais/scena) | Runtime surface and lifecycle governance | Scena registry, lifecycle and tiered materialization |
| [chorais/ingress](chorais/ingress) | Runtime surface | Ingress backend models and ingress registry |
| [chorais/governor](chorais/governor) | Runtime surface | Governor backend protocol and registry |
| [chorais/workspace](chorais/workspace) | Overlay and registry surface | Cross-category workspace structural registry |
| [chorais/registry](chorais/registry) | Registry substrate | BaseCategoryRegistry shared mechanics |
| [chorais/registry_entry_boundary_adapter.py](chorais/registry_entry_boundary_adapter.py) | Governance and boundary surface | Canonical RegistryEntry construction and validation, boundary diagnostics |
| [chorais/registry_provenance_attacher.py](chorais/registry_provenance_attacher.py) | Governance and provenance surface | Provenance create, merge, validation, hashing |
| [chorais/compatibility_gate.py](chorais/compatibility_gate.py) | Governance and compatibility surface | Semver compatibility and diagnostics |
| [chorais/discovery_security_gate.py](chorais/discovery_security_gate.py) | Governance and security surface | Authoritative and shadow loader discovery security gating |
| [chorais/governance_metadata_family.py](chorais/governance_metadata_family.py) | Governance surface | Canonical governance metadata family enforcement |
| [chorais/orchestrator](chorais/orchestrator) | Ecosystem-adjacent orchestration surface | High-level orchestration models, less core than runtime and execution hub |
| [chorais/x10](chorais/x10) | Ecosystem surface, should move to ensemble | Bundle discovery registries for providers, personas, scena library, ecosystem packaging concerns |

---

## 7) Final Summary

### What parts of the stdlib are runtime vs ecosystem?

Runtime is centered on:
- [chorais/runtime](chorais/runtime)
- [chorais/execution](chorais/execution)
- Category runtime registries and contracts in [chorais/providers](chorais/providers), [chorais/persona](chorais/persona), [chorais/cluster](chorais/cluster), [chorais/pipes](chorais/pipes), [chorais/memory](chorais/memory), [chorais/safety](chorais/safety), [chorais/ingress](chorais/ingress), [chorais/governor](chorais/governor), [chorais/scena](chorais/scena), [chorais/workspace](chorais/workspace), and substrate contracts in [chorais/registry](chorais/registry).

Ecosystem is centered on:
- [chorais/x10](chorais/x10), which already behaves as bundle and library discovery infrastructure and is a strong candidate to live under ensemble.
- [chorais/orchestrator](chorais/orchestrator) is closer to orchestration-product surface than hard runtime core and is a secondary candidate for ecosystem placement depending on boundary decisions.
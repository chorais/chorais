# ADR 0001 — Runtime Registry Hub Architecture

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date:** 2026-03-31
**Status:** Accepted
**Deciders:** Branch 0 / Task X.4 working session
**Relates to:** X.4.REGISTRIES.1 – X.4.REGISTRIES.7

---

## Context

### The Problem

During Task X.4.2 (Provider Invocation Runtime), a structural conflict emerged:

The Chorus runtime system had accumulated **two separate, incompatible provider registry
surfaces**:

| Registry | Location | Interface | Purpose |
|---|---|---|---|
| `ProviderRegistry` (ABC) | `chorais/execution/registry.py` | `get_backend()`, `get_persona_payload()`, `get_cluster_payload()` | Legacy runtime orchestration — backends, persona/cluster routing |
| `ProviderRegistry` (concrete) | `chorais/providers/registry.py` | `get()`, `register()`, `get_capabilities()` | Adapter-oriented runtime invocation |

Runtime code that needed to invoke a provider had to branch on which registry type it
received.  Capability metadata was only tracked in the adapter-oriented path.  Memory and
safety subsystems had no runtime registries at all — only inline adapter references passed
through execution contexts.

Accepting this state as a permanent design would have required every new runtime component
(X.4.3 memory runtime, X.4.4 safety runtime, future distributed scheduler) to re-encode
the same compatibility branches.

### Forces

1. **Correctness** — two lookup paths (`.get_backend()` and `.get()`) for the same
   conceptual operation creates ambiguity and hidden coupling.
2. **Extensibility** — adding memory and safety runtime backends requires a third
   consistent pattern, not a new divergence.
3. **Testability** — each runtime component should be testable with a standard mock hub
   rather than bespoke in-test registry objects.
4. **Backward compatibility** — a significant body of integration tests and execution
   engine code depends on the legacy `ProviderRegistry` ABC surface and
   `MockProviderRegistry` test harness.
5. **Plugin ecosystem readiness** — future operator distributions need a stable
   extension point to register domain-specific adapters without forking core code.

---

## Decision

Introduce a **three-layer runtime registry architecture**:

```
┌────────────────────────────────────────────────────────────────┐
│                     RuntimeRegistryHub                         │
│  (chorais/execution/hub.py)                                    │
│  Immutable facade. One instance per execution boundary.        │
│                                                                │
│    .providers  → ProviderRegistry                              │
│    .memory     → MemoryRegistry                                │
│    .safety     → SafetyRegistry                                │
└──────────┬───────────────┬────────────────┬───────────────────┘
           │               │                │
  ProviderRegistry   MemoryRegistry   SafetyRegistry
  (providers/        (memory/         (safety/
   registry.py)       registry.py)     registry.py)
```

### Layer 1 — RuntimeRegistryHub (facade)

A single immutable object that is the **only runtime registry reference** runtime
components receive.  It holds one typed registry per category and exposes convenience
accessors (`get_provider`, `get_memory_backend`, `get_safety_pipeline`) as well as
a generic `get_registry(category)` for dispatch-style callsites.

- **Immutable after construction** — `__setattr__` raises `AttributeError`.
- **Copyable** — `__copy__` and `__deepcopy__` return `self` (safe because the hub is
  a shared immutable value rather than mutable state).
- **No category logic** — the hub never owns adapter behaviour; it only delegates.

### Layer 2 — Category-Specific Registries

Three registries, all following the same contract:

```
register(name, adapter)
get(name)                       # raises *NotFoundError if missing
register_capabilities(name, caps)
get_capabilities(name)          # returns default caps if unregistered
list_*()                        # stable-sorted list of registered names
```

| Registry | Location | Adapter ABC | Not-found error |
|---|---|---|---|
| `ProviderRegistry` | `chorais/providers/registry.py` | `ProviderAdapter` | `ProviderNotFoundError` |
| `MemoryRegistry` | `chorais/memory/registry.py` | `MemoryAdapter` | `MemoryBackendNotFoundError` |
| `SafetyRegistry` | `chorais/safety/registry.py` | `SafetyAdapter` | `SafetyPipelineNotFoundError` |

Capability structs (`ProviderCapabilities`, `MemoryCapabilities`, `SafetyCapabilities`)
are dataclasses with sensible defaults so that unregistered-capabilities lookups never
raise.

### Layer 3 — Compatibility Shim (transitional)

To avoid breaking the legacy `MockProviderRegistry` / `get_backend()` surface while the
migration is in progress:

- `LegacyProviderAdapterShim` — wraps a single legacy backend as a `ProviderAdapter`.
- `LegacyProviderRegistryShim` — wraps a legacy `ProviderRegistry` ABC instance as a
  full `chorais/providers/registry.py::ProviderRegistry`.
- `coerce_runtime_registry_hub(value)` — accepts any registry type and returns a
  `RuntimeRegistryHub` with appropriate wrapping.

The shim layer lives in `chorais/execution/compat/` and is expected to be removed once
the legacy execution registry has no remaining direct consumers.

### Hub Construction — Builder and Auto-Discovery (X.4.REGISTRIES.6)

Direct `RuntimeRegistryHub(providers=…, memory=…, safety=…)` construction is supported
for tests and explicit wiring.

For production use and plugin scenarios, `RuntimeRegistryHubBuilder` provides:

1. **Static wiring** — `with_provider()`, `with_memory()`, `with_safety()` and
   corresponding `with_*_capabilities()` methods.
2. **Auto-discovery** — `discover()` scans Python entry point groups:
   - `chorus.providers` → `ProviderAdapter` implementations
   - `chorus.memory` → `MemoryAdapter` implementations
   - `chorus.safety` → `SafetyAdapter` implementations
3. **Precedence rule** — static registrations always override discovered adapters with
   the same name.
4. **Fault isolation** — a broken entry point produces a `RegistryDiscoveryError` stored
   in `builder.discovery_errors`; the scan continues for other entry points.

Example entry point declaration (in a plugin's `pyproject.toml`):

```toml
[project.entry-points."chorus.providers"]
openai = "mypkg.providers.openai:OpenAIProviderAdapter"

[project.entry-points."chorus.memory"]
chroma = "mypkg.memory.chroma:ChromaMemoryBackend"
```

---

## Alternatives Considered

### A — Single Monolithic Registry

Merge all provider, memory, and safety lookups into one registry class.

**Rejected because:**
- Breaks single-responsibility — one class would own three incompatible domain models.
- Increases cross-category coupling, making category-isolated tests impossible.
- Does not naturally accommodate future new categories without modifying the class.

### B — Dict-of-Objects (no hub)

Pass a plain `dict[str, object]` as the registry.

**Rejected because:**
- No type safety at lookup time; callers must cast the result.
- No capability tracking is possible without additional convention.
- No stable named accessors — magic strings throughout runtime code.

### C — Keep Both Legacy Registries, Add Thin Wrappers Indefinitely

Maintain both `chorais/execution/registry.py` and `chorais/providers/registry.py` as
parallel authoritative surfaces, adding per-site `if hasattr(registry, "get_backend")`
branches.

**Rejected because:**
- Scales poorly — every new runtime component inherits the complexity.
- Provider capabilities are only available on the adapter-oriented path, so the token
  accounting and streaming-detection logic must always use the adapter-oriented path
  anyway, making the legacy path an increasing liability.

### D — Registry-per-Executor (no shared facade)

Each executor (`PersonaExecutor`, `ClusterExecutor`, assembly nodes) owns its own
registry reference with no shared hub.

**Rejected because:**
- Context propagation becomes inconsistent — `ExecutionContext` cannot carry a single
  reliable registry reference.
- Debugging cross-executor capability queries requires inspecting multiple objects.

---

## Consequences

### Positive

- **Single import surface**: runtime components import only `RuntimeRegistryHub` and
  call typed accessors — no conditional branching on registry type.
- **Consistent extension pattern**: Adding a new category (e.g. `tools`) follows the
  same pattern as `providers`, `memory`, and `safety` — create a category registry,
  add a field to the hub, expose a typed accessor.
- **Plugin-ready**: `chorus.providers` / `chorus.memory` / `chorus.safety` entry point
  groups define a stable public extension contract without requiring framework changes.
- **Testability**: `RuntimeRegistryHubBuilder` with static wiring replaces bespoke
  registry mocks in all unit tests.
- **Immutability guarantee**: hub cannot be mutated mid-execution, eliminating an entire
  class of thread-safety bugs.

### Negative / Trade-offs

- **Legacy shim debt**: `chorais/execution/compat/` is a transitional layer that adds
  indirection.  It must be cleaned up once all consumers migrate.
- **Cluster routing coupling**: `PersonaExecutor._registry_payload_source` preserves a
  reference to the original pre-coerced registry specifically to allow cluster executors
  to call `get_persona_payload()` / `get_cluster_payload()`.  This coupling should be
  resolved when the cluster routing model is refactored.
- **Entry point loading is eager at builder time**: `discover()` loads all matching
  entry points at `build()` preparation time.  In environments with many installed
  packages this could slow startup.  Lazy loading can be added in a future iteration.

---

## Implementation Summary

### Files Added

| File | Purpose |
|---|---|
| `chorais/execution/hub.py` | `RuntimeRegistryHub` immutable facade |
| `chorais/memory/adapter.py` | `MemoryAdapter` ABC + error types |
| `chorais/memory/registry.py` | `MemoryRegistry` + `MemoryCapabilities` |
| `chorais/safety/adapter.py` | `SafetyAdapter` ABC + error types |
| `chorais/safety/registry.py` | `SafetyRegistry` + `SafetyCapabilities` |
| `chorais/execution/compat/__init__.py` | Compat shim package |
| `chorais/execution/compat/provider_registry_shim.py` | Shim + `coerce_runtime_registry_hub()` |
| `chorais/execution/discovery.py` | `RegistryExtensionLoader` + `RuntimeRegistryHubBuilder` |
| `tests/unit/test_registry_hub_x4registries.py` | Hub + category registry tests |
| `tests/unit/test_provider_registry_compat_shim.py` | Shim + coerce tests |
| `tests/unit/test_registry_autodiscovery.py` | Builder + discovery tests |

### Files Modified

| File | Change |
|---|---|
| `chorais/providers/registry.py` | Added `list_providers()`, capability fallback from adapter metadata |
| `chorais/execution/__init__.py` | Added exports for hub, compat, discovery symbols |
| `chorais/runtime/provider_runtime.py` | Hub-first provider resolution; removed `get_backend()` fallback |
| `chorais/runtime/persona_executor.py` | Rewritten to use hub; injects hub into context |
| `chorais/runtime/execution_engine.py` | Coerces registry to hub at construction; injects hub into contexts |
| `chorais/runtime/cluster_executor.py` | Uses `_registry_payload_source` for persona/cluster payload routing |
| `chorais/runtime/context.py` | Added `registry_hub` field to `ProviderContext` and `ExecutionContext` |
| `chorais/memory/runtime.py` | Hub-backed memory backend optional dispatch |
| `chorais/safety/runtime.py` | Hub-backed safety pipeline optional dispatch |

### Test Coverage

All X.4.REGISTRIES sub-tickets validated by 198 passing unit tests across 10 test modules.

---

## Future Work

1. **Remove `chorais/execution/compat/`** once all direct consumers of the legacy
   `ProviderRegistry` ABC have been migrated.
2. **Resolve cluster routing coupling** — introduce a dedicated `PersonaRouter` that holds
   persona/cluster payload lookup without coupling to the provider adapter registry.
3. **Lazy entry point loading** — load entry points on first access rather than eagerly
   at `discover()` time.
4. **Category extension protocol** — codify how a new category (e.g. `tools`, `storage`)
   introduces a registry, adapter ABC, and hub field without modifying
   `RuntimeRegistryHub` directly (open/closed extension).
5. **Health-check surface** — expose `hub.health()` that calls a lightweight
   `adapter.ping()` on all registered adapters to support readiness probes.

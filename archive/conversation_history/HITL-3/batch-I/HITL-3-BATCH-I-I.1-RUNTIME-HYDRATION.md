# HITL-3 Batch I — Phase I.1: Runtime Hydration Layer

**Session:** `HITL-3-BATCH-I-RUNTIME-HYDRATION`
**Phase:** I.1 — Runtime Hydration Layer
**Date:** 2026-09-18
**Status:** 🟢 DESIGN COMPLETE — READY FOR IMPLEMENTATION
**Transformation:** `ScenaEffectiveIR → RuntimeScena`

---

## 1. RuntimeScena Type Definition

`RuntimeScena` is the fully hydrated, runtime-ready representation of a scena. It is the
first structure in the Batch I pipeline that is directly executable by the runtime. It is
immutable after construction and carries provenance forward from the H-series.

### 1.1 Identity

| Field | Source | Notes |
|---|---|---|
| `scena_name` | `ScenaEffectiveIR.name` | Canonical scena name |
| `scena_version` | `ScenaEffectiveIR.version` | Canonical scena version |
| `extends` | `ScenaEffectiveIR.extends` | Carried from EffectiveIR |
| `parent_chain` | `ScenaEffectiveIR.merge_report.parent_chain` | Carried from EffectiveIR |

### 1.2 Runtime Provider Instances

- **Hydrated provider objects** (not IR descriptors) — concrete runtime provider instances.
- **Resolved configuration** — provider config resolved from `providers.values`.
- **Resolved credentials** (if applicable) — credential resolution is environment-aware but
  deterministic; never logged in plaintext.
- **Deterministic provider ordering** — providers ordered by canonical key.

### 1.3 Runtime Persona Context

- **Persona binding** resolved from `ScenaEffectiveIR.uses` (`DependencyIR`).
- **Persona inheritance chain** (if applicable) — carried from EffectiveIR origins.
- **Persona runtime context object** — a `PersonaRuntimeContext`-compatible runtime object.

### 1.4 Runtime Safety Guards

- **Hydrated safety guard objects** — safety blocks resolved into runtime guards.
- **Resolved safety posture** — posture resolved from `safety.values` and governance.
- **Runtime safety enforcement hooks** — hooks invoked at runtime (fully wired in I.3).

### 1.5 Runtime Resource Handles

- **Hydrated resource objects** (vector DB, file stores, etc.) — concrete runtime handles.
- **Deterministic resource ordering** — resources ordered by canonical key.

### 1.6 Runtime Transition Graph

- **Fully resolved transitions** — `StageIR.transitions` → runtime control flow.
- **Deterministic stage ordering** — stages ordered by `source_order`, then canonical key.
- **Runtime control-flow graph** — entry stage + stage map + transition graph.

### 1.7 Provenance & Diagnostics

- **`origins`** — carried from `ScenaEffectiveIR.origins`.
- **`conflicts`** — carried from `ScenaEffectiveIR.conflicts`.
- **`inheritance_traces`** — carried from `ScenaEffectiveIR.inheritance_traces`.
- **`hydration_logs`** — new; produced by this phase.

### 1.8 Proposed Dataclass Shape

```python
@dataclass(frozen=True, slots=True)
class RuntimeScena:
    # Identity
    scena_name: str
    scena_version: str
    extends: str | None
    parent_chain: tuple[str, ...]

    # Runtime provider instances
    providers: Mapping[str, RuntimeProviderInstance]   # deterministic ordering
    provider_config: Mapping[str, Any]

    # Runtime persona context
    persona: RuntimePersonaContext | None
    persona_inheritance_chain: tuple[str, ...]

    # Runtime safety guards
    safety_guards: tuple[RuntimeSafetyGuard, ...]
    safety_posture: str

    # Runtime resource handles
    resources: Mapping[str, RuntimeResourceHandle]     # deterministic ordering

    # Runtime transition graph
    entry_stage: str
    stages: Mapping[str, RuntimeStage]
    transition_graph: Mapping[str, tuple[RuntimeTransition, ...]]

    # Provenance & diagnostics
    origins: Mapping[str, str]
    conflicts: tuple[dict[str, Any], ...]
    inheritance_traces: tuple[dict[str, Any], ...]
    hydration_logs: tuple[HydrationLogEntry, ...]
```

---

## 2. Runtime Hydration Pipeline

```text
ScenaEffectiveIR
    ↓
ProviderHydration
    ↓
PersonaHydration
    ↓
SafetyHydration
    ↓
ResourceHydration
    ↓
TransitionHydration
    ↓
RuntimeScena
```

Each hydration step must:

- be **deterministic**,
- **preserve provenance**,
- produce **hydration logs**,
- **validate runtime availability**,
- produce **structured hydration errors** when necessary.

### 2.1 ProviderHydration

- Resolve provider types from `providers.values`.
- Instantiate runtime provider objects.
- Resolve configuration and (where applicable) credentials.
- Validate provider availability.
- Order providers deterministically.
- Emit `provider_hydration_log`.

### 2.2 PersonaHydration

- Resolve the persona binding from `uses` (`DependencyIR`).
- Resolve the persona inheritance chain (from origins).
- Instantiate the persona runtime context.
- Validate persona availability.
- Emit `persona_hydration_log`.

### 2.3 SafetyHydration

- Resolve safety posture from `safety.values` and governance.
- Instantiate safety guard objects.
- Validate safety guard compatibility.
- Emit `safety_hydration_log`.

### 2.4 ResourceHydration

- Resolve resource descriptors from `resources.categories`.
- Instantiate runtime resource handles.
- Order resources deterministically.
- Validate resource availability.
- Emit `resource_hydration_log`.

### 2.5 TransitionHydration

- Resolve the stage graph from `stages` and `entry_stage`.
- Validate reachability.
- Build the runtime control-flow graph.
- Emit `transition_hydration_log`.

---

## 3. Hydration Process / Sequence Sketch (MANDATORY)

```text
HydrationSequence:
1. Load ScenaEffectiveIR
2. Initialize RuntimeScena shell
3. Hydrate Providers
   3.1 Resolve provider types
   3.2 Instantiate provider runtime objects
   3.3 Validate provider availability
   3.4 Record provider hydration logs
4. Hydrate Persona
   4.1 Resolve persona binding
   4.2 Resolve persona inheritance chain
   4.3 Instantiate persona runtime context
   4.4 Record persona hydration logs
5. Hydrate Safety
   5.1 Resolve safety posture
   5.2 Instantiate safety guard objects
   5.3 Record safety hydration logs
6. Hydrate Resources
   6.1 Resolve resource descriptors
   6.2 Instantiate resource runtime handles
   6.3 Record resource hydration logs
7. Hydrate Transitions
   7.1 Resolve stage graph
   7.2 Validate reachability
   7.3 Build runtime control-flow graph
   7.4 Record transition hydration logs
8. Finalize RuntimeScena
   8.1 Attach provenance
   8.2 Attach conflicts
   8.3 Attach inheritance traces
   8.4 Attach hydration logs
```

---

## 4. Determinism Requirements

Hydration must be deterministic end-to-end:

- **Deterministic provider ordering** — providers ordered by canonical key.
- **Deterministic persona resolution** — persona binding resolves in a stable order.
- **Deterministic safety/resource ordering** — safety guards and resources ordered by
  canonical key.
- **Deterministic transition graph ordering** — stages ordered by `source_order`, then
  canonical key; transitions ordered by `source_order`, then target.
- **Deterministic hydration logs** — logs emitted in a stable, ordered sequence.
- **Deterministic JSON/YAML output** — canonical serialization (sorted keys, stable
  separators).

These rules preserve the H-series round-trip determinism (61/61 sanity) at runtime.

---

## 5. Runtime Validation Hooks (Preliminary)

Preliminary validation hooks are defined now and fully implemented in Phase I.3:

- **Provider availability validation** — every referenced provider resolves to an
  available runtime provider instance.
- **Persona availability validation** — every persona binding resolves to an available
  runtime persona context.
- **Safety guard compatibility validation** — safety blocks are compatible with the
  resolved runtime posture.
- **Resource availability validation** — every referenced resource resolves to an
  available runtime resource handle.
- **Transition reachability validation** — every transition target is reachable within
  the runtime control-flow graph.

Each hook is invoked at the end of its corresponding hydration step and records a
structured hydration error on failure.

---

## 6. Hydration Logs

Hydration logs are structured, deterministic, and ordered. Each log entry includes:

- **timestamp** — deterministic (logical or injected fixed timestamp).
- **hydration step** — which step produced the entry.
- **resolved object** — the object that was resolved.
- **provenance** — origin reference for the resolved object.
- **deterministic ordering index** — stable index within the step.

### Log Types

- `provider_hydration_log`
- `persona_hydration_log`
- `safety_hydration_log`
- `resource_hydration_log`
- `transition_hydration_log`

### Proposed Log Entry Shape

```python
@dataclass(frozen=True, slots=True)
class HydrationLogEntry:
    timestamp: str
    step: str            # e.g. "provider", "persona", "safety", "resource", "transition"
    resolved_object: str
    provenance: str
    ordering_index: int
```

---

## 7. Assembly Hydration (Deviation Handling)

### Recorded Batch H Deviation

- Assembly inheritance is **declared** but **unresolved**.
- **No `AssemblyMerger` exists.**
- Assembly inheritance is **preserved** but **not merged**.

### How Phase I.1 Handles Assemblies

- **Hydrate assemblies as-is.**
- **Do not attempt assembly inheritance resolution.**
- Record this constraint in the I.1 document and in the Batch I session log.
- Assembly inheritance resolution is **deferred to Batch J or K**.

---

## 8. Output Requirements

Phase I.1 produces:

- ✅ `RuntimeScena` type definition.
- ✅ Full hydration pipeline.
- ✅ Full hydration sequence sketch.
- ✅ Determinism rules.
- ✅ Hydration logs specification.
- ✅ Preliminary validation hooks.
- ✅ Assembly hydration constraints.

All outputs are recorded in this document:

- **`HITL-3-BATCH-I-I.1-RUNTIME-HYDRATION.md`**

---

*Prepared by: Governance Compiler (GC), HITL-3 mega-tranche.*
*Next action: Implement Phase I.1 (RuntimeScena type + hydration pipeline) in code.*

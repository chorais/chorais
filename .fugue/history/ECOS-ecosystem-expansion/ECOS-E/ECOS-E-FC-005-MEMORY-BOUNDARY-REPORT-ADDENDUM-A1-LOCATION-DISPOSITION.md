# ECOS-E-FC-005 — Boundary Report Addendum A1

**Addendum to:** ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT.md
**Subject:** Location-Disposition & Import-Topology Verification (MEM-5 strengthening)
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only
**Recorded:** 2026-11-05 (post-restoration of the memory package to its
canonical location — see session log §48)

---

## A1.1 — Verified Import Topology

The two memory families are **import-isolated at the package level**. This
was verified by direct inspection after the transient displacement of the
`chorais/memory` package (session log §48); all paths below reflect the
restored, canonical layout.

### Forward direction (runtime → memory) — the only behavioural coupling

| Runtime file | Imports from `chorais.memory` |
|---|---|
| `chorais/runtime/persona_executor.py` (L29) | `memory_retrieve`, `memory_writeback` |
| `chorais/runtime/scena_invocation.py` (L10–14) | `MemoryRuntime`, `MemoryEntry`, `MemoryRetrievalConfig`, `MemoryWriteConfig`, `memory_retrieve`, `memory_writeback` |

### Reverse direction (memory → runtime) — leaf-level error types only

| Memory file | Imports into runtime/execution |
|---|---|
| `chorais/memory/backends/faiss_vector_memory.py` (L12) | `chorais.runtime.errors.TypedVectorIndexError` |
| `chorais/memory/memory_runtime.py` (L63) | `chorais.runtime.errors` (exception types) |
| `chorais/memory/adapter.py` (L25) | `chorais.execution.registry_errors.MemoryRegistryError` |

These are shared **exception definitions** — no protocols, no execution
machinery, no behavioural coupling. The dependency arrow effectively
points one way: **runtime → memory, never memory → runtime behaviour.**

### Family A is fully self-contained

- `chorais/runtime/memory_adapter.py` imports only from its own package
  (`.memory_governance`, `.runtime_classes`).
- It defines its **own local protocols** (`MemoryBackendProtocol`,
  `MemoryAdapterProtocol`) and its **own backend** (`InMemoryBackend`) —
  zero imports from `chorais.memory`.
- The Chord bootstrap wires it independently
  (`chord/bootstrap/run_chord.py` L666–674:
  `InMemoryBackend → DefaultMemoryAdapter → DefaultStageExecutor`).

### Determination

**The location disposition is real and correct at the package level: two
families, two packages, one-way dependency, separate protocol definitions,
separate backends.** The Boundary Report's "two-step gradient" finding is
mirrored in the tree: `chorais/runtime/` (execution memory) and
`chorais/memory/` (provider memory) are ostensibly — and import-wise
actually — separate.

## A1.2 — Three Wrinkles the Location Does Not Show

1. **The bridge lives on the wrong side of its own boundary.**
   `memory_writeback` / `memory_retrieve` sit in the provider package
   (`chorais/memory/runtime.py`) but receive `ExecutionContext` as a
   parameter — the location says "provider layer", the signature says
   "runtime bridge". This is precisely where the F-8A-1 drift
   concentrated; boundary-crossing code housed inside one family's package
   drifted toward that family's assumptions.
2. **The legacy ABC sits in the provider package.** `chorais/memory/
   adapter.py`'s `MemoryAdapter` (context-carrying) is the contract
   Family B's `memory_writeback` was written against — another
   Family-A-flavoured concept in Family B's directory.
3. **Naming collision across the boundary** (FC-005 R-6 in evidence):
   "MemoryAdapter" and "MemoryBackend" names exist in **both** packages
   meaning different things —
   `runtime/memory_adapter.py::DefaultMemoryAdapter` (scope-keyed,
   governed) vs `memory/adapter.py::MemoryAdapter` (legacy ABC); and
   `memory/backend.py::MemoryBackend` vs
   `runtime/memory_adapter.py::MemoryBackendProtocol` / `InMemoryBackend`.
   Navigating by name alone conflates the families — the F-8A-1 root
   cause in miniature.

**Corollary for the layered-and-bridged target:** if adopted, the bridge
should eventually live **on the boundary** (a location neither family
owns), not inside either package. The three wrinkles define exactly where
and why.

## A1.3 — Relationship Diagram

The diagram maps both families, their Chord-declared entry surfaces, the
actors, their actions, and the classification of each component as core
internal runtime vs user-authored declaration surface.

```mermaid
flowchart TD
    subgraph DECL["CHORD-DECLARED SURFACES — authored by users, consumed by runtime"]
        BIND["Stage memory bindings<br/>scope + operation<br/>memory_read / write / search / delete"]
        SCOPES["capability_profile.memory_scopes<br/>+ governanceMetadata scope policy"]
        DECLS["memory_declarations<br/>provider + config (FC-003B)"]
        RULES["persona memory rules<br/>MemoryRuleSet:<br/>enabled / writeback / mode / max_entries"]
    end

    subgraph FA["FAMILY A — EXECUTION MEMORY (core internal runtime)"]
        BOOT["Chord bootstrap<br/>run_chord.py wiring"]
        DSE["DefaultStageExecutor<br/>_invoke_memory_adapter"]
        DGA["DefaultMemoryGovernanceEnforcer<br/>validate_request:<br/>scope allow/deny, retention, rate limits"]
        DMA["DefaultMemoryAdapter"]
        IMB["InMemoryBackend<br/>scopes: short_term / long_term /<br/>persona / session<br/>(process-global, dies with process)"]
        PRED["DefaultPredicateEvaluator"]
    end

    subgraph FB["FAMILY B — PROVIDER MEMORY (core internal runtime, declaration-configured)"]
        PERSONA["PersonaExecutor._write_memory<br/>MemoryInvocationEngine.write_from_node"]
        RET["PersonaExecutor._retrieve_memory<br/>MemoryInvocationEngine.read_for_node"]
        MW["memory_writeback"]
        MR["memory_retrieve"]
        BUF["ExecutionContext.memory_state<br/>entries buffer<br/>(execution-private, dies with execution)"]
        REG["Registry hub + FC-003B<br/>admission → hydration"]
        MB["MemoryBackend<br/>SQLite / Redis / Qdrant<br/>(substrate-persistent)"]
        ENTRY["MemoryEntry<br/>id / text / source / timestamp / metadata"]
    end

    IDENT["ExecutionContext identities<br/>request_id (execution-unique)<br/>correlation_id (replay-deterministic)"]

    %% declared → family A
    BIND -->|"declares scope<br/>per operation"| DSE
    SCOPES -->|"binds scopes<br/>(_bind_memory_scopes)"| DMA
    SCOPES -->|"governs per scope"| DGA

    %% family A internals
    BOOT -->|"constructs"| IMB
    BOOT -->|"constructs"| DMA
    DSE -->|"invoke adapter<br/>read / write / search / delete"| DMA
    DMA -->|"validate before op"| DGA
    DMA -->|"scope-keyed ops<br/>(strict isolation)"| IMB
    PRED -->|"predicate reads"| DMA

    %% declared → family B
    DECLS -->|"declaration + hydrated config"| REG
    RULES -->|"gate writeback"| MW
    RULES -->|"gate retrieval"| MR

    %% family B internals
    PERSONA -->|"calls"| MW
    RET -->|"calls"| MR
    REG -->|"resolve backend"| MB
    MW -->|"✅ append entry dict"| BUF
    MR -->|"✅ merge + trim<br/>(transient — never committed<br/>back into buffer)"| BUF
    MR -->|"✅ retrieve(query, config)"| MB
    MW -->|"❌ BROKEN bridge hop<br/>F-8A-1 TypeError (entry, context)<br/>+ payload shape: dict ≠ MemoryEntry"| MB
    MB --- ENTRY

    %% identity fact
    IDENT -.->|"identity available but<br/>NEVER carried into<br/>Family A scopes or<br/>MemoryEntry records"| IMB
    IDENT -.-> ENTRY
```

**Reading the diagram:**

- **Top subgraph** — the only user-authored surfaces (Chord/persona
  declarations). Everything below is internal runtime consuming them.
- **Family A subgraph** — core internal runtime; users declare scopes and
  governance policy, never call components directly. Data dies with the
  process.
- **Family B subgraph** — core internal runtime, declaration-configured;
  substrate chosen by `memory_declarations`. Data persists.
- **Cross-family facts encoded:** the only attempted bridge hop is the ❌
  `memory_writeback → MemoryBackend` edge (F-8A-1 + shape divergence); the
  retrieval merge is transient; and both dotted identity edges show
  execution identity available in the runtime but never carried into
  either family's stored records (INV-005-1).

## Acceptance Matrix Impact

| ID | Change |
|---|---|
| MEM-5 | Strengthened — boundary now documented at three levels: behavioural (Boundary Report), ownership (Ownership Report), and **location/import topology** (this addendum) |

**Contract state unchanged:** no implementation authority exercised; closure
and disposition remain authority acts awaiting the Authority.

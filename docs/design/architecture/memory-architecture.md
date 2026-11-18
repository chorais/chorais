# Memory Architecture

Status: Active design — ratified through the ECOS-E memory programme
Purpose: How memory works in Chorais — its layers, ownership, spaces, identity, and lifecycle — for users and contributors

## The one-paragraph version

Chorais has **one memory concept implemented as three architectural
surfaces**: private **Execution Memory** inside the runtime, a first-class
**Memory Boundary** that owns everything crossing between them, and shared,
context-free **Provider Memory** backed by pluggable providers (SQLite,
Redis, Qdrant, in-memory, Faiss). This model is ratified in the Memory
Governance Set (ADR-0107…0113) and was independently validated by the
ECOS-E:8EA boundary ownership audit.

## The three surfaces

### 1. Execution Memory — private (ADR-0108)

Execution Memory is the runtime's working memory. It exists for the lifetime
of an execution and is never shared:

- **Scopes**, not spaces: `short_term`, `long_term`, `persona`, `session`.
- **Governance-first**: every operation is validated by the memory
  governance enforcer (scope allow/deny, retention flags) before it runs.
- **Private by principle** (CM-1, the Execution Isolation Principle): one
  execution never reads, mounts, or mutates another execution's memory.
  The only authorised cross-execution paths are: persist → Provider Memory
  → retrieve; export → snapshot/file → import; and log → observation
  surface.
- Persistent execution facilities (snapshots, recovery, hibernation,
  restoration) are **Execution Memory facilities** that persist *through*
  Provider Memory — they never *become* Provider Memory (ADR-0113,
  Principle 2).

### 2. Memory Boundary — first-class (ADR-0110)

The Memory Boundary is not implementation glue. It is an architectural
surface in its own right and owns everything that crosses between the two
families:

| Responsibility | What it means |
|---|---|
| Promotion | Moving execution-scoped memory into shareable provider memory |
| Persistence orchestration | Execution requests; the boundary orchestrates; providers store |
| Restoration | Providers supply records; the boundary restores; execution consumes |
| Translation | `MemoryEntry` is canonical in both directions — no other shapes cross |
| Identity carriage | `chorais.request_id` (execution-unique) and `chorais.correlation_id` (replay-deterministic) are stamped onto persisted records (ADR-0111) |
| Replay support | Replay = deterministic reconstruction **by selection** — never private-state resume (ADR-0113, Principle 3) |
| Lifecycle semantics | Retention meaning, expiration meaning, deletion meaning, deletion-fact provenance (ADR-0113) |
| Attribution | Who wrote what, when, from where |

The governing rule: **execution-aware in, context-free out.** The boundary
understands executions; providers never do.

### 3. Provider Memory — shared, context-free (ADR-0109)

Provider Memory is the authorised sharing surface between executions. It is:

- **Registry-managed**: providers are declared (`memory_declarations`),
  admitted, hydrated, and selected by the registry — never by executions
  directly.
- **Context-free**: providers consume `MemoryEntry` + provider configuration
  only. No `ExecutionContext`, no runtime handles, no execution awareness —
  verified across every provider implementation by the E:8EA audit.
- **Space-structured** (see below).

## Memory spaces (ADR-0112)

Spaces exist **only within Provider Memory**. Execution Memory contains
scopes, not spaces (PF-MEM-002). The ratified hierarchy:

```
Global Space (S-5)
      ↓
Shared Lane (S-4)
      ↓
Assembly Space (S-3)
      ↓
Scena Space (S-2)
      ↓
Persona Space (S-1)
```

Key topology rules users should know:

- **Singular ownership**: every space has exactly one owner. Ownership is
  never shared, transferred at runtime, or inherited — but read/write/observe
  *access* can be granted by the owner.
- **Declared visibility, default deny**: `owner-private`, `granted`,
  `member-scoped`, `global-read`. A space may be referenced without being
  visible; reference ≠ visibility.
- **Explicit sharing**: all sharing is owner-declared and grant-based. The
  historical implicit behaviour is classified as *disclosed co-tenancy*, not
  the target model.
- **Declared composition, one level**: spaces contain records, not spaces.
  Composition is a declared *view* over spaces — compose, never conflate.
- **Three-layer namespaces**: substrate partition (L-1) → memory space
  (L-2) → execution scope (L-3).
- **Global memory is valid but never ambient**: S-5 exists only through
  explicit declaration, attribution, governance, and write restriction.

## Lifecycle (ADR-0113)

The canonical record lifecycle states are **Ephemeral → Persistent →
Archived → Deleted**. `Hibernated` is an Execution Memory facility state,
not a provider record state. `Recovered`, `Restored`, `Promoted`, and
`Reclaimed` are transitions, not states.

Three distinctions users should carry:

1. **Revocation ≠ Deletion ≠ Expiration** — revocation withdraws access,
   deletion destroys the record, expiration is policy maturation.
2. **Deletion-fact provenance** — deleted content stays deleted, but the
   fact of deletion (that it happened, who, when) survives.
3. **Policy vs mechanics** — the boundary decides *what* retention,
   recovery, and deletion *mean*; providers execute *how* (TTL, purge,
   archival storage, physical deletion).

Retention is **owner-declared**: write permission never implies retention
authority.

## What users declare (the chord-declared surfaces)

Everything a user authors lives on the declared side; the runtime consumes
it:

- **Stage memory bindings** — which scope each stage operation
  (`memory_read` / `write` / `search` / `delete`) targets.
- **`capability_profile.memory_scopes`** — which scopes a capability binds,
  plus governance metadata scope policy.
- **`memory_declarations`** — which provider to use and its configuration
  (FC-003B admission/hydration).
- **Persona memory rules** (`MemoryRuleSet`) — `enabled` / `writeback` /
  `mode` / `max_entries`, gating writeback and retrieval.

## Before and after: the implementation story

The ratified model is the **target**. The diagrams below show where the
code is today versus where the ratified architecture takes it (roadmap
phases P0–P5 from the ECOS-E:8E implementation tranche; implementation work
is governed by successor commissions).

### BEFORE — current code (as audited by ECOS-E:8EA)

The two memory families exist as distinct code surfaces
(`chorais/runtime/` vs `chorais/memory/`) and the provider membrane is
already context-free — but no boundary component exists yet. Execution-side
code reaches providers through seven ad-hoc crossing paths; promotion,
restoration, replay selection, identity carriage, and lifecycle semantics
are absent; translation is fragmented; deletion is a silent no-op on
providers without delete support.

```mermaid
flowchart TD
    subgraph DECL["CHORD-DECLARED — user-authored, consumed by runtime"]
        BIND["Stage memory bindings<br/>scope + operation"]
        SCOPES["capability_profile.memory_scopes<br/>+ governanceMetadata"]
        DECLS["memory_declarations<br/>provider + config (FC-003B)"]
        RULES["persona MemoryRuleSet<br/>enabled / writeback / mode / max_entries"]
    end

    subgraph FA["FAMILY A — EXECUTION MEMORY · chorais/runtime (private, run-local)"]
        CTX["ExecutionContext<br/>request_id · memory_state buffer<br/>⚠ no correlation_id here"]
        PRC["PersonaRuntimeContext<br/>correlation_id (replay-deterministic)"]
        BOOT["run_chord.py wiring"]
        DSE["DefaultStageExecutor<br/>_invoke_memory_adapter"]
        DGA["DefaultMemoryGovernanceEnforcer<br/>scope allow/deny · retention flag"]
        DMA["DefaultMemoryAdapter"]
        IMB["InMemoryBackend (Family A)<br/>scopes: short_term / long_term /<br/>persona / session — run-local"]
        PRED["DefaultPredicateEvaluator"]
    end

    subgraph MID["THE SEVEN CROSSING PATHS — no boundary exists (E:8EA)"]
        X1["① bootstrap → adapter → backend"]
        X2["② stage executor → adapter → backend"]
        X3["③ persona legacy hooks →<br/>memory_writeback / memory_retrieve"]
        X4["④ scena legacy-hook branches"]
        X5["⑤ MemoryInvocationEngine →<br/>MemoryRuntime → pipelines"]
        X6["⑥ execution MemoryRuntime →<br/>pipelines + direct backend.score"]
        X7["⑦ JSON surfaces → duck-typed<br/>delete_json (silent no-op)"]
        DEF["F-8A-1: backend.write(entry, context)<br/>INV-8EA-1: backend.retrieve(query, context)<br/>4 of 7 paths BYPASS the pipelines<br/>translation: 4 sites, 3 shapes"]
    end

    subgraph FB["FAMILY B — PROVIDER MEMORY · chorais/memory (context-free ✓)"]
        MIE["MemoryInvocationEngine"]
        MRT["MemoryRuntime<br/>write/read/search JSON surfaces"]
        PIPES["MemoryWritePipeline /<br/>MemoryRetrievalPipeline<br/>⚠ bypassed by ①–④"]
        REG["Registry hub (FC-003B)<br/>admission → hydration"]
        PROTO["MemoryBackend protocol<br/>embed · retrieve · score · write ·<br/>capabilities — NO delete/search"]
        BK["SQLite · Redis · Qdrant ·<br/>InMemory · Faiss<br/>⚠ namespace filters ignored<br/>(Redis also discards query)<br/>⚠ SQLite delete leaves mirror row"]
        ENT["MemoryEntry<br/>id/text/source/timestamp/metadata<br/>⚠ no identity ever persisted"]
    end

    BIND -->|"declares scope"| DSE
    SCOPES -->|"binds scopes"| DMA
    SCOPES -->|"governs"| DGA
    DECLS -->|"declaration + config"| REG
    RULES -->|"gates writeback/retrieval"| X3

    BOOT -->|"constructs"| DMA
    BOOT -->|"constructs"| IMB
    DSE -->|"invoke adapter"| DMA
    DMA -->|"validate first"| DGA
    DMA -->|"scope-keyed"| IMB
    PRED -->|"predicate reads"| DMA
    CTX --- PRC

    X1 --- DMA
    X2 --- DSE
    X3 --- CTX
    X4 --- MIE
    X5 --- MIE
    X6 --- MRT
    X7 --- MRT
    X3 -->|"❌ TypeError both branches"| BK
    X5 --> PIPES
    X6 --> PIPES
    MRT -->|"delete_json probe"| PROTO
    REG -->|"resolve backend"| BK
    PIPES --> PROTO
    PROTO --- BK
    BK --- ENT
    CTX -.->|"request_id available but<br/>NEVER persisted"| ENT
    PRC -.->|"correlation_id available but<br/>NEVER persisted"| ENT
    X7 -.->|"silent deleted=False"| ENT
```

### AFTER — ratified target (ADR-0107…0113)

```mermaid
flowchart TD
    subgraph DECL["CHORD-DECLARED — user-authored (unchanged surfaces)"]
        BIND["Stage memory bindings"]
        SCOPES["capability_profile.memory_scopes"]
        DECLS["memory_declarations"]
        RULES["persona MemoryRuleSet"]
        SHARE["Sharing grants + composition views<br/>(explicit, owner-declared — ADR-0112)"]
    end

    subgraph FA["EXECUTION MEMORY — private · runtime-owned (ADR-0108)"]
        EM["ExecutionMemoryAdapter<br/>canonical contract"]
        GOV["Governance-first gate<br/>scopes: short_term / long_term /<br/>persona / session"]
        SNAP["PersistentExecutionMemory facilities<br/>snapshots · recovery · hibernation ·<br/>restoration (ADR-0113 P2)"]
        CTX["ExecutionContext + PersonaRuntimeContext<br/>request_id · correlation_id"]
    end

    subgraph MB["MEMORY BOUNDARY — first-class · owns semantics (ADR-0110/0113)<br/>chorais/memory_boundary.py"]
        PROM["Promotion"]
        PERS["Persistence orchestration"]
        REST["Restoration"]
        TR["Translation<br/>MemoryEntry canonical in/out"]
        IDE["Identity carriage<br/>chorais.request_id +<br/>chorais.correlation_id (ADR-0111)"]
        RPL["Replay selection<br/>deterministic reconstruction<br/>by selection"]
        LIFE["Lifecycle semantics<br/>retention meaning · deletion meaning ·<br/>deletion-fact provenance"]
        ATT["Attribution"]
    end

    subgraph FB["PROVIDER MEMORY — shared · context-free (ADR-0109)"]
        PMA["ProviderMemoryAdapter<br/>canonical contract"]
        PROTO["Protocol + capability flags<br/>delete · supports_delete<br/>(subject to authority review)"]
        SPACES["Memory spaces L-1/L-2/L-3<br/>S-1 Persona · S-2 Scena · S-3 Assembly ·<br/>S-4 Shared Lane · S-5 Global<br/>(compose, never conflate)"]
        REG["Registry<br/>capability negotiation (E:9)"]
        BK["SQLite · Redis · Qdrant · InMemory · Faiss<br/>namespace-enforced · TTL mechanics ·<br/>deletion ledger"]
    end

    BIND -->|"declares scope per op"| EM
    SCOPES -->|"binds + governs"| GOV
    SHARE -->|"grants resolved at boundary"| MB
    DECLS -->|"provider config"| REG
    RULES -->|"persona policy"| EM

    CTX --- EM
    EM -->|"every op gated"| GOV
    SNAP -.->|"persists THROUGH<br/>provider, never AS provider"| MB

    EM -->|"request persist / restore / replay"| MB
    DSE2["Stage executors · persona · scena<br/>consume via adapter only"] --> EM

    PROM --> PERS
    TR --> PERS
    IDE -->|"stamps both identities"| PERS
    ATT -->|"attribution"| PERS
    LIFE -->|"semantics decided here"| PERS
    REST -->|"governance re-validated on restore"| EM
    RPL -->|"replay-deterministic selection"| REST

    PERS -->|"provider payload"| PMA
    PMA --> PROTO
    REG -->|"resolve + negotiate"| PMA
    PROTO --> SPACES
    SPACES --> BK
```

### Delta summary

| Concern | Before (today) | After (ratified target) |
|---|---|---|
| Boundary | Doesn't exist; 7 ad-hoc crossings | First-class surface; all crossings collapse onto `promote()`/`restore()` |
| Identity | Available on two carriers, never persisted | Stamped at boundary (`chorais.request_id`/`chorais.correlation_id`) |
| Translation | 4 sites, 3 shapes, live TypeErrors | Boundary-owned; `MemoryEntry` canonical in/out |
| F-8A-1 defect family | 2 live defects (write + retrieve) | Repaired through the boundary; protocol not widened |
| Delete | Silent no-op; SQLite mirror survives deletion | Capability-flagged; four-fact deletion ledger |
| Lifecycle | Hints validated then inert | Semantics at boundary; mechanics (TTL/purge) at providers |
| Sharing | Implicit co-tenancy | Explicit, owner-declared grants resolved at the boundary |
| Replay | Execution-determinism only, memory-blind | Deterministic reconstruction by selection at the boundary |

## Governance references

The memory model is governed by the **Memory Governance Set** — all seven
ADRs are ACTIVE and normative:

| ADR | Title |
|---|---|
| [ADR-0107](../../adr/ADR-0107-memory-layer-separation.md) | Memory Layer Separation |
| [ADR-0108](../../adr/ADR-0108-execution-memory-contract.md) | Execution Memory Contract |
| [ADR-0109](../../adr/ADR-0109-provider-memory-contract.md) | Provider Memory Contract |
| [ADR-0110](../../adr/ADR-0110-memory-boundary-layer.md) | Memory Boundary Layer |
| [ADR-0111](../../adr/ADR-0111-identity-carriage-model.md) | Identity Carriage Model |
| [ADR-0112](../../adr/ADR-0112-memory-space-topology.md) | Memory Space Topology |
| [ADR-0113](../../adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md) | Memory Lifecycle, Persistence & Recovery Model |

Programme findings of record: PF-MEM-001 (the boundary is first-class),
PF-MEM-002 (spaces exist only in Provider Memory), PF-MEM-003 (semantics
are boundary-owned; mechanics are provider-owned), PF-MEM-004 (deletion is
a first-class operation but not yet a first-class provider capability).
Full evidence: `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/`
(ECOS-E:8A…8E and ECOS-E:8EA records, including the E:8EA boundary
ownership audit and its diagram annex).

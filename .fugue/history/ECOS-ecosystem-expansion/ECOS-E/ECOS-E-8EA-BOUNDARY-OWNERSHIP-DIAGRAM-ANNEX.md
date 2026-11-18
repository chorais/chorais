# ECOS-E:8EA — Boundary Ownership Diagram Annex

Work Unit: ECOS-E:8EA
Status: Executed — awaiting authority disposition
Supplements: `ECOS-E-8EA-BOUNDARY-CONFORMANCE-REPORT.md` (visual annex; recorded
as a separate file to avoid retroactive edit of a completed deliverable)

## Purpose

Visualise the before and after states of the memory implementation against
the audit findings: major components of both memory families and subsystems,
the actors, their responsibilities, and ownership of the ADR-0110 boundary
responsibilities.

Legend: nodes in `CHORD-DECLARED` subgraphs are user-authored surfaces;
everything else is core internal runtime. Numbered edges in the *before*
diagram are the seven audited crossing paths (Responsibility Mapping
Report §2). The *after* diagram is the ratified target (ADR-0107…0113 +
roadmap P0–P5) — design, not current code.

## BEFORE — current code (as audited by E:8EA)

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

    %% declared surfaces
    BIND -->|"declares scope"| DSE
    SCOPES -->|"binds scopes"| DMA
    SCOPES -->|"governs"| DGA
    DECLS -->|"declaration + config"| REG
    RULES -->|"gates writeback/retrieval"| X3

    %% family A internals
    BOOT -->|"constructs"| DMA
    BOOT -->|"constructs"| IMB
    DSE -->|"invoke adapter"| DMA
    DMA -->|"validate first"| DGA
    DMA -->|"scope-keyed"| IMB
    PRED -->|"predicate reads"| DMA
    CTX --- PRC

    %% the seven crossing paths (execution reaches providers DIRECTLY)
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

## AFTER — ratified target (ADR-0107…0113, roadmap P0–P5)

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

    %% declared → execution
    BIND -->|"declares scope per op"| EM
    SCOPES -->|"binds + governs"| GOV
    SHARE -->|"grants resolved at boundary"| MB
    DECLS -->|"provider config"| REG
    RULES -->|"persona policy"| EM

    %% execution internals
    CTX --- EM
    EM -->|"every op gated"| GOV
    SNAP -.->|"persists THROUGH<br/>provider, never AS provider"| MB

    %% execution → boundary (the only way out)
    EM -->|"request persist / restore / replay"| MB
    DSE2["Stage executors · persona · scena<br/>consume via adapter only"] --> EM

    %% boundary responsibilities (internal)
    PROM --> PERS
    TR --> PERS
    IDE -->|"stamps both identities"| PERS
    ATT -->|"attribution"| PERS
    LIFE -->|"semantics decided here"| PERS
    REST -->|"governance re-validated on restore"| EM
    RPL -->|"replay-deterministic selection"| REST

    %% boundary → provider (context-free out)
    PERS -->|"provider payload"| PMA
    PMA --> PROTO
    REG -->|"resolve + negotiate"| PMA
    PROTO --> SPACES
    SPACES --> BK
```

## Before → after delta summary

| Concern | Before | After |
|---|---|---|
| Boundary | Doesn't exist; 7 ad-hoc crossings | First-class surface; all crossings collapse onto `promote()`/`restore()` |
| Identity | Available on two carriers, never persisted | Stamped at boundary (`chorais.request_id`/`chorais.correlation_id`) |
| Translation | 4 sites, 3 shapes, live TypeErrors | Boundary-owned; `MemoryEntry` canonical in/out |
| F-8A-1 family | 2 live defects (write + retrieve) | Repaired through boundary; protocol not widened |
| Delete | Silent no-op; SQLite mirror survives | Capability-flagged; four-fact deletion ledger |
| Lifecycle | Hints validated then inert | Semantics at boundary; mechanics (TTL/purge) at providers |
| Sharing | Implicit co-tenancy | Explicit, owner-declared grants resolved at the boundary |
| Replay | Execution-determinism only, memory-blind | Deterministic reconstruction by selection at the boundary |

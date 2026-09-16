# Phase 5B: Distributed Abyss Mesh — Updated Object Diagram

## Comprehensive Abyss Mesh Architecture

### 1. Complete Mesh-wide Resolution Architecture

```mermaid
flowchart TD

    %% CLIENT REQUEST
    subgraph Client["CLI Client Request"]
        CR["AbyssRef(exec_id, obj_id)"]
    end

    %% RESOLUTION LAYERS
    subgraph Resolution["Resolution Pipeline (6 Steps)"]
        S1["1️⃣ Check Local Abyss"]
        S2["2️⃣ Check Deterministic Cache"]
        S3["3️⃣ Mesh-wide Search (Sorted)"]
        S4["4️⃣ Governance Check"]
        S5["5️⃣ Integrity Verification"]
        S6["6️⃣ Return Object"]
    end

    %% VIRTUAL ABYSS LAYER
    subgraph VirtualLayer["Virtual Abyss Layer"]
        VA["VirtualAbyss"]
        DAC["DeterministicAbyssCache"]
        MeshSearch["Sorted Node Search"]
        Gov["Governance Enforcement"]
        Verify["Integrity Verification"]
    end

    %% LOCAL ABYSS
    subgraph LocalAbyss["Local Abyss (per Node)"]
        LA["AbyssStoreMock"]
        LAOps["CRUD: put/get/list/delete/exists"]
    end

    %% MESH NODES
    subgraph Mesh["Sutarti Mesh Network"]
        N1["Node_A (Local Abyss)"]
        N2["Node_B (Local Abyss)"]
        N3["Node_C (Local Abyss)"]
    end

    %% OBJECT KINDS
    subgraph ObjectKinds["Abyss Object Kinds (13 types)"]
        OK1["Binary, Text, JSON"]
        OK2["Embedding, Audio, Image, Video"]
        OK3["Trace, Log, Memory, Payload"]
        OK4["Diagram 🆕"]
    end

    %% CACHE MANAGEMENT
    subgraph CacheLayer["Governance-aware Caching"]
        CM1["✓ Same execution → cache locally"]
        CM2["✓ Remote objects → cache if allowed"]
        CM3["✓ Immutable → no invalidation"]
        CM4["✓ Locality → nodes accumulate"]
    end

    %% METADATA & GOVERNANCE
    subgraph Metadata["Object Metadata & Governance"]
        M1["Hash: SHA256(data)"]
        M2["Size: bytes"]
        M3["Created: ISO timestamp"]
        M4["Encryption: AES-256-GCM 🔐"]
        M5["Governance: access_control"]
        M6["Provenance: origin tracking"]
    end

    %% CONNECTIONS
    CR --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6

    S1 -.-> VA
    S2 -.-> DAC
    S3 -.-> MeshSearch
    S4 -.-> Gov
    S5 -.-> Verify

    VA --> LocalAbyss
    VA --> Mesh
    DAC --> CacheLayer

    MeshSearch --> N1
    MeshSearch --> N2
    MeshSearch --> N3

    N1 --> LA
    N2 --> LA
    N3 --> LA

    LA --> LAOps
    LAOps --> ObjectKinds

    ObjectKinds --> Metadata

    style S1 fill:#e1f5ff
    style S2 fill:#e1f5ff
    style S3 fill:#c8e6c9
    style S4 fill:#fff9c4
    style S5 fill:#ffe0b2
    style S6 fill:#f8bbd0
    style OK4 fill:#ffccbc
```

### 2. Deterministic Identity Rules

```mermaid
flowchart LR
    subgraph ID["Deterministic Identity Generation"]
        D1["Data bytes"]
        D2["SHA256(data)[0:32]"]
        D3["object_id"]
        
        E1["execution_id + object_id"]
        E2["SHA256(exec_id + obj_id)[0:32]"]
        E3["abyss_id"]
    end

    subgraph Props["Properties"]
        P1["✓ Deterministic: same input → same ID"]
        P2["✓ Stable: ID never changes"]
        P3["✓ No randomness: reproducible"]
        P4["✓ No timestamps: stable across runs"]
        P5["✓ Replay-safe: identical IDs on replay"]
    end

    D1 --> D2
    D2 --> D3

    E1 --> E2
    E2 --> E3

    D3 -.-> Props
    E3 -.-> Props

    style D2 fill:#c8e6c9
    style E2 fill:#c8e6c9
    style P1 fill:#c8e6c9
    style P2 fill:#c8e6c9
```

### 3. Resolution & Caching Flow

```mermaid
flowchart TD
    subgraph ReqFlow["Request Flow"]
        Req["AbyssRef Request"]
        L1["Step 1: Local?"]
        L2["Step 2: Cache?"]
        L3["Step 3: Mesh?"]
    end

    subgraph CacheFlow["Cache Decision"]
        C1["Governance check"]
        C2["Encryption allowed?"]
        C3["Persona permission?"]
        C4["Provider permission?"]
    end

    subgraph Result["Resolution Result"]
        R1["✓ Found + Governance OK"]
        R2["✓ Found + Cached"]
        R3["✗ Not Found"]
        R4["✗ Governance Denied"]
    end

    Req --> L1
    L1 -->|Found| R1
    L1 -->|Miss| L2
    
    L2 -->|Found| R2
    L2 -->|Miss| L3
    
    L3 -->|Found| C1
    L3 -->|Not Found| R3

    C1 --> C2
    C2 --> C3
    C3 --> C4
    C4 -->|Allowed| R1
    C4 -->|Denied| R4

    style R1 fill:#c8e6c9
    style R2 fill:#c8e6c9
    style R3 fill:#ffcdd2
    style R4 fill:#ffcdd2
```

### 4. Mesh-wide Object Locality

```mermaid
flowchart TD
    subgraph Locality["Natural Object Locality"]
        TN["Trace Nodes"]
        TR["Accumulate Traces"]
        
        LN["Lineage Nodes"]
        LR["Accumulate Lineage"]
        
        VN["Visualization Nodes"]
        VR["Accumulate Diagrams"]
        
        RN["Replay Nodes"]
        RR["Accumulate Replays"]
    end

    subgraph Benefit["Caching Benefit"]
        B1["✓ Reduced mesh traffic"]
        B2["✓ Faster resolution"]
        B3["✓ Natural hot-spot accumulation"]
        B4["✓ No explicit replication needed"]
    end

    TN --> TR
    LN --> LR
    VN --> VR
    RN --> RR

    TR -.-> B1
    LR -.-> B2
    VR -.-> B3
    RR -.-> B4

    style B1 fill:#e1bee7
    style B2 fill:#e1bee7
    style B3 fill:#e1bee7
    style B4 fill:#e1bee7
```

### 5. Object Kinds with Phase 5B Additions

```
Original (Phase 5):
├── Binary
├── Text
├── JSON
├── Embedding
├── Audio
├── Image
├── Video
├── Trace
├── Execution_Log
├── Memory_Snapshot
├── Large_Payload
└── Diagram

Phase 5B Extensions:
├── Streaming_Event (JSON-Lines format)
├── Cluster_Topology
├── Distributed_Presence
├── Lineage_Graph
├── Determinism_Report
└── Governance_Policy
```

### 6. Governance & Encryption Rules

```mermaid
flowchart LR
    subgraph Gov["Governance Rules"]
        G1["access_control: allowed?"]
        G2["encryption_required?"]
        G3["persona permissions?"]
        G4["provider permissions?"]
    end

    subgraph Enc["Encryption Metadata"]
        E1["algorithm: AES-256-GCM"]
        E2["key_id: reference"]
        E3["iv: initialization vector"]
    end

    subgraph Action["Action"]
        A1["✓ Allow Access"]
        A2["✗ Deny Access"]
        A3["🔐 Decrypt if needed"]
    end

    G1 --> A1
    G1 --> A2
    G2 --> E1
    E1 --> A3
    G3 -.-> A1
    G4 -.-> A1

    style A1 fill:#c8e6c9
    style A2 fill:#ffcdd2
    style A3 fill:#fff9c4
```

### 7. Streaming Events in Abyss

```mermaid
flowchart TD
    subgraph Stream["Streaming Events (JSON-Lines)"]
        E1["Event 1: {seq: 0, ...}"]
        E2["Event 2: {seq: 1, ...}"]
        E3["Event 3: {seq: 2, ...}"]
        EN["Event N: {seq: N, ...}"]
    end

    subgraph Props["Properties"]
        P1["✓ Incremental sequence numbers"]
        P2["✓ Deterministic JSON serialization"]
        P3["✓ Deduplication by content"]
        P4["✓ One event per line"]
    end

    subgraph Store["Stored as Abyss Object"]
        S1["kind: streaming_event"]
        S2["hash: SHA256(all_lines)"]
        S3["size: bytes of all_lines"]
    end

    E1 --> P1
    E2 --> P2
    E3 --> P3
    EN --> P4

    E1 --> S1
    E2 --> S2
    E3 --> S3

    style P1 fill:#c8e6c9
    style P2 fill:#c8e6c9
    style P3 fill:#c8e6c9
    style P4 fill:#c8e6c9
```

### 8. CLI Integration Points

```mermaid
flowchart TD
    subgraph CLI["CLI Commands"]
        C1["chorais trace/lineage/determinism"]
        C2["chord visualise/inspect"]
        C3["sutarti cluster/status"]
        C4["cognition trace"]
    end

    subgraph Hydration["Hydration Service"]
        H1["CLIHydrationService"]
        H2["VirtualAbyss integration"]
        H3["Governance-aware resolution"]
    end

    subgraph Result["Result"]
        R1["Resolved object data"]
        R2["Cache statistics"]
        R3["Resolution path"]
    end

    C1 --> H1
    C2 --> H1
    C3 --> H1
    C4 --> H1

    H1 --> H2
    H2 --> H3
    H3 --> R1
    H3 --> R2
    H3 --> R3

    style H1 fill:#bbdefb
    style H2 fill:#bbdefb
    style H3 fill:#c8e6c9
```

### 9. Complete Resolution Algorithm (6 Steps)

```
INPUT: AbyssRef(execution_id, object_id)

┌─────────────────────────────────────┐
│ STEP 1: Check Local Abyss           │
│ if local_abyss.exists(ref):         │
│   obj = local_abyss.get(ref)        │
│   goto STEP 4                       │
└─────────────────────────────────────┘
              ↓ MISS
┌─────────────────────────────────────┐
│ STEP 2: Check Deterministic Cache   │
│ if cache.exists(ref):               │
│   obj = cache.get(ref)              │
│   return obj                        │
└─────────────────────────────────────┘
              ↓ MISS
┌─────────────────────────────────────┐
│ STEP 3: Mesh-wide Search (Sorted)   │
│ for node in sorted(mesh.nodes):     │
│   if node.exists(ref):              │
│     obj = node.get(ref)             │
│     goto STEP 4                     │
│ return NULL (not found)             │
└─────────────────────────────────────┘
              ↓ FOUND
┌─────────────────────────────────────┐
│ STEP 4: Governance Check            │
│ if not governance_check(obj):       │
│   raise Governance_Denied           │
│ cache.put(ref, obj)                 │
└─────────────────────────────────────┘
              ↓ OK
┌─────────────────────────────────────┐
│ STEP 5: Integrity Verification      │
│ actual_hash = sha256(obj.data)      │
│ if actual_hash != obj.hash:         │
│   raise Integrity_Failed            │
└─────────────────────────────────────┘
              ↓ OK
┌─────────────────────────────────────┐
│ STEP 6: Return Object               │
│ return obj                          │
└─────────────────────────────────────┘

DETERMINISM: Node sorting ensures stable traversal order
```

---

## Summary

Phase 5B adds:
1. ✅ Distributed mesh-wide object resolution
2. ✅ Deterministic sorted node ordering
3. ✅ Governance-aware caching
4. ✅ 6-step resolution algorithm
5. ✅ Integrity verification
6. ✅ CLI integration points
7. ✅ Streaming event support
8. ✅ Complete identity generation rules
9. ✅ Immutable object guarantee (no invalidation)
10. ✅ Natural locality accumulation

All components maintain **100% determinism** through:
- Sorted node ordering (no randomness)
- Stable hash-based IDs (no timestamps)
- Deterministic governance checks
- Immutable object semantics

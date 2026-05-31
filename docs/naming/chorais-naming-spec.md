## **Chorais Naming Specification**  
**Version:** 2.0  
**Status:** Draft (pending GC review)

---

# **1. Purpose**

This document defines the **canonical naming model** for the Chorais ecosystem.  
It ensures:

- conceptual clarity  
- architectural consistency  
- stable terminology across Chord (DSL) and Chorais (runtime)  
- a shared vocabulary for governance, documentation, and implementation  

This specification is part of the **compatibility surface**.  
Changes require GC approval.

---

# **2. Architectural Layers and Naming**

The Chorais system is divided into four conceptual layers:

1. **Language Layer (Chord)**  
2. **Model Layer (Chord → Chorais boundary)**  
3. **Runtime Layer (Chorais)**  
4. **Execution Substrate**

Each layer has its own naming conventions.

---

# **3. Language Layer (Chord)**

These names describe **declarative constructs** defined in the Chord DSL and represented in the IR.

### **3.1 Chord**
The declarative orchestration DSL.

### **3.2 Sketch IR**
The syntactic IR produced by parsing.  
Represents raw structure, not yet validated or typed.

### **3.3 Score IR**
The semantic IR produced after validation, typing, and normalisation.  
Contains all declarative definitions:

- **PersonaDefinition**  
- **AssemblyDefinition**  
- **ClusterDefinition**  
- **ScenaDefinition** (workflow graph definition)  
- metadata  
- schema‑validated fields  
- resolved defaults  

### **3.4 Naming Rules**
- Use `*Definition` for declarative entities.  
- Use clear, technical names (avoid metaphor unless meaningful).  
- IR layers remain in the **Chord** package.

---

# **4. Model Layer (Chord → Chorais Boundary)**

These names describe the **workflow graph lifecycle**.

### **4.1 Scena**
The validated workflow graph extracted from Score IR.

### **4.2 ExpandedScena**
The scena after overlays, expansions, inheritance, and metadata resolution.  
Macro‑free, deterministic.

### **4.3 CanonScena**
The canonical, deterministic, reproducible scena produced by the canonicalisation engine.  
Stable, hashable, governance‑safe.

### **4.4 Naming Rules**
- Use `Scena` for workflow graph representations.  
- Prefix with `Expanded` or `Canon` to indicate lifecycle stage.  
- These names belong to the **Chorais** package.

---

# **5. Runtime Layer (Chorais)**

These names describe **runtime instantiation** of declarative definitions.

### **5.1 Score**
The compiled execution plan derived from CanonScena + Score IR definitions.

### **5.2 Conductor**
The runtime orchestrator that executes the Score.

### **5.3 ClusterInstance**
Runtime instantiation of a declared ClusterDefinition.  
Represents the execution environment (local, distributed, remote).

### **5.4 AssemblyInstance**
Runtime instantiation of an AssemblyDefinition.  
Represents a composed runtime unit (personas + tools + memory).

### **5.5 PersonaInstance**
Runtime instantiation of a PersonaDefinition.  
Represents an execution actor with bound tools and memory.

### **5.6 Ensemble**
The set of PersonaInstances participating in execution.  
Hosted inside a ClusterInstance.

### **5.7 Naming Rules**
- Use `*Instance` for runtime instantiation of declarative definitions.  
- Use clear, technical names.  
- Avoid metaphor except where already established (Conductor, Ensemble).

---

# **6. Execution Substrate**

### **6.1 scena (lowercase)**
The execution container substrate.  
Represents the environment in which PersonaInstances operate.

### **6.2 Naming Rules**
- Always lowercase `scena` for the substrate.  
- Distinguish from `Scena` (workflow graph).

---

# **7. Reserved Names**

These names are reserved for future use but not currently part of the architecture:

- **Lexicon** — schema/type registry  
- **Library** — provider catalogue  
- **Motif** — reusable governance rule patterns  

---

# **8. Naming Stability and Governance**

The names defined in this document are part of the **governance compatibility surface**.

Changes require:

- GC approval  
- version bump  
- regression suite updates  
- documentation updates  

---

# **9. Summary Table**

| Layer | Declarative | Model | Runtime | Substrate |
|-------|-------------|--------|----------|-----------|
| **Chord** | PersonaDefinition, AssemblyDefinition, ClusterDefinition, ScenaDefinition | — | — | — |
| **IR** | Sketch IR, Score IR | — | — | — |
| **Model** | — | Scena, ExpandedScena, CanonScena | — | — |
| **Runtime** | — | — | Score, Conductor, ClusterInstance, AssemblyInstance, PersonaInstance, Ensemble | scena |
| **Substrate** | — | — | — | scena |

---

If you'd like, I can now:

- Regenerate the **Chord/Chorais boundary spec** with these names  
- Regenerate the **X.5.3.0 preamble**  
- Or move directly into writing **X.5.3.0 — Canonicalisation Architecture & Data Model**

Just tell me where you want to go next.

```mermaid
flowchart TD

    %% === Language Layer (Chord) ===
    A[Chord (DSL)] --> B[Sketch IR<br>(syntactic IR)]
    B --> C[Score IR<br>(semantic IR)]

    %% Score IR contains declarative definitions
    C --> C1[PersonaDefinitions]
    C --> C2[AssemblyDefinitions]
    C --> C3[ClusterDefinitions]
    C --> C4[ScenaDefinition]

    %% === Model Layer (Chord → Chorais boundary) ===
    C4 --> D[Scena<br>(validated workflow graph)]
    D --> E[ExpandedScena<br>(macro-free)]
    E --> F[CanonScena<br>(canonical form)]

    %% === Compilation Layer ===
    F --> G[Score<br>(execution plan)]

    %% === Runtime Layer (Chorais) ===
    G --> H[Conductor<br>(runtime orchestrator)]
    H --> I[ClusterInstance<br>(runtime cluster)]
    I --> J[AssemblyInstances]
    J --> K[PersonaInstances]
    K --> L[Ensemble<br>(runtime actors)]

    %% === Execution Substrate ===
    L --> M[scena<br>(execution substrate)]

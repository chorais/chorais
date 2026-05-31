

# 📄 **`/docs/chord-chorais-boundary.md`**  
## **Chord ↔ Chorais Boundary Specification**  
**Version:** 2.0  
**Status:** Draft (pending GC review)

---

# **1. Purpose**

This document defines the **architectural boundary** between:

- **Chord** — the declarative orchestration DSL and its semantic processing pipeline  
- **Chorais** — the runtime orchestration engine responsible for expansion, canonicalisation, execution, and governance  

The boundary ensures a clean separation between **language semantics** and **runtime semantics**, enabling stability, modularity, and long‑term compatibility.

---

# **2. End‑to‑End Pipeline Overview**

The Chorais system processes a Chord program through the following lifecycle:

```
Chord (DSL)
  ↓ parse
Sketch IR (syntactic IR)
  ↓ validate, type, normalise
Score IR (semantic IR)
  ├─ PersonaDefinitions
  ├─ AssemblyDefinitions
  ├─ ClusterDefinitions
  └─ ScenaDefinition
  ↓ build scena
Scena (validated workflow graph)
  ↓ overlays/expansions/inheritance
ExpandedScena (macro-free)
  ↓ canonicalisation
CanonScena (canonical form)
  ↓ compilation
Score (execution plan)
  ↓ runtime
Conductor
  ↓
ClusterInstance
  ↓
AssemblyInstances
  ↓
PersonaInstances
  ↓
Ensemble
  ↓
scena (execution substrate)
```

The **Chord → Chorais boundary** occurs at the moment the system produces a **Scena**.

---

# **3. Responsibilities Before the Boundary (Chord)**

Chord is responsible for all **declarative semantics** and **language‑level validation**.

### **3.1 Parsing**
- Convert Chord source into Sketch IR  
- Preserve syntactic structure  

### **3.2 Sketch IR**
- Raw, unvalidated representation  
- AST‑like structure  

### **3.3 Score IR**
Semantic IR containing:

- **PersonaDefinition**  
- **AssemblyDefinition**  
- **ClusterDefinition**  
- **ScenaDefinition**  
- metadata  
- schema‑validated fields  
- resolved defaults  
- type‑checked structures  

### **3.4 Scena Construction**
Chord constructs the initial **Scena**, a validated workflow graph.

### **3.5 Guarantees Provided by Chord**
Chord guarantees that Scena is:

- structurally valid  
- type‑correct  
- schema‑compliant  
- semantically coherent  
- free of syntactic ambiguity  

These guarantees form the **input contract** for Chorais.

---

# **4. Responsibilities After the Boundary (Chorais)**

Chorais is responsible for **runtime semantics**, **expansion**, **canonicalisation**, and **execution**.

### **4.1 Expansion**
- overlay application  
- expansion application  
- nested expansion resolution  
- inheritance resolution  
- metadata resolution  
- determinism enforcement  
- trace finalisation  
- error aggregation  

Produces **ExpandedScena**.

### **4.2 Canonicalisation**
- canonical ordering  
- canonical metadata  
- canonical trace  
- canonical errors  
- canonical serialisation  
- canonical hashing  

Produces **CanonScena**.

### **4.3 Compilation**
- combine CanonScena with Score IR definitions  
- produce the **Score** (execution plan)

### **4.4 Runtime Execution**
- instantiate **ClusterInstance**  
- instantiate **AssemblyInstances**  
- instantiate **PersonaInstances**  
- construct the **Ensemble**  
- execute via the **Conductor**  
- run inside the **scena substrate**

### **4.5 Guarantees Provided by Chorais**
Chorais guarantees:

- deterministic expansion  
- deterministic canonicalisation  
- deterministic execution  
- governance‑safe replay  
- stable hashing  
- stable runtime semantics  

These guarantees form the **execution contract** for downstream systems.

---

# **5. Boundary Contract**

The **Scena** is the formal contract between Chord and Chorais.

### **5.1 Chord → Chorais Input Contract**
Chord must provide:

- a valid Scena  
- valid PersonaDefinitions  
- valid AssemblyDefinitions  
- valid ClusterDefinitions  
- valid metadata  
- valid schema‑compliant structures  

### **5.2 Chorais → Chord Stability Contract**
Chorais must treat the Scena schema as:

- stable  
- versioned  
- governance‑controlled  

Changes require:

- GC approval  
- version bump  
- regression suite updates  

---

# **6. Rationale for the Boundary**

The boundary is placed at Scena because:

- IR layers belong to the language  
- expansions belong to the runtime  
- canonicalisation belongs to the runtime  
- execution belongs to the runtime  
- Scena is the first fully validated semantic graph  
- Scena is the smallest stable unit that can be canonicalised  

This separation ensures:

- modularity  
- testability  
- governance control  
- long‑term compatibility  

---

# **7. Summary Table**

| Layer | Chord | Chorais |
|-------|--------|----------|
| Parsing | ✔ | — |
| Sketch IR | ✔ | — |
| Score IR | ✔ | — |
| PersonaDefinition | ✔ | — |
| AssemblyDefinition | ✔ | — |
| ClusterDefinition | ✔ | — |
| ScenaDefinition | ✔ | — |
| Scena | ✔ | — |
| ExpandedScena | — | ✔ |
| CanonScena | — | ✔ |
| Score (execution plan) | — | ✔ |
| Conductor | — | ✔ |
| ClusterInstance | — | ✔ |
| AssemblyInstance | — | ✔ |
| PersonaInstance | — | ✔ |
| Ensemble | — | ✔ |
| scena (substrate) | — | ✔ |


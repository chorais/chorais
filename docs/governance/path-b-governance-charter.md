## **Release V1.0 - Path B Governance Charter**  
**Version:** 1.0  
**Status:** Active  
**Effective Date:** 2026‑06‑01  
**Approved By:** Governance Maintainer + Runtime Maintainer  
**Scope:** Runtime, Evaluator, Scena, IR, EffectiveIR, Compiler

---

## **1. Purpose**

Path B defines the **runtime/compiler evolution lane** for Chorais.  
It governs all semantic changes to:

- scena  
- IR  
- EffectiveIR  
- evaluator  
- runtime  
- provider/capability invocation semantics  
- persona enforcement  
- determinism enforcement  
- error propagation  
- replay/debug semantics  
- distributed execution  
- compiler behaviour  

Path B is the **only** path permitted to modify execution semantics.

Path B **consumes** Path A artefacts but **must not modify** them except via the Path A reopen protocol.

---

## **2. Scope of Authority**

Path B is authorised to:

### **2.1 Modify Semantic Execution Surfaces**
- scena syntax and semantics  
- scena → IR lowering  
- IR invariants  
- EffectiveIR invariants  
- evaluator semantics  
- runtime loop  
- provider invocation semantics  
- capability invocation semantics  
- persona enforcement semantics  
- determinism rules  
- error propagation  
- replay/debug semantics  
- distributed runtime semantics  
- compiler behaviour  

### **2.2 Introduce New Runtime Features**
- new runtime subsystems  
- new evaluator modes  
- new IR/EffectiveIR constructs  
- new persona enforcement mechanisms  
- new routing strategies  
- new determinism enforcement mechanisms  

### **2.3 Modify Runtime Tooling**
- debugger  
- trace viewer  
- profiler  
- introspection tools  
- distributed execution visualiser  

---

## **3. Explicitly Out of Scope**

Path B is **forbidden** from modifying:

### **3.1 Path A Surfaces**
- ecosystem/blueprints  
- ecosystem/agent-context-bundles  
- ecosystem/scena-pattern-library  
- ecosystem/provider-capability-catalogue  
- ecosystem/blueprints/publishing  
- ecosystem/agent-bundle-publishing  
- docs/site-automation  
- runtime-contract-suite (documentation only)  
- Prompt D (Path A)  
- index.md, for-developers.md, for-contributors.md  

### **3.2 Ensemble Integrations**
Path B must not introduce:

- Pinecone  
- pg_vector  
- Qdrant  
- SQLite vector extensions  
- MySQL  
- Oracle  
- SharePoint loaders  
- Git loaders  
- PDF/document loaders  
- RAG pipelines  
- cloud connectors  
- ensemble tools/pipes  

These belong to **Path C**.

### **3.3 External Dependencies**
Path B must not introduce:

- network-bound dependencies  
- cloud SDKs  
- heavyweight libraries  
- non-deterministic dependencies  

Unless explicitly approved via ADR.

---

## **4. Governance Principles**

### **4.1 Determinism**
All runtime/compiler changes must:

- preserve deterministic behaviour  
- preserve reproducibility  
- preserve stable ordering  
- preserve stable metadata  

### **4.2 Persona Isolation**
Path B persona must:

- operate only on runtime/compiler semantics  
- not modify ecosystem surfaces  
- not modify publishing surfaces  
- not modify docs-site automation  
- not modify governance surfaces  

### **4.3 Contract Enforcement**
Path B must treat the **runtime-contract-suite** from Path A as:

- binding  
- normative  
- enforceable  

Any deviation requires:

- ADR  
- tranche  
- audit impact analysis  

### **4.4 Audit Integration**
Path B must maintain:

- Prompt D‑Runtime (Path B audit suite)  
- determinism checks  
- contract enforcement checks  
- persona enforcement checks  
- routing checks  
- provider/capability invocation checks  
- error propagation checks  
- replay/debug checks  

### **4.5 Minimal Core**
Path B must keep the runtime:

- small  
- deterministic  
- dependency-light  
- local-first  

No ecosystem explosion.

---

## **5. Required Artefacts for Every Path B Tranche**

Each Path B tranche must produce:

- tranche design doc  
- ADR  
- diagrams  
- invariants  
- semantic rules  
- tests (semantic, determinism, replay, error propagation, persona enforcement)  
- audit expansion (Prompt D‑Runtime)  

---

## **6. Reopen Protocol for Path A Surfaces**

Path B may not modify Path A surfaces unless:

1. A new ADR is created  
2. A new tranche is created  
3. Audit impact analysis is performed  
4. Golden/dark/fastlane tests are updated  
5. Governance maintainer approves  
6. Release steward approves  

---

## **7. Activation and Deactivation**

### **Activation**
Path B activates only when:

- Path A is locked  
- Path B charter is approved  
- Path B persona is defined  
- Path B audit suite is created  
- Path B lanes and first tranches are defined  

### **Deactivation**
Path B deactivates when:

- runtime/compiler semantics reach v1.0 stability  
- Path C is activated  

---

## **8. Versioning**

This charter is versioned and may only be updated via:

- ADR  
- governance review  
- tranche process  

---

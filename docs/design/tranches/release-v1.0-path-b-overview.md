## **Release v1.0 Path B — Runtime & Compiler Tranche Overview**  
**Version:** 1.0  
**Status:** Active  
**Effective Date:** 2026‑06‑01  
**Scope:** scena, IR, EffectiveIR, evaluator, runtime, compiler  
**Governed By:**  
- Release v1.0 Path B Governance Charter  
- Release v1.0 Path B Persona  
- Release v1.0 Path B Semantic Integrity & Determinism Audit Suite (SIDAS‑B)  
- Path A Governance Lock  
- Runtime Contract Suite (Path A)

---

# **1. Purpose of Path B**

Release v1.0 Path B is the **semantic evolution path** for Chorais.  
It is the only path authorised to modify:

- scena semantics  
- scena → IR lowering  
- IR semantics  
- EffectiveIR semantics  
- evaluator semantics  
- runtime loop  
- provider/capability invocation semantics  
- persona enforcement semantics  
- determinism enforcement  
- error propagation  
- replay/debug semantics  
- distributed runtime semantics  
- compiler behaviour  

Path B consumes Path A artefacts but must not modify them except via the Path A reopen protocol.

---

# **2. Path B Architectural Lanes**

Path B is divided into **three major semantic lanes**, each representing a coherent domain of runtime/compiler evolution.

---

## **Lane B1 — Runtime Semantics & Execution Engine**

This lane defines the **core execution semantics** of Chorais.

### Responsibilities:
- runtime loop  
- persona enforcement  
- capability routing  
- provider invocation  
- determinism enforcement  
- error propagation  
- replay/debug  
- distributed runtime  

### Outputs:
- runtime v2 specification  
- persona enforcement v2  
- routing v2  
- determinism v2  
- error propagation v2  
- replay/debug v2  
- distributed runtime v1  

---

## **Lane B2 — Compiler & Language Semantics**

This lane defines the **language and compilation pipeline**.

### Responsibilities:
- scena syntax & semantics  
- scena → IR lowering  
- IR v2  
- EffectiveIR v2  
- static analysis  
- compile‑time persona enforcement  
- compile‑time capability/provider binding  

### Outputs:
- scena v2 specification  
- IR v2 specification  
- EffectiveIR v2 specification  
- static analysis suite  
- compile‑time routing/binding rules  

---

## **Lane B3 — Runtime Tooling & Observability**

This lane defines the **developer‑facing runtime tools**.

### Responsibilities:
- debugger  
- trace viewer  
- profiler  
- introspection tools  
- distributed execution visualiser  

### Outputs:
- runtime debugger v1  
- trace viewer v1  
- profiler v1  
- introspection tools v1  
- distributed execution visualiser v1  

---

# **3. First Tranches in Each Lane**

These are the **initial tranches** that begin Path B.  
They are chosen because they establish the semantic foundations for all later work.

---

## ⭐ **B1.1 — Runtime Loop v2 (Design)**  
**Lane:** B1 — Runtime Semantics  
**Intent:** Define the deterministic, persona‑safe, capability‑safe runtime loop.  
**Scope:**  
- execution loop  
- persona enforcement  
- capability routing  
- provider invocation  
- determinism enforcement  
- error propagation hooks  
- replay/debug hooks  

**Governance:**  
- Must comply with runtime‑contract‑suite  
- Must pass SIDAS‑B  

---

## ⭐ **B2.1 — Scena Semantics v2 (Design)**  
**Lane:** B2 — Compiler & Language  
**Intent:** Define scena v2 semantics and lowering rules.  
**Scope:**  
- scena syntax  
- scena semantics  
- scena metadata  
- scena determinism  
- scena → IR lowering rules  

**Governance:**  
- Must comply with scena‑evaluator contract  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.1-scena-semantics-v2-design.md
- docs/design/diagrams/release-v1.0-path-b-b2.1-scena-semantics-v2.mmd
- docs/adr/0076-scena-semantics-v2.md

---

## ⭐ **B1.2 — Evaluator → Runtime Contract Enforcement Engine**  
**Lane:** B1 — Runtime Semantics  
**Intent:** Implement enforcement of the runtime‑contract‑suite.  
**Scope:**  
- evaluator → runtime invocation  
- persona enforcement  
- determinism enforcement  
- routing enforcement  

**Governance:**  
- Must comply with evaluator‑runtime contract  
- Must pass SIDAS‑B  

---

## ⭐ **B2.2 — IR v2 Specification**  
**Lane:** B2 — Compiler & Language  
**Intent:** Define IR v2 semantics and invariants.  
**Scope:**  
- IR schema  
- IR invariants  
- IR determinism  
- IR metadata  

**Governance:**  
- Must comply with scena → IR contract  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.2-ir-v2-design.md
- docs/design/diagrams/release-v1.0-path-b-b2.2-ir-v2.mmd
- docs/adr/0077-ir-v2.md

---

## ⭐ **B1.3 — Error Propagation & Recovery Semantics**  
**Lane:** B1 — Runtime Semantics  
**Intent:** Define structured error propagation and recovery.  
**Scope:**  
- error metadata  
- fallback semantics  
- compensating actions  
- persona‑safe error handling  

**Governance:**  
- Must comply with error‑handling contract  
- Must pass SIDAS‑B  

---

## ⭐ **B3.1 — Runtime Debugger v1 (Design)**  
**Lane:** B3 — Runtime Tooling  
**Intent:** Define the first debugger for scena/IR/EffectiveIR/runtime.  
**Scope:**  
- breakpoints  
- stepping  
- state inspection  
- persona/capability/provider visibility rules  

**Governance:**  
- Must comply with replay/debug contract  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.1-runtime-debugger-v1-design.md
- docs/design/diagrams/release-v1.0-path-b-b3.1-runtime-debugger-v1.mmd
- docs/adr/0079-runtime-debugger-v1.md

---

## ⭐ **B3.2 — Runtime Debugger v1 (Implementation)**  
**Lane:** B3 — Runtime Tooling  
**Intent:** Implement deterministic Runtime Debugger v1 engines, envelope inspection, and debugger pane models.  
**Scope:**  
- deterministic session coordinator and command dispatcher  
- deterministic stepping and breakpoint engines  
- deterministic state capture and replay alignment engines  
- distributed lineage and distributed stepping engines  
- schema-aware envelope inspection surfaces  

**Governance:**  
- Must comply with replay/debug, determinism, distributed, and error-handling contracts  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md
- docs/adr/0079-runtime-debugger-v1.md
- tests/unit/test_runtime_debugger_v1_b32.py

---

## ⭐ **B3.2.1 — Runtime Debugger v1 Golden/Dark Tests + End-User Documentation (Implementation Fix-Forward)**  
**Lane:** B3 — Runtime Tooling  
**Intent:** Complete B3.2 validation-readiness with golden/dark debugger tests and end-user guidance.  
**Scope:**  
- golden debugger conformance tests  
- dark deterministic failure and divergence tests  
- end-user debugger guide and examples  
- mismatch and distributed divergence audit readiness surfaces  

**Governance:**  
- Must comply with replay/debug, determinism, distributed, scena-evaluator, evaluator-runtime, and error-handling contracts  
- Must pass SIDAS‑B  

**Artifacts:**
- tests/unit/test_runtime_debugger_v1_b321_golden.py
- tests/unit/test_runtime_debugger_v1_b321_dark.py
- docs/user/runtime-debugger-v1-guide.md
- docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md
- docs/adr/0079-runtime-debugger-v1.md

---

## ⭐ **B2.3 — EffectiveIR v2 (Design)**
**Lane:** B2 — Compiler & Language
**Intent:** Define EffectiveIR v2 semantics and invariants.
**Scope:**
- EffectiveIR node families
- EffectiveIR metadata
- EffectiveIR determinism
- EffectiveIR distributed semantics
- IR → EffectiveIR projection contract

**Governance:**
- Must comply with IR → EffectiveIR contract
- Must pass SIDAS‑B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.3-effective-ir-v2-design.md
- docs/design/diagrams/release-v1.0-path-b-b2.3-effective-ir-v2.mmd
- docs/adr/0078-effective-ir-v2.md

---

## ⭐ **B2.4 — Compiler Pipeline v2 (Implementation)**
**Lane:** B2 — Compiler & Language
**Intent:** Implement deterministic compiler pipeline v2 from Scena -> IR -> EffectiveIR -> semantic scena and handoff envelopes.
**Scope:**
- deterministic lowering engine
- deterministic projection engine
- deterministic semantic projection engine
- deterministic metadata/distributed/error propagation
- evaluator-runtime handoff envelope construction

**Governance:**
- Must comply with B2.1/B2.2/B2.3 semantic contracts
- Must pass SIDAS‑B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.4-compiler-pipeline-v2-implementation.md
- docs/adr/0078-effective-ir-v2.md
- tests/unit/test_compiler_pipeline_v2_b24.py

---

# **4. Tranche Structure & Requirements**

Every Path B tranche must include:

- tranche design document  
- ADR  
- diagrams  
- semantic rules  
- invariants  
- SIDAS‑B audit expansion  
- semantic tests  
- determinism tests  
- replay/debug tests  
- error propagation tests  
- persona enforcement tests  
- routing tests  

This mirrors Path A’s structure but with **semantic authority**.

---

# **5. Governance Boundaries**

Path B must not modify:

- Path A ecosystem surfaces  
- Path A publishing surfaces  
- Path A docs‑site automation  
- Path A governance surfaces  
- Path A audit surfaces  
- runtime‑contract‑suite (documentation only)  

Path B must not introduce:

- Pinecone  
- pg_vector  
- Qdrant  
- SQL backends  
- document loaders  
- cloud connectors  
- ensemble tools  

These belong to **Path C**.

---

# **6. Activation Rules**

Path B activates only when:

- Path A is locked  
- Path B Governance Charter is approved  
- Path B Persona is defined  
- SIDAS‑B is created  
- This tranche overview is in place  
- Path B architecture diagram is created  

---

# **7. Deactivation Rules**

Path B deactivates when:

- runtime/compiler semantics reach v1.0 stability  
- Path C is activated  

---

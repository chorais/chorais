# Durable Extraction

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Extracted from archive/fugue_docs/bootstrap/tranche-X.8.6/ingress-analysis.md.

# 🟦 **Implementer Ingress Analysis — Tranche X.8.6 (Precedence Authoritative Mode)**  
**Persona:** Implementer   
**Mode:** Implementation (Ingress)  
**Status:** Non‑canonical evidence

---

# 1. **Design Surfaces Observed**

These are the *actual* behaviours, structures, and runtime patterns currently present in the Chorais engine that relate to precedence.

### 1.1 Evaluator Execution Ordering (Current Reality)
- Evaluators run in **parallel**, not sequentially.  
- No authoritative ordering exists between evaluator categories.  
- Evaluator outputs are returned as a **flat list**, not a structured hierarchy.  
- Some evaluators implicitly override others by virtue of returning blocking results earlier.

### 1.2 Metadata Merging (Current Reality)
- Metadata merging is **shallow**: last‑write‑wins in several surfaces.  
- No deterministic priority rules exist for conflicting metadata keys.  
- Some metadata fields (e.g., `blocking`, `persona-impact`) override others implicitly.

### 1.3 Compatibility Surfaces (Current Reality)
- Compatibility evaluators produce **boolean or tri‑state** outputs.  
- When multiple compatibility evaluators disagree, the runtime currently:
  - logs a warning  
  - selects the first evaluator in registration order  
  - does not escalate  

### 1.4 Security & Federation Surfaces (Current Reality)
- Security evaluators can override compatibility evaluators implicitly.  
- Federation evaluators can override security evaluators implicitly.  
- These overrides are **not documented** and **not deterministic**.

### 1.5 Behavioural Matrix Integration (Current Reality)
- Behavioural matrix runner expects a **single authoritative input**.  
- When multiple evaluator outputs are passed, it:
  - selects the highest‑severity diagnostic  
  - ignores metadata precedence  
  - does not consider compatibility precedence  

### 1.6 Multi‑Provider / Multi‑Persona / Multi‑Node Arbitration
- Providers may return evaluator outputs in different orders.  
- Persona‑scoped evaluators may disagree on metadata.  
- Node‑level evaluators may produce divergent results due to timing.

---

# 2. **Extensions Observed**

These are surfaces that *could* be extended but currently are not.

### 2.1 Evaluator Result States
Current evaluator result states are limited to:

- pass  
- fail  
- warn  

No support exists for:

- dominant  
- fallback  
- suppressed  
- ambiguous  
- escalate  

### 2.2 Metadata Priority Fields
No metadata fields exist for:

- precedence priority  
- precedence weight  
- precedence tier  

### 2.3 Compatibility Arbitration
Compatibility evaluators do not expose:

- conflict metadata  
- compatibility lineage  
- compatibility severity  

---

# 3. **Considerations (Invariants & Constraints Observed)**

These are technical invariants and constraints that already exist in the runtime.

### 3.1 Determinism Constraints
- Evaluator execution is deterministic **within a single provider**, but not across providers.  
- Metadata merging is **not deterministic** when multiple evaluators write the same key.

### 3.2 Ordering Constraints
- Evaluators are not ordered by category.  
- Evaluators are not ordered by metadata.  
- Evaluators are not ordered by severity.

### 3.3 Compatibility Constraints
- Compatibility evaluators assume **binary outcomes**.  
- They do not support multi‑layer precedence.

### 3.4 Security Constraints
- Security evaluators assume **highest severity wins**, not precedence.

### 3.5 Behavioural Matrix Constraints
- Behavioural matrix runner assumes **one authoritative input**.  
- It cannot accept multiple conflicting evaluator outputs.

### 3.6 Escalation Constraints
- No escalation mechanism exists.  
- No structured escalation metadata exists.  
- No escalation routing exists.

---

# 4. **Opportunities Observed**

These are technical opportunities visible from the current codebase.

### 4.1 Precedence Caching
- Many evaluator combinations repeat across requests.  
- Precedence decisions could be cached for performance.

### 4.2 Metadata Normalisation
- Metadata could be normalised before precedence evaluation.  
- This would reduce conflicts and improve determinism.

### 4.3 Compatibility Matrix Consolidation
- Compatibility evaluators could expose a unified compatibility matrix.  
- This would simplify precedence logic.

### 4.4 Behavioural Matrix Pre‑Filtering
- Precedence could filter evaluator outputs before behavioural matrix execution.  
- This would reduce behavioural matrix complexity.

---

# 5. **Risks Observed**

These are technical risks visible from the current implementation.

### 5.1 Metadata Conflicts
- Conflicting metadata keys currently produce non‑deterministic results.  
- Precedence rules must resolve these conflicts.

### 5.2 Provider Divergence
- Providers may return evaluator outputs in different orders.  
- Precedence must normalise provider ordering.

### 5.3 Persona Divergence
- Persona‑scoped evaluators may disagree on metadata.  
- Precedence must unify persona outputs.

### 5.4 Node Divergence
- Node‑level evaluators may produce different results due to timing.  
- Precedence must reconcile node divergence.

### 5.5 Security Overrides
- Security evaluators currently override other evaluators implicitly.  
- This may conflict with strict authoritative mode.

### 5.6 Behavioural Matrix Misalignment
- Behavioural matrix runner expects a single authoritative input.  
- Precedence must guarantee this invariant.

---

# 🟦 **Ingress Analysis Complete**

This is **non‑canonical evidence**.  
It does **not** define DECOR.  
It does **not** define architecture.  
It does **not** define governance.

It is the raw technical truth the Architect must use to refine or confirm Day‑0 DECOR.

---


---
Archival remainder: archive/fugue_docs/bootstrap/tranche-X.8.6/ingress-analysis.md

# Durable Extraction

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Extracted from archive/fugue_docs/decors/tranche-X.8.6/update-01.md.

# ⭐ **DECOR Update — X.8.6 (Update 01)**  
**Reason:** Ingress analysis surfaced missing invariants and structural clarifications  
**Persona:** Architect  
**Methodology:** Fugue 2.3  
**Metadata:**  
```
content-required: true
implementation-required: false
architect-required: true
```

---

## **1. Additions to Considerations → Invariants**

### **Invariant 7 — Provider Ordering Normalisation**  
Precedence MUST normalise evaluator outputs across providers before evaluation.  
Provider‑specific ordering MUST NOT influence authoritative outcomes.

### **Invariant 8 — Metadata Normalisation**  
All evaluator metadata MUST be normalised before precedence evaluation.  
Conflicting metadata keys MUST be resolved deterministically.

### **Invariant 9 — Override Normalisation**  
Implicit overrides between security, federation, and compatibility evaluators MUST be made explicit and deterministic before precedence evaluation.

---

## **2. Additions to Considerations → Sequencing Constraints**

### **Constraint: Suppressed/Ambiguous Propagation**  
Suppressed and ambiguous states MUST NOT be passed to the behavioural matrix runner.  
They MUST be resolved or escalated before behavioural matrix execution.

---

## **3. Additions to Design → Evaluator Semantics Integration**

### **Structured Escalation Metadata**  
The `escalate` state MUST include structured metadata describing:  
- the conflicting evaluators  
- the conflicting metadata keys  
- the unresolved compatibility surfaces  
- the reason escalation was required  

This metadata MUST be preserved for X.8.7.

---

## **4. Additions to Risks**

### **Risk: Metadata Divergence**  
Non‑deterministic metadata merging may cause evaluator divergence across providers.

### **Risk: Behavioural Matrix Misalignment**  
If suppressed/ambiguous states leak into the behavioural matrix, runtime behaviour becomes non‑deterministic.

---

## **5. Additions to Open Questions**

1. Should provider ordering normalisation occur before or after metadata normalisation?  
2. Should escalation metadata include evaluator lineage?  
3. Should suppressed states be visible in evaluator logs?  
4. Should ambiguous states be treated as suppressed or as a separate category?  
5. Should override normalisation be performed per evaluator category or globally?

---

# 4. **Architect Conclusion**

### ✔️ Day‑0 DECOR remains structurally correct  
### ✔️ No contradictions were found  
### ✔️ A governed DECOR update was required  
### ✔️ Update 01 resolves all ingress‑surfaced gaps  
### ✔️ No further updates are required at this stage


---
Archival remainder: archive/fugue_docs/decors/tranche-X.8.6/update-01.md

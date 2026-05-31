# Durable Extraction

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Extracted from archive/fugue_docs/tickets/tranche-X.8.6/X.8.6.3-fill.md.

# 📘 **Conceptual Artefact 1 — Precedence Surface Model**  
*(Fulfils Ticket X.8.6.3)*

This artefact defines the **conceptual structure** of precedence across evaluator, metadata, compatibility, security, federation, and behavioural surfaces.

---

## 1. Precedence Surface Overview

Precedence operates over **five canonical surfaces**:

1. **Evaluator Surface**  
   - evaluator outputs  
   - evaluator metadata  
   - evaluator categories  
   - evaluator diagnostics  

2. **Metadata Surface**  
   - governance metadata  
   - evaluator metadata  
   - compatibility metadata  
   - security/federation metadata  

3. **Compatibility Surface**  
   - compatibility rules  
   - compatibility matrices  
   - compatibility lineage  

4. **Security & Federation Surface**  
   - security evaluator outputs  
   - federation evaluator outputs  
   - override semantics  

5. **Behavioural Matrix Surface**  
   - behavioural matrix inputs  
   - behavioural matrix constraints  

No new surfaces are introduced.  
All precedence logic operates **on top of** these surfaces.

---

## 2. Evaluator‑Result Semantics (Extended)

Precedence introduces **five new evaluator‑result states**, all within evaluator‑result semantics:

- **dominant** — evaluator output overrides all others  
- **fallback** — evaluator output applies only if no dominant result exists  
- **suppressed** — evaluator output is ignored due to conflict or override  
- **ambiguous** — evaluator outputs conflict and cannot be resolved locally  
- **escalate** — authoritative resolution impossible; defer to X.8.7  

These states do **not** create new evaluator categories.

---

## 3. Metadata Normalisation Model

Before precedence evaluation:

1. **Merge all evaluator metadata**  
2. **Resolve conflicting keys deterministically**  
3. **Normalise metadata ordering**  
4. **Apply override normalisation**  
   - security > federation > compatibility > governance  
5. **Produce a single metadata envelope**

This ensures:

```
same evaluators + same metadata → same normalised metadata
```

---

## 4. Provider/Persona/Node Normalisation

Precedence must operate on **normalised evaluator sets**.

### 4.1 Provider Normalisation
- Sort evaluator outputs by evaluator category → evaluator identity → timestamp  
- Remove provider‑specific ordering  
- Collapse duplicate evaluators

### 4.2 Persona Normalisation
- Merge persona‑scoped evaluators  
- Resolve persona conflicts deterministically  
- Preserve evaluator lineage

### 4.3 Node Normalisation
- Collapse node‑level divergence  
- Prefer highest‑severity evaluator output  
- Preserve conflicting outputs for escalation metadata

---

## 5. Suppressed & Ambiguous Propagation Rules

### 5.1 Suppressed
A suppressed evaluator output:

- MUST NOT propagate to behavioural matrix  
- MUST be included in escalation metadata  
- MAY influence fallback selection  

### 5.2 Ambiguous
An ambiguous evaluator output:

- MUST trigger conflict resolution  
- If unresolved → escalate  
- MUST NOT propagate to behavioural matrix  

---

## 6. Structured Escalation Metadata

Escalation metadata MUST include:

- conflicting evaluator identities  
- conflicting metadata keys  
- conflicting compatibility surfaces  
- conflicting security/federation signals  
- unresolved ordering rules  
- provider/persona/node divergence details  

This metadata is required for X.8.7.

---


---
Archival remainder: archive/fugue_docs/tickets/tranche-X.8.6/X.8.6.3-fill.md

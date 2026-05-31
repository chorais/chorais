# Durable Extraction

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Extracted from archive/fugue_docs/tickets/tranche-X.8.6/X.8.6.4-fill.md.

# 📘 **Conceptual Artefact 2 — Deterministic Precedence Ordering Rules**  
*(Fulfils Ticket X.8.6.4)*

This artefact defines the **total ordering** required for strict authoritative mode.

---

# 1. Total Ordering Definition

Precedence must define a **total, deterministic ordering** across all surfaces:

```
Evaluator → Metadata → Compatibility → Security/Federation → Behavioural Matrix
```

This ordering is strict and cannot be altered by implementation.

---

# 2. Evaluator Ordering Rules

Evaluators are ordered by:

1. **Evaluator Category Priority**  
   1. Governance  
   2. Security  
   3. Precedence  
   4. Federation  
   5. Performance  
   6. Diagnostic  

2. **Evaluator Severity**  
   - BLOCK > ERROR > WARN > INFO > PASS  

3. **Evaluator Result State**  
   - dominant > fallback > suppressed > ambiguous  

4. **Evaluator Identity**  
   - stable identity ordering  

This produces a deterministic evaluator ordering.

---

# 3. Metadata Ordering Rules

Metadata precedence is determined by:

1. **Metadata Source Priority**  
   - security metadata > federation metadata > compatibility metadata > governance metadata  

2. **Metadata Key Priority**  
   - blocking > persona-impact > lifecycle > evaluator-specific keys > diagnostic keys  

3. **Metadata Conflict Resolution**  
   - highest priority source wins  
   - if equal → highest priority key wins  
   - if equal → deterministic tie-break (alphabetical key ordering)

---

# 4. Compatibility Ordering Rules

Compatibility precedence follows:

1. **Compatibility Severity**  
   - incompatible > conditionally-compatible > compatible  

2. **Compatibility Lineage Priority**  
   - security-derived compatibility > evaluator-derived compatibility > provider-derived compatibility  

3. **Conflict Resolution**  
   - incompatible always dominates  
   - conflicting conditional rules → escalate  

---

# 5. Security & Federation Ordering Rules

Security and federation precedence follows:

1. **Security Dominance**  
   - security evaluators override all other surfaces  

2. **Federation Dominance**  
   - federation evaluators override compatibility and governance  
   - but not security  

3. **Conflict Resolution**  
   - conflicting security evaluators → escalate  
   - conflicting federation evaluators → escalate  

---

# 6. Behavioural Matrix Ordering Rules

Behavioural matrix runner receives:

- exactly one authoritative outcome  
- or escalate  

Suppressed/ambiguous states MUST NOT propagate.

---

# 7. Escalation Boundary

Escalation occurs when:

- evaluator conflicts cannot be resolved  
- metadata conflicts cannot be resolved  
- compatibility conflicts cannot be resolved  
- security/federation conflicts cannot be resolved  
- provider/persona/node divergence cannot be normalised  

Escalation is the **only** permitted unresolved state.

---


---
Archival remainder: archive/fugue_docs/tickets/tranche-X.8.6/X.8.6.4-fill.md

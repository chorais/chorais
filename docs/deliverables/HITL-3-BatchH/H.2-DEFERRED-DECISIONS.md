# HITL-3 Batch H.2 Deferred Decisions Log

**Date:** 2026-09-17  
**Tranche:** Batch H.2 (Persona Inheritance + Merge Semantics)  
**Status:** Reference document for future tranches  

---

## Overview

This document records decisions made during Batch H.2 that were **explicitly deferred** to future tranches. These decisions are **NOT** scope creep but rather **intentional architectural layering** to maintain clean tranche boundaries.

---

## Deferred Decisions

### D9: Defaults Registry Unification → **H.4 or Post-RC**

**What was deferred:**
Persona metadata defaults currently loaded via PersonaMetadataValidator._load_registry_defaults() from ~/.chorais/defaults.json (JSON format, isolated implementation).

Existing DefaultsRegistry (chord/defaults.py) already supports:
- Namespaced structure (governance, scena, chorus, memory, cluster, assembly)
- Singleton pattern
- Configuration-driven approach (chorais.yaml)

**Proposal:** Unify into single system:
1. Add "persona.metadata" namespace to DefaultsRegistry
2. Load from chorais.yaml (project + user home ~/.chorais/config.yaml)
3. Support both JSON (backward compat) and YAML (preferred)
4. Maintain current 3-tier hierarchy (explicit → registry → built-in)

**Why defer?**
- H.2 scope = persona inheritance only; registry unification is broader architecture
- DefaultsRegistry changes affect other components; requires coordination
- Current implementation already supports org policies + user home config
- Can be done post-RC without breaking H.2 or user workflows
- More context available after H.3 and H.4 design complete

**Handoff:** See H.2-DEFAULTS-REGISTRY-INTEGRATION-ANALYSIS.md for full analysis

**Effort estimate:** 1-2 person-days (after H.3)

---

### D1: Scena-Level Persona Overrides → **Batch H.3**

**What was deferred:**
```chord
# This syntax is NOT part of H.2
scena MainFlow {
    persona_override {
        temperature: 0.7  # Override assembly-level persona
    }
}
```

**Reason:** This is **scena merge semantics**, not persona inheritance. H.2 scope = persona inheritance only.

**Why now?** Scena merging (H.3) will handle overrides as part of scena merge resolution.

**Risk if implemented in H.2:** Would violate tranche boundaries and conflate persona resolution with scena merge logic.

**Handoff to H.3:**
- Document: BATCH-H.3-SCENA-MERGE-SEMANTICS.md
- Issue: Track scena override syntax requirements
- PR: H.3 implementation PR

---

### D2: Semantic Metadata Validation → **Batch H.4**

**What was deferred:**
```python
# This validation is NOT part of H.2
temperature: 0.7  # H.2: Accepts any float
# H.4: Will validate 0.0 <= temperature <= 2.0

max_tokens: 4096  # H.2: Accepts any int
# H.4: Will validate max_tokens > 0, max_tokens <= provider.max

top_p: 0.95  # H.2: Accepts any float
# H.4: Will validate 0.0 < top_p <= 1.0
```

**Reason:** Semantic validation (range checks, provider constraints) is part of **governance envelope construction** (H.4).

**H.2 vs H.4:**
- **H.2:** Type-level validation only (int vs str → error)
- **H.4:** Semantic validation (value ranges, provider constraints)

**Why now?** H.4 includes governance policy application, audit sealing, and provider capability negotiation. Mixing these into H.2 would bloat the persona resolution layer.

**Handoff to H.4:**
- Document: BATCH-H.4-EFFECTIVEIR-GOVERNANCE.md
- Schema: Add governance_constraints to EffectiveIR
- Tests: Integration tests for semantic validation

---

### D3: Cognition Persona Metadata Inference → **Batch I**

**What was deferred:**
```python
# H.2 does NOT handle cognition personas
persona > cognition Worker@1.0 {
    epistemology: "bayesian"
    temperature: 0.2  # This is NOT resolved in H.2
    epistemic_ops: ["inference", "integration"]
}

# Cognition personas are loaded at RUNTIME (Batch I)
```

**Reason:** Cognition personas (behavioral metadata) are **runtime constructs**, not lowering constructs.

**H.2 Scope:**
- ✅ Assembly personas (execution metadata)
- ❌ Cognition personas (behavioral metadata)

**Why now?** Runtime hydration (Batch I) will load cognition personas from the registry and merge them with assembly metadata.

**Handoff to Batch I:**
- Document: Runtime persona hydration logic
- Issue: Cognition engine integration
- PR: Runtime metadata merging

---

### D4: Multi-Provider Persona Composition → **Batch J**

**What was deferred:**
```python
# This is NOT part of H.2
assembly Main@1.0 {
    persona Worker {
        model: "gpt-4"
        provider: "openai"
    }
    persona Researcher {
        model: "claude-3"
        provider: "anthropic"
    }
    persona LocalAgent {
        model: "llama-2"
        provider: "ollama"
    }
    # Multi-provider composition → H.3/Batch J
}
```

**Reason:** Multi-provider composition requires **distributed consensus** and **provider negotiation** (Batch J). Persona inheritance (H.2) assumes single provider context.

**Why now?** H.2 is single-node MVP. Distributed features are Batch J (after core determinism is solid).

**Handoff to Batch J:**
- Document: Provider selection and negotiation
- Issue: Multi-provider assembly semantics
- Tests: Cross-provider composition tests

---

### D5: Persona Versioning & Deprecation → **H.4**

**What was deferred:**
```python
# This is NOT part of H.2
persona > cognition Worker@1.0 {
    deprecation: {
        at_version: "1.1",
        replacement: "Worker@2.0",
        reason: "Use Worker@2.0 for better performance"
    }
}
```

**Reason:** Versioning policy and deprecation are **governance decisions**, handled in H.4.

**Why now?** H.2 focuses on inheritance within a single version. Version migration logic is H.4/H.5.

**Handoff to H.4:**
- Document: Version management policy
- Issue: Deprecation workflow
- Tests: Deprecation detection tests

---

### D6: Persona Metadata Encryption (PII Protection) → **GOV Branch**

**What was deferred:**
```python
# This is NOT part of H.2
persona Reviewer {
    model: "gpt-4",
    system_prompt: "Redacted",  # PII protection applied at GOV stage
    governance_tags: ["pii", "encrypted"],
}
```

**Reason:** PII protection and audit redaction are **governance concerns** (GOV branch), not persona inheritance.

**Why now?** H.2 is deterministic lowering. PII protection is auditing/compliance (parallel GOV branch).

**Handoff to GOV Branch:**
- Document: PII redaction patterns
- Issue: Governance audit sealing
- Tests: Redaction verification

---

### D7: Persona Metadata Async/Streaming → **Advanced Batch J**

**What was deferred:**
```python
# This is NOT part of H.2 (or even Batch I)
persona StreamingWorker {
    streaming: {
        enabled: true,
        buffer_size: 1024,
        flush_interval: 100,
    }
}
```

**Reason:** Streaming semantics require **runtime execution model** (Batch I) and **concurrency framework** (Batch J).

**Why now?** H.2 is deterministic lowering at compile time. Runtime execution model is Batch I+.

**Handoff to Batch J:**
- Document: Streaming execution semantics
- Issue: Async persona execution
- Tests: Streaming integration tests

---

## Cross-Reference Matrix

| Deferred Decision | Depends On | Blocking | Tranche |
|-------------------|-----------|----------|----------|
| D1: Scena overrides | H.2 complete | H.3 start | H.3 |
| D2: Semantic validation | H.2 complete | H.4 start | H.4 |
| D3: Cognition hydration | H.2 complete | Batch I | Batch I |
| D4: Multi-provider | H.2, H.3 complete | Batch J | Batch J |
| D5: Versioning policy | H.4 complete | H.5 | H.4/H.5 |
| D6: PII protection | H.2 complete | GOV | GOV |
| D7: Streaming | Batch I complete | Batch J | Batch J |
| D9: Registry unification | H.3 complete (optional) | Post-RC | H.4/Post-RC |

---

## How to Use This Document

### For Tranche Leads
1. **Before starting your tranche:** Check this log
2. **If you find a deferred decision:** Review the context and handoff guidance
3. **After implementing:** Update this log with new decisions made

### For Architecture Review
1. **Verify no scope creep:** Ensure deferred items weren't accidentally implemented
2. **Check dependencies:** Ensure deferred items don't block your work
3. **Track sequencing:** Use cross-reference matrix to plan parallel work

### For Future Reconciliation
1. **H.3 lead:** When starting H.3, review D1 (scena overrides)
2. **H.4 lead:** When starting H.4, review D2 (semantic validation) + D5 (versioning)
3. **Batch I lead:** When starting Batch I, review D3 (cognition hydration)
4. **Batch J lead:** When starting Batch J, review D4 (multi-provider)

---

## Status Tracking

| Decision | Status | Target Tranche | ETA |
|----------|--------|-----------------|-----|
| D1: Scena overrides | 📋 Planned | H.3 | Q4 2026 |
| D2: Semantic validation | 📋 Planned | H.4 | Q4 2026 |
| D3: Cognition hydration | 📋 Planned | Batch I | Q4 2026 |
| D4: Multi-provider | 📋 Planned | Batch J | Q1 2027 |
| D5: Versioning policy | 📋 Planned | H.4/H.5 | Q4 2026 |
| D6: PII protection | 📋 Planned | GOV | Q1 2027 |
| D7: Streaming | 📋 Planned | Batch J | Q1 2027 |
| D9: Registry unification | 📋 Planned | H.4/Post-RC | Q1 2027 |

---

## Notes for Next Tranches

### H.3 Scena Merge Semantics
- **Input:** Deferred decision D1 (scena-level persona overrides)
- **Design question:** Should scena overrides be additive or replace assembly personas?
- **Integration point:** ScenaIR.persona_overrides (new field)

### H.4 Governance Envelope
- **Input:** Deferred decisions D2 (semantic validation), D5 (versioning)
- **Design question:** How to represent semantic constraints in EffectiveIR?
- **Integration point:** EffectiveIR.governance_constraints (new field)

### Batch I Runtime Execution
- **Input:** Deferred decision D3 (cognition persona hydration)
- **Design question:** How to merge assembly metadata with cognition metadata at runtime?
- **Integration point:** Runtime executor cognition engine

### Batch J Distribution & Mesh
- **Input:** Deferred decisions D4 (multi-provider), D7 (streaming)
- **Design question:** How to negotiate provider capabilities across distributed mesh?
- **Integration point:** Registry consensus protocol

---

## Conclusion

Batch H.2 defers 7 significant features to maintain clean architectural layering. Each deferral is **intentional** and **documented**, not accidental or forgotten.

**Status:** ✅ **DEFERRED DECISIONS LOGGED AND TRACKED**

---

**Document maintained by:** Batch H.2 Tranche Lead  
**Last updated:** 2026-09-17  
**Review frequency:** Before each new tranche begins

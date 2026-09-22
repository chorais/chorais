# HITL-3 Batch H: Deferred Decisions Register

**Date Created:** 2026-09-17  
**Scope:** Decisions made in H.1, H.2, H.3 tranches that are intentionally deferred to future phases  
**Status:** Active reference document  
**Next Review:** When referenced tranches begin

---

## Overview

This document records architectural and implementation decisions that were **deliberately chosen to be deferred** from earlier tranches to maintain tranche focus and preserve scope boundaries.

**Key Principle:** Each tranche handles its layer of the ECOS lowering pipeline. Deferring decisions means:
- ✅ Decision is **understood** and **articulated**
- ✅ Design is **clear** (not abandoned)
- ✅ Implementation is **scheduled** for future tranche
- ✅ Current tranche remains **focused** and **minimal**

---

## H.1 Deferred Decisions

### D-H1-001: Default Metadata Injection Point
**Decision:** Apply defaults only if missing; full default system deferred  
**Reason:** H.1 is Assembly → Scena lowering. Default injection is semantic (H.2+).  
**Deferred To:** H.2 (persona metadata normalization) + H.4 (governance envelope)  
**Implementation Notes:**
- H.1 scaffolds `defaults_applied` field in AssemblyIR
- H.2 implements `normalize_metadata()` with default injection
- H.4 may expand to registry-based org policies
**Reference:** [BATCH-H.1-ASSEMBLY-LOWERING.md](../BATCH-H.1-ASSEMBLY-LOWERING.md), line ~XXX

---

### D-H1-002: Registry Integration for Default Policies
**Decision:** Do NOT integrate registry in H.1; support local ~/.chorais in H.2+  
**Reason:** Registry API not stable; H.1 focuses on lowering, not registry  
**Deferred To:** H.2 (via `load_defaults_from_registry()`) or H.4 (governance)  
**Implementation Notes:**
- H.1 has no registry dependency
- H.2 will add `load_defaults_from_registry()` for ~/.chorais/defaults.json
- H.4 may add full registry API integration
**Status:** Scaffold in H.2; finalize in H.4

---

### D-H1-003: Semantic Type Validation
**Decision:** Do NOT validate metadata value semantics in H.1  
**Reason:** H.1 is structure (inheritance), not semantics (ranges, constraints)  
**Deferred To:** H.4 (governance envelope) or H.5 (runtime validation)  
**Implementation Notes:**
- H.1 accepts any type; no range checking
- H.2 detects type conflicts (int vs str); no range validation
- H.4 will implement strict validation (temperature: 0.0–1.0, max_tokens > 0)
**Reference:** Architectural Decision 0019 (Type Validation Strategy)

---

## H.2 Deferred Decisions

### D-H2-001: Scena-Level Persona Overrides
**Decision:** Do NOT implement persona overrides in H.2  
**Reason:** Overrides are scena merge semantics (H.3), not persona inheritance (H.2)  
**Deferred To:** H.3 (scena merge semantics)  
**Implementation Notes:**
- H.2 normalizes assembly personas
- H.2 attaches personas to scena
- H.3 will implement: `scena override { temperature: 0.7 }`
- H.3 will handle merging override with persona metadata
**Syntax (Future H.3):**
```chord
scena MainFlow {
  persona_override {
    temperature: 0.7
  }
}
```
**Reference:** H.2 Prompt, Section 6 (Persona → Scena Integration)

---

### D-H2-002: Multi-Parent Inheritance / Mixins
**Decision:** Support only single inheritance in H.2  
**Reason:** Single inheritance is sufficient for initial release; multi-parent adds complexity  
**Deferred To:** H.3+ (advanced persona composition)  
**Implementation Notes:**
- H.2 PersonaIR has `extends: Optional[str]` (single parent)
- Circular detection works for single inheritance
- Metadata merging is simple (child overrides parent)
- Future: Consider interface composition or mixin patterns
**Future Design (H.3+):**
```chord
persona Child implements ParentA, ParentB {
  # Mixin-style composition
}
```
**Status:** Out of scope for H.2; evaluate in H.3+ design phase

---

### D-H2-003: Metadata Key Registration Hook
**Decision:** Use static VALID_KEYS whitelist in H.2  
**Reason:** Simplicity; dynamic registration adds extensibility cost  
**Deferred To:** H.4 (governance extension) or H.5 (plugin system)  
**Implementation Notes:**
- H.2 has hardcoded VALID_KEYS set
- H.4 may add `MetadataKeyRegistry` class for plugin registration
- H.5+ may allow third-party metadata keys
**Current Whitelist (H.2):**
```python
VALID_KEYS = {
    "model", "temperature", "max_tokens", "top_p",
    "frequency_penalty", "presence_penalty", "system_prompt",
    "capabilities", "governance_tags", "provenance_tags"
}
```
**Future Hook (H.4+):**
```python
class MetadataKeyRegistry:
    @staticmethod
    def register_key(key: str, validator: Callable):
        """Allow H.4 governance or H.5 plugins to extend keys."""
```
**Status:** Design sketch; implement in H.4+

---

### D-H2-004: Determinism Audit Trail
**Decision:** Scaffold audit trail in H.2; do NOT emit full trail  
**Reason:** Audit trails are governance concern (H.4); H.2 focuses on determinism guarantee  
**Deferred To:** H.4 (governance envelope) or H.5 (observability)  
**Implementation Notes:**
- H.2 includes `audit_trail` parameter in `resolve_personas()` (optional, for testing)
- H.2 validates determinism via test (100 lowering cycles → identical output)
- H.4 will emit full audit trail in governance envelope
- H.5 may expose audit trail to observability dashboard
**Scaffold (H.2):**
```python
def resolve_personas(
    personas_dict: Dict[str, Dict[str, Any]],
    emit_audit_trail: bool = False,
) -> Dict[str, PersonaIR]:
    """
    If emit_audit_trail=True, return (personas_ir, audit_trail).
    Audit trail includes: inheritance resolution steps, conflicts detected, defaults applied.
    """
```
**Status:** Skeleton in H.2; full implementation in H.4

---

### D-H2-005: Persona Reference Validation from External Sources
**Decision:** Validate scena persona references only within assembly (H.2)  
**Reason:** External references (imports, registry) are scena merge concern (H.3)  
**Deferred To:** H.3 (scena merge semantics)  
**Implementation Notes:**
- H.2 validates: scena.persona_metadata keys ∈ assembly.personas keys
- H.3 will validate: external persona references (registry imports)
- H.3 will handle cross-assembly persona inheritance
**Current Scope (H.2):**
```python
# Validate persona reference is in assembly
for scena_name, scena_data in scenas_dict.items():
    for persona_name in scena_data.get("personas", {}).keys():
        if persona_name not in resolved_personas:
            raise PersonaResolutionError(f"Scena {scena_name} references unknown persona {persona_name}")
```
**Extended Scope (H.3):**
```python
# Validate external persona references
for persona_name, persona_data in personas_dict.items():
    if persona_data.get("extends"):
        parent = resolve_persona_ref(persona_data["extends"])  # May be external
```
**Status:** Local validation in H.2; external validation deferred to H.3

---

## H.3 Deferred Decisions (Placeholder)

*To be filled as H.3 implementation progresses.*

### D-H3-001: Scena Merge Strategy (TBD)
**Decision:** TBD during H.3 design phase  
**Reference:** HITL-3 Batch H.3 prompt (when available)

---

## H.4 Deferred Decisions (Placeholder)

*To be filled as H.4 implementation progresses.*

### D-H4-001: Governance Envelope Construct (TBD)
**Decision:** TBD during H.4 design phase  
**Reference:** HITL-3 Batch H.4 prompt (when available)

---

## Reference Deferred Decisions from Earlier Tranches (G.*)

### From Batch G.5: Timeout Semantics
**Status:** Complete (Batch G.5)  
**Reference:** [BATCH-G.5 docs](../BATCH-G.5/) (if exists)

### From Batch G.4: Aggregate Semantics
**Status:** Complete (Batch G.4)  
**Reference:** [BATCH-G.4 docs](../BATCH-G.4/) (if exists)

### From Batch G.3: Governance Metadata Schema
**Status:** Complete (Batch G.3)  
**Reference:** [BATCH-G.3 docs](../BATCH-G.3/) (if exists)

---

## How to Use This Document

### For Tech Leads
- Review "Deferred To:" field to plan which tranche will handle each decision
- Use this document to defend scope boundaries during implementation
- Reference this when stakeholders ask "Why isn't X implemented in Batch Y?"

### For Implementation Agents
- Check this document before implementing a feature outside your tranche
- If feature is deferred, reference the relevant D-H*-XXX decision ID
- Document new deferred decisions in this file before closing tranche

### For Release Planning
- Use deferred decisions to estimate future work
- Track dependencies between tranches (e.g., H.3 depends on H.2 defaults)
- Identify critical path items (e.g., must complete H.1 before H.2 before H.3)

---

## Status Legend

| Status | Meaning |
|--------|---------|
| **TBD** | Decision not yet made; awaiting tranche design phase |
| **Out of Scope** | Explicitly deferred; not planned for release |
| **Scaffold** | Skeleton implemented in current tranche; full in future |
| **Design Sketch** | Design documented; implementation deferred |
| **Active Reference** | Decision is actively used by current/next tranche |
| **Complete** | Decision implemented in past tranche; reference only |

---

## Decision Dependency Graph

```
H.1 Decisions
├─ D-H1-001: Defaults → H.2
├─ D-H1-002: Registry → H.2/H.4
└─ D-H1-003: Type Validation → H.4/H.5

H.2 Decisions
├─ D-H2-001: Scena Overrides → H.3
├─ D-H2-002: Multi-Parent → H.3+
├─ D-H2-003: Key Registry → H.4/H.5
├─ D-H2-004: Audit Trail → H.4/H.5
└─ D-H2-005: External Refs → H.3

H.3 Decisions (TBD)
├─ From D-H2-001 (Scena Overrides)
├─ From D-H2-005 (External Persona Refs)
└─ Scena Merge Strategy (new)

H.4 Decisions (TBD)
├─ From D-H1-003 (Type Validation)
├─ From D-H2-003 (Metadata Key Registry)
├─ From D-H2-004 (Audit Trail)
└─ Governance Envelope Construction (new)
```

---

## Key Principles for Future Tranches

1. **Scope is Sacred:** Respect tranche boundaries. If feature belongs to H.3, don't add it in H.2.
2. **Dependencies are Explicit:** If your tranche depends on a deferred decision from an earlier tranche, verify it's complete first.
3. **Design is Clear, Implementation is Deferred:** Decisions are documented (not abandoned); implementation happens at the right time.
4. **Backward Compatibility:** Each tranche's changes must not break earlier tranches. Scaffold when needed.
5. **Documentation First:** If deferring a decision, document it here with clear "Deferred To" tranche and rationale.

---

**Document Owner:** Calum Shaw-MacKay (Tech Lead)  
**Last Updated:** 2026-09-17  
**Next Review:** Before H.3 begins  
**Status:** Active


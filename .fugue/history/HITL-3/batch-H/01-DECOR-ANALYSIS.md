# Batch H DECOR Analysis

**Analysis Date:** 2026-09-17  
**Phase:** Pre-Implementation Planning  
**Format:** Designs, Extensions, Constraints, Opportunities, Risks

---

## 🎨 DESIGNS

### D.1: Four-Layer Lowering Architecture

**Current State:**
- Layer 1 (Chord): High-level declarative syntax (Assembly, Persona, Scena)
- Layer 2 (IR): Normalized execution graph (StageIR, RouteIR, etc.)
- Layer 3 (EffectiveIR): Runtime-ready graph with governance envelope
- Layer 4 (Runtime): Execution engine (Batch I)

**Design Decision:**
Implement deterministic, order-preserving lowering that maintains metadata at each layer.

**Key Principles:**
1. **Single-pass lowering:** No multi-pass reconciliation needed
2. **Metadata preservation:** Every IR node carries forward Chord-level metadata (line numbers, source positions, governance decisions)
3. **Round-tripability:** EffectiveIR → Chord reconstruction should be semantically equivalent
4. **Immutability:** Each IR layer is frozen once constructed (no post-hoc modifications)

**Implementation Approach:**
```
Assembly → AssemblyIR → PersonaIR → ScenaIR → StageIR → EffectiveIR
           ↓           ↓           ↓         ↓         ↓
          Meta         Meta        Meta      Meta      Meta
         {owner,      {inherited, {merged,  {timing,  {governance,
          version}     refined}    resolved} conflict}  envelope}
```

**Tech Lead Concern:**
Verify that the existing IR builders (in `chord/ir/builder.py`) already support metadata threading. If not, this becomes a hidden scope expansion.

---

### D.2: Persona Inheritance Model

**Current State:**
Assembly may define personas. Scena uses personas. Need deterministic merging of persona metadata.

**Design Decision:**
Implement three-tier inheritance:
1. **Persona Definition:** Base metadata (reasoning modality, cognitive priorities, etc.)
2. **Persona Usage:** Local overrides (memory scope, execution profile)
3. **Persona Resolution:** Merged effective persona (base + overrides, conflict resolution)

**Example Scenario:**
```
persona > cognition Worker@1.0 { reasoning_modality: "step-by-step" }
assembly Main@1.0 { uses { persona Worker@1.0 as worker } }
scena > MyScena@1.0 { 
  uses { persona Worker@1.0 as w2 }  // Does this override or merge with assembly's Worker?
}
```

**Tech Lead Concern:**
Grammar already specifies persona usage at Assembly and Scena levels. But **merging semantics are undefined**. Need to clarify:
- Can a Scena override assembly-level persona bindings?
- Can a Scena extend persona definitions?
- What's the precedence order (Scena > Assembly > Global)?

This is a **semantic gap** that needs explicit design before H.2 implementation.

---

### D.3: Scena Merging & Conflict Resolution

**Current State:**
Multiple scenas may reference the same assembly. When lowering to IR, stages from different scenas may need to merge.

**Design Decision:**
Implement deterministic merge rules:
1. **Stage Deduplication:** If two scenas define identical stages, use one copy
2. **Stage Extension:** If stages differ only in metadata, merge metadata
3. **Stage Conflict:** If stages differ in logic, raise error with detailed diagnostics

**Example:**
```
scena > S1@1.0 {
  stage ProcessInput { tool file_read(...) goto Done }
  stage Done {}
}

scena > S2@1.0 {
  stage ProcessInput { tool json_validate(...) goto Done }  // CONFLICT!
  stage Done {}
}
```

**Tech Lead Concern:**
The prompt says "scena merging" but doesn't clarify **when** merging happens:
- During Assembly → Scena lowering? (multiple scenas per assembly?)
- During Scena → IR lowering? (scena composition?)
- During runtime? (dynamic scena selection?)

Need explicit **merge trigger** definition. Otherwise H.3 scope is ambiguous.

---

### D.4: Governance Envelope Construction

**Current State:**
Governance metadata is recorded at Chord level (governance block in persona/scena). Need to construct EffectiveIR-level governance envelope.

**Design Decision:**
Implement envelope construction with four layers:
1. **Global Governance:** From profile/posture declarations
2. **Persona Governance:** From persona definitions
3. **Scena Governance:** From scena declarations
4. **Effective Governance:** Merged envelope (global + persona + scena, conflict resolution)

**Conflict Resolution Order:**
```
Scena-level governance > Persona-level governance > Global governance
(later bindings override earlier bindings)
```

**Tech Lead Concern:**
Governance is currently **compile-time only** (not runtime-enforced). This design ensures metadata correctness but does NOT add runtime enforcement. That's Batch I scope.

Risk: If future Batch I tries to add runtime enforcement, will need to re-examine EffectiveIR structure. Recommend designing with future extensibility in mind (e.g., `governance_envelope.runtime_hooks` reserved field).

---

## 🔧 EXTENSIONS

### E.1: Expanding IR Node Types (DEFERRED)

**Current Constraint:** Cannot modify IR schema during Batch H.

**Future Extension (Batch J):**
IR nodes may need enrichment for advanced features:
- `TimeoutMetadata` node (currently just fields) → Full timeout scheduler integration
- `AggregateMetadata` node → Aggregation strategy customization
- `GovernanceEnvelope` node → Runtime policy hooks

**Tech Lead Note:**
Design EffectiveIR governance envelope with future expansion points (e.g., `reserved_fields` dict) so Batch J doesn't need IR schema changes.

---

### E.2: Persona Inheritance Depth (SCOPED)

**Current Model:** Single-level inheritance (persona definition → persona usage).

**Possible Extension (Batch H.2):**
Support transitive inheritance:
```
persona > BaseWorker@1.0 { reasoning_modality: "step-by-step" }
persona > SpecializedWorker@1.0 extends BaseWorker@1.0 { ... }
assembly Main@1.0 { uses { persona SpecializedWorker@1.0 } }
```

**Tech Lead Decision:**
Check if Chord grammar already supports persona inheritance syntax. If yes, implement deterministic merging. If no, **defer to future batch** (do not modify grammar in Batch H).

---

### E.3: Metadata Propagation Framework (INFRASTRUCTURE)

**Current State:** Metadata threading is manual (each IR builder copies forward).

**Possible Extension (Batch H.4+):**
Create metadata propagation framework:
```python
class MetadataEnvelope:
    source_location: SourceLocation
    governance_decisions: Dict[str, Any]
    timing_metadata: Dict[str, Any]
    persona_context: Dict[str, Any]
    # ...
```

Then all IR nodes automatically propagate metadata without manual threading.

**Tech Lead Decision:**
This is a **refactoring opportunity** but not required for Batch H. If time permits and risk is low, implement for cleaner codebase. Otherwise, document as "Batch J opportunity."

---

## 📌 CONSTRAINTS

### C.1: No Grammar Changes (HARD CONSTRAINT)

**Why:** Grammar stabilization was Batch G.6. Changing grammar now breaks all existing Chord files and requires parser regeneration.

**Implication:** All Assembly/Persona/Scena semantics must be expressible in current grammar.

**Verification Needed Before H.1:**
- Verify Assembly grammar supports all required metadata fields
- Verify Persona grammar supports inheritance syntax (if needed)
- Verify Scena grammar supports merge annotations (if needed)

**Tech Lead Action:** Create checklist of required grammar features. If any are missing, flag immediately—do not proceed with implementation.

---

### C.2: No IR Schema Changes (HARD CONSTRAINT)

**Why:** Changing IR schema breaks raising/lowering bidirectionality.

**Implication:** All lowering logic must work within existing StageIR, RouteIR, PersonaIR structures.

**Verification Needed Before H.1:**
- List all IR node types in current codebase
- Verify StageIR has all required fields (parallel_mode, timeout_ms, timeout_mode, aggregate_mode, with_blocks)
- If any are missing, this is a **blocker** for Batch H

**Tech Lead Action:** Audit `chord/ir/schema.py` (or equivalent) and create inventory of IR node fields. Cross-reference against Batch H requirements.

---

### C.3: Deterministic Lowering (SOFT CONSTRAINT)

**Why:** Non-deterministic lowering breaks reproducibility and complicates debugging.

**Implication:** Lowering rules must be order-independent or explicitly ordered.

**Example Problem:**
```python
# ❌ Non-deterministic: Order of dict iteration affects output
for persona in assembly.personas:
    apply_persona_rules(persona)  # If dict order changes, output differs

# ✓ Deterministic: Explicit ordering
for persona_name in sorted(assembly.personas.keys()):
    apply_persona_rules(assembly.personas[persona_name])
```

**Tech Lead Action:** Document lowering algorithm with explicit ordering at each step. Include test case that verifies determinism (e.g., run lowering twice, compare IR output bit-by-bit).

---

### C.4: Single-Node MVP Scope (SOFT CONSTRAINT)

**Why:** Distributed consensus and mesh reconciliation are Batch K+.

**Implication:** Lowering assumes single Chorais instance. No cluster-level persona merging, no federated governance envelope.

**Tech Lead Action:** Document that all lowering is local to single instance. Add TODO comments in code for future multi-node extensions.

---

## 💡 OPPORTUNITIES

### O.1: Unified Metadata Propagation

**Current State:** Metadata threading is manual and error-prone.

**Opportunity:** Implement metadata propagation framework (E.3) to simplify code and reduce bugs.

**Effort:** 1-2 days refactoring.

**Payoff:** Cleaner lowering code, fewer metadata loss bugs, easier to verify correctness.

**Recommendation:** Include in H.4 if time permits. Otherwise, document for future batch.

---

### O.2: Governance Policy Validation Framework

**Current State:** Governance is recorded but not validated.

**Opportunity:** Implement validation framework to catch governance conflicts early:
```python
validate_governance_envelope(
    global_gov=profile.governance,
    persona_gov=persona.governance,
    scena_gov=scena.governance,
    conflicts="fail_on_conflict"  # or "warn_on_conflict"
)
```

**Effort:** 2-3 days implementation + tests.

**Payoff:** Catch governance misconfigurations before runtime, better error messages.

**Recommendation:** Implement as part of H.4 or H.5 (round-trip validation). This provides immediate value.

---

### O.3: Round-Trip Audit Trail

**Current State:** Round-trip testing verifies semantic equivalence but doesn't trace transformations.

**Opportunity:** Implement audit trail for debugging:
```
Chord → IR: {transformed_stages: [...], merged_personas: [...], governance_decisions: [...]}
IR → EffectiveIR: {envelope_decisions: [...], metadata_enrichments: [...]}
EffectiveIR → Chord: {reconstructed_syntax: ..., divergence: ...}
```

**Effort:** 3-4 days implementation.

**Payoff:** Easier debugging of lowering bugs, helps identify non-determinism.

**Recommendation:** Implement in H.5 (round-trip validation). High value for quality assurance.

---

### O.4: Persona Inheritance Depth Support

**Current State:** Single-level persona inheritance (if supported).

**Opportunity:** Support transitive inheritance (persona extends persona) for code reuse.

**Constraint:** Must not modify grammar.

**Approach:** If inheritance syntax already exists in grammar, implement deterministic merge rules. If not, defer to future batch.

**Tech Lead Action:** Check grammar in H.1. If inheritance syntax exists, prioritize implementation.

---

## 🚨 RISKS

### R.1: Metadata Loss During Lowering (HIGH RISK)

**Risk:** Governance metadata, line numbers, or persona context lost during lowering → round-trip failures.

**Probability:** High (common error in multi-layer transformations).

**Impact:** Breaking change (round-trip guarantee violated).

**Mitigation:**
1. Create metadata propagation checklist (O.1)
2. Add assertion in round-trip tests: `assert Chord == roundtrip(Chord)`
3. Add metadata audit trail (O.3)
4. Code review with focus on metadata threading

**Tech Lead Action:** Create detailed metadata propagation specification before H.1 starts.

---

### R.2: Semantic Ambiguity in Scena Merging (MEDIUM RISK)

**Risk:** Scena merge semantics unclear → implementation mismatch between H.3 and usage.

**Probability:** Medium (lack of design specification).

**Impact:** Breaking change (scena lowering behavior changes across batches).

**Current Gap:**
- When do scenas merge? (during assembly → scena lowering? during scena composition?)
- How are conflicts resolved? (error? override? merge?)
- Can scenas extend each other?

**Mitigation:**
1. **Design clarity:** Write D.3 specification before H.3 starts
2. **Test-driven design:** Create test cases that define expected behavior
3. **Review:** Tech lead reviews specification with GC before implementation

**Tech Lead Action:** Schedule design review session for D.3 before H.3 implementation. Have GC present specific scena merge scenarios.

---

### R.3: Persona Inheritance Ambiguity (MEDIUM RISK)

**Risk:** Persona inheritance semantics unclear → wrong merging behavior.

**Probability:** Medium (similar to R.2).

**Impact:** Incorrect governance, security implications.

**Current Gap:**
- Grammar support for inheritance unknown
- Merge precedence order unclear (Scena > Assembly > Global?)
- Conflict resolution strategy undefined

**Mitigation:**
1. **Grammar audit:** Verify inheritance syntax in H.1
2. **Specification:** Write D.2 before H.2 starts
3. **Conflict handling:** Define explicit conflict resolution algorithm

**Tech Lead Action:** Create persona inheritance design spec (D.2 extension) before H.2. Include conflict scenarios and expected outcomes.

---

### R.4: Round-Trip Non-Equivalence (HIGH RISK)

**Risk:** Chord → IR → EffectiveIR → Chord produces different semantics.

**Probability:** High (easy to introduce subtle divergences).

**Impact:** Blocking issue (fails H.5 acceptance criteria).

**Specific Risk Areas:**
1. Stage deduplication (H.3) → raise() reconstructs duplicated stages
2. Metadata loss → reconstructed Chord missing governance
3. Persona merging → reconstructed Chord has different persona bindings
4. Timeout/aggregate enrichment → reconstructed Chord has different qualifiers

**Mitigation:**
1. **Test-driven validation:** Create round-trip tests for each sub-tranche
2. **Audit trail:** Implement O.3 (transformation audit trail)
3. **Golden files:** Create golden round-trip examples in H.5
4. **Aggressive testing:** Run `chord-sanity` and `chord-test-all` continuously

**Tech Lead Action:** Create round-trip test harness before H.1. Make it a blocker for each sub-tranche completion.

---

### R.5: Governance Envelope Complexity (MEDIUM RISK)

**Risk:** Governance envelope construction becomes complex → bugs in conflict resolution.

**Probability:** Medium (multiple governance sources = complexity).

**Impact:** Incorrect governance metadata in EffectiveIR.

**Mitigation:**
1. **Simple specification:** Write D.4 with explicit precedence order (no ambiguity)
2. **Test coverage:** Create test cases for each conflict scenario
3. **Validation framework:** Implement O.2 (governance validation)
4. **Code review:** Focus review on conflict resolution logic

**Tech Lead Action:** Keep D.4 specification simple and explicit. Avoid complex conflict resolution strategies in Batch H (defer to Batch I if needed).

---

### R.6: Implementation Scope Creep (LOW RISK, PREVENTABLE)

**Risk:** GC adds features beyond Batch H scope (new IR nodes, runtime semantics, etc.).

**Probability:** Low (clear constraints documented).

**Impact:** Extends timeline, breaks separation of concerns.

**Mitigation:**
1. **Constraint enforcement:** Include constraint checklist in code review
2. **Scope gate:** Make H.6 acceptance criteria strict (zero constraint violations)
3. **Regular sync:** Tech lead syncs with GC bi-weekly to catch scope drift early

**Tech Lead Action:** Create constraint enforcement checklist for code review.

---

## 📋 Pre-Implementation Checklist

Before GC begins H.1:

- [ ] **Stability Verification (Section 3 of opening prompt)**
  - [ ] Grammar stability confirmed (stage item ordering, qualifier parsing, timeout clause parsing)
  - [ ] AST stability confirmed (all qualifier ASTs present, no fallback logic)
  - [ ] IR stability confirmed (StageIR has all required fields)
  - [ ] Raising stability confirmed (all qualifiers can be reconstructed)
  - [ ] Round-trip stability confirmed (Chord → IR → Chord equivalence)
  - [ ] Backward compatibility confirmed (existing Chord files parse correctly)

- [ ] **Design Specifications Complete**
  - [ ] D.1: Four-layer lowering architecture (completed above)
  - [ ] D.2: Persona inheritance model (extend above, clarify merge rules)
  - [ ] D.3: Scena merging semantics (define merge triggers and conflict resolution)
  - [ ] D.4: Governance envelope construction (define conflict precedence order)

- [ ] **Grammar/IR Audit**
  - [ ] Inventory of Assembly grammar features
  - [ ] Inventory of Persona grammar features (check inheritance syntax)
  - [ ] Inventory of Scena grammar features (check merge annotations)
  - [ ] Inventory of IR node types and fields

- [ ] **Test Infrastructure**
  - [ ] Round-trip test harness created
  - [ ] Determinism test harness created
  - [ ] Governance validation test harness created

- [ ] **Risk Mitigation Plan**
  - [ ] Metadata propagation specification
  - [ ] Scena merge specification (R.2 mitigation)
  - [ ] Persona inheritance specification (R.3 mitigation)
  - [ ] Audit trail logging framework (O.3)

---

## 🎯 Tech Lead Recommendations

### Immediate Actions (This Week)

1. **Schedule Design Review (2 hours)**
   - Review D.1, D.2, D.3, D.4 specifications
   - Identify missing clarity in persona inheritance and scena merging
   - Get alignment on conflict resolution strategy

2. **Stability Audit (4 hours)**
   - Verify all grammar, AST, IR, raising requirements from opening prompt
   - Create inventory of existing structures
   - Identify any blockers before H.1 starts

3. **Test Infrastructure Setup (3 hours)**
   - Create round-trip test harness
   - Create determinism test harness
   - Integrate with `chord-test-all`

### Before H.1 Implementation (Next Week)

4. **Finalize Specifications**
   - Incorporate design review feedback into D.1–D.4
   - Create detailed persona inheritance merge algorithm
   - Create detailed scena merge algorithm
   - Document governance conflict precedence

5. **Risk Mitigation**
   - Implement metadata propagation framework (E.1 or simple checklist)
   - Implement governance validation framework (O.2)
   - Create golden test files for round-trip validation

### During Implementation (H.1–H.6)

6. **Quality Gates**
   - All code changes must pass constraint checklist
   - All sub-tranches must pass round-trip tests
   - All sub-tranches must pass `chord-sanity` and `chord-test-all`

7. **Risk Management**
   - Bi-weekly sync with GC to identify scope drift
   - Aggressive round-trip testing (run on every commit)
   - Early detection of metadata loss bugs

---

## 🏁 Success Criteria

Batch H is **complete and successful** when:

1. ✅ All six sub-tranches (H.1–H.6) complete without constraint violations
2. ✅ All acceptance criteria met (deterministic lowering, round-trip equivalence, etc.)
3. ✅ All test requirements satisfied (99%+ pass rate, `chord-sanity` clean)
4. ✅ All documentation deliverables produced (6 specification docs + session log)
5. ✅ Zero breaking changes to existing Chord files
6. ✅ Tech lead confirms readiness to hand off to Batch I

---

**Next Step:** Tech lead + GC schedule design review to finalize D.1–D.4 specifications.

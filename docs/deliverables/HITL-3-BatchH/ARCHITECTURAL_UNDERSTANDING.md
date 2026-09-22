# Architectural Understanding: Chorais HITL-3 Framework
## Summary of ECOS, GOV, RC, and Batch H Dependencies

**Date:** 2026-09-17  
**Purpose:** Record architectural clarity before Batch H.1 begins  
**Audience:** Tech leads, future reviewers

---

## 1. The Three RC-0 Branches (ECOS, GOV, DX)

### ECOS (Ecosystem Expansion) — v1.0 Gate Opener
**What it does:** Expands provider breadth (memory, storage, database, vector, message) while embedding governance and provenance contracts into every extension.

**Scope (v1.0):**
- 5+ new provider types with full governance contracts
- Plugin interface updates (reconnect, backoff, identity hooks)
- Registry metadata schema and versioning
- Version pinning at EffectiveIR layer for deterministic replay

**Scope (v1.1+):**
- Distributed registry consensus, federation, multi-node coordination
- Provider mesh, service discovery, load balancing

**Dependencies on Batch H:**
- EffectiveIR layer must be stable and metadata-preserving
- Provider versioning must be serializable at IR layer
- Scena acceptance gates must work (for version sealing at ingress)

**Key insight:** ECOS is NOT distributed in v1.0. It's single-node, versioned, auditable providers.

---

### GOV (Governance Integration) — v1.0 Trust Layer
**What it does:** Hardens audit, security, compliance, and trust. Makes replays cryptographically verifiable, tampering detectable, and governance decisions auditable.

**Scope (v1.0):**
- Audit log sealing (immutable, tamper-evident)
- Cryptographic identity and signature verification for providers
- Replay determinism validation (hash chain verification)
- Least-privilege capability boundaries (single-node)
- Governance API surface (`runtime.audit.*`, `runtime.security.*`, `runtime.determinism.*`)
- Provider/tool version pinning at EffectiveIR layer

**Scope (v1.1+):**
- Real-time policy enforcement (currently compile-time only)
- Distributed governance decisions (coordination, consensus)
- Advanced identity/PKI systems

**Dependencies on Batch H:**
- Effective IR metadata layer must be complete (governance envelope construction)
- Provider versioning visible in IR (to validate replay versions)
- Scena acceptance semantics (to enforce governance gates at ingress)

**Key insight:** GOV is verification-focused in v1.0, not real-time enforcement.

---

### DX (Developer Experience) — v1.0 Usability Layer
**What it does:** Makes Chorais discoverable and debuggable without compromising governance or determinism.

**Scope (v1.0):**
- Chord VS Code extension with LSP, syntax highlighting, diagnostics
- Interactive debugger (breakpoints, step-through, variable inspection)
- Trace viewer and replay evaluator
- CLI tools (`chord test --determinism`, `chord audit --trace`, etc.)
- Full error code taxonomy integrated into output
- Presence dashboard with governance visibility

**Scope (v1.1+):**
- Distributed debugger (multi-node trace inspection)
- Visual workflow builder (UI-based scena composition)
- Advanced profiling and optimization tooling

**Dependencies on Batch H:**
- IR structure must be stable and navigable
- Determinism properties must be documented and testable
- Provider/persona resolution working (to surface in debugger)

**Key insight:** DX is single-node debuggability in v1.0, not distributed tooling.

---

## 2. Batch H — The Prerequisite Foundation

### Why Batch H Gates Everything

```
Every downstream capability depends on correct lowering:
- ECOS version pinning needs EffectiveIR metadata layer (Batch H builds this)
- GOV audit seals need provider versions sealed at ingress (Batch H enables this)
- DX debugger needs navigable IR structure (Batch H provides this)
```

**Batch H is not optional. It's blocking.**

### What Batch H Delivers

1. **Assembly → Scena Lowering**
   - Assembly grammar, AST, inheritance rules
   - Persona resolution and merging
   - Metadata propagation through lowering chain

2. **Scena → IR → EffectiveIR Lowering**
   - Stage merging and conflict resolution
   - Deterministic ordering of all collections
   - Round-trip equivalence (semantic, not textual)

3. **Governance Envelope Construction**
   - Metadata sealing at EffectiveIR layer
   - Provider/version capture for replay validation
   - Audit hooks for GOV to plug into

4. **Backward Compatibility**
   - All CIET-era Chord files must parse/lower correctly
   - Zero grammar changes, zero IR schema breaking changes
   - Sanity utilities passing on all test fixtures

### What Batch H Does NOT Do

- ❌ Does NOT implement ECOS providers
- ❌ Does NOT implement GOV audit seals
- ❌ Does NOT build DX IDE/debugger
- ❌ Does NOT add distributed features
- ❌ Does NOT change grammar (Batch G already did)

### Success Criteria

✅ Deterministic Assembly → Scena → IR → EffectiveIR lowering  
✅ Full backward compatibility (all existing Chord files parse/lower correctly)  
✅ Zero grammar changes  
✅ Zero breaking changes to IR schema  
✅ All sanity utilities pass (`chord-sanity`, `chord-test-all`)  
✅ Metadata preservation and governance envelope construction  

---

## 3. The Release Sequence

```
CIET-2.10 (Core Runtime) [✅ Complete]
├─ Single-node deterministic execution
├─ Frozen API surface
├─ Error taxonomy
└─ Registry MVP

HITL-1.0.0 (Human-in-the-Loop) [🔄 In Progress]
├─ Batch G: Concurrency semantics [✅ Complete]
├─ Batch H: Assembly→Scena→IR→EffectiveIR lowering [🔄 Now]
├─ Batch I: Runtime execution [📋 Future]
└─ Batch J: Advanced concurrency [📋 Future]

RC-0 Phase (Pre-Release) [📋 Future]
├─ ECOS: Ecosystem expansion (5+ providers)
├─ GOV: Governance integration (audit, sealing, signing)
├─ DX: Developer experience (IDE, debugger, CLI)
└─ Integration tests + stabilization

RC-1.0.0 (Release Candidate) [📋 After RC-0 Phase]
└─ Stable, enterprise-ready, single-node Chorais 1.0

v1.1+ (Future Releases)
├─ Distributed registry and consensus (ECOS expansion)
├─ Real-time governance enforcement (GOV expansion)
├─ Cognition engine integration
├─ HITL framework (approval workflows)
└─ Advanced distributed and mesh features
```

---

## 4. How Branches Consume Batch H Output

### Batch H → ECOS Flow

**Batch H provides:**
- Scena merging semantics (for persona inheritance across scenas)
- Effective IR governance envelope (where versions get sealed)
- Deterministic lowering rules (so provider versions are reproducible)

**ECOS consumes this to:**
- Define provider metadata at Effective IR layer
- Version all new providers deterministically
- Ensure version pinning happens at scena acceptance time
- Make provider selection reproducible (same inputs → same version)

**ECOS doesn't need to:** Re-implement lowering. Batch H does it.

---

### Batch H → GOV Flow

**Batch H provides:**
- Effective IR layer with sealed metadata
- Governance envelope structure (audit checkpoints, versioning hooks)
- IR schema capturing all lowering decisions

**GOV consumes this to:**
- Audit all provider/version selections via Effective IR metadata
- Verify replays use same versions (by checking sealed IR)
- Detect divergence (hash IR, compare against replay)
- Enforce capability boundaries via governance envelope

**GOV doesn't need to:** Re-implement versioning. Batch H captures it.

---

### Batch H → DX Flow

**Batch H provides:**
- IR structure that's navigable and inspectable
- Lowering diagnostics (what failed, why, at what stage)
- Metadata preserved through lowering (for trace visibility)

**DX consumes this to:**
- Show lowering steps in debugger
- Trace execution back to source (scena → IR → EffectiveIR → runtime)
- Display version information in error messages
- Validate determinism by comparing IR between runs

**DX doesn't need to:** Re-implement IR. Batch H provides it.

---

## 5. DECOR Analysis Summary for Batch H

### Critical Design Questions (Must Answer H.1–H.4)

1. **Assembly Inheritance Model**
   - Can assemblies inherit from other assemblies?
   - What metadata is inherited vs. overridden?
   - How does this interact with scena-level overrides?

2. **Scena Merging Conflict Resolution**
   - When both scenas define the same stage, what happens?
   - Can stages be removed or only extended?
   - Is there a "first-wins," error-on-conflict, or override strategy?

3. **Governance Envelope Structure**
   - What metadata gets sealed at EffectiveIR?
   - When does sealing happen (ingress, lowering, runtime)?
   - What's the format (metadata dict, version cache, audit hook registry)?

4. **Round-Trip Equivalence**
   - Textual identity or semantic equivalence?
   - What information is intentionally lost (formatting, comments)?
   - How do we prove round-trip correctness in tests?

### Critical Risks (Mitigations in Place)

| Risk | Mitigation |
|------|-----------|
| Round-trip lossy → divergence | Accept semantic equivalence, test semantics not syntax |
| Persona conflicts → binding breaks | Define clear conflict resolution rules |
| Metadata explosion → storage issues | Be selective about what gets sealed; compress |
| Synthetic tests → hidden bugs | H.5 must use real wired tests, not mocks |
| Sanity tool gaps → blocker later | Fix `chord-sanity` as part of H.5 |
| Grammar drift → unclear errors | Reconcile EBNF ↔ ANTLR4; improve error messages |

### Key Opportunities

1. **Governance Hook Scaffolding** — Pre-design envelope so GOV doesn't retrofit
2. **Provider Versioning Infrastructure** — Build extensible, pluggable
3. **Metadata Sealing Groundwork** — Prepare for GOV's audit seals
4. **Replay Validation Infrastructure** — Design IR to be hashable

---

## 6. Timeline & Sequencing

### Batch H Timeline (4–6 weeks)

| Phase | Duration | Blocker? | Depends On |
|-------|----------|----------|-----------|
| **H.1: Assembly** | 5–7 days | No | CIET complete |
| **H.2: Persona** | 5–7 days | No | H.1 done |
| **H.3: Scena Merge** | 5–7 days | No | H.2 done |
| **H.4: EffectiveIR** | 5–7 days | Yes | H.3 done |
| **H.5: Round-Trip** | 5–7 days | Yes | H.4 done |
| **H.6: Completion** | 2–3 days | No | H.5 done |

**Critical path:** H.4 → H.5 (must get governance envelope right before integration tests)

### Post-Batch H Timeline (Estimated)

```
H.6 Complete (late October 2026)
  ↓
ECOS Design Kickoff (mid-October, parallel with H.5)
  ↓ [ECOS design identifies provider/plugin contract gaps]
  
GOV Design Kickoff (late October, after ECOS design)
  ↓ [GOV design ensures contracts include governance hooks]
  
ECOS Implementation (6–8 weeks, parallel with GOV)
  ↓
GOV Implementation (6–8 weeks, parallel with ECOS)
  ↓
DX Implementation (4–6 weeks, can overlap, depends on stable contracts)
  ↓
Integration Testing (3–4 weeks)
  ↓
RC Stabilization (2–3 weeks)
  ↓
RC-0 Release (Q4 2026, estimated end of year)
```

**Key insight:** Batch H on schedule = everything downstream on schedule.

---

## 7. v1.0 vs v1.1+ Scope

### v1.0 (Post-RC): Single-Node, Audit-Ready

✅ **WILL HAVE:**
- Single-node deterministic execution with frozen API
- Assembly → Scena → IR → EffectiveIR lowering (Batch H)
- 5+ built-in providers with version pinning (ECOS)
- Audit log sealing, replays verifiable, tamper detection (GOV)
- VS Code IDE, debugger, CLI tools (DX)
- Full error taxonomy, governance visibility
- 1000+ replay cycles with zero drift validated

❌ **WILL NOT HAVE:**
- Distributed registry consensus or federation
- Real-time governance enforcement (compile-time only)
- Cognition engine (stubbed for now)
- HITL framework (approval workflows)
- Advanced concurrency features (Batch J)
- Visual workflow builder or mesh tooling

### v1.1+ (Post-v1.0): Distributed & Extensible

🔮 **FUTURE:**
- Distributed registry replication and consensus
- Multi-node scena coordination and state management
- Real-time policy enforcement at runtime
- Cognition engine full implementation
- HITL manual approval workflows
- Advanced concurrency patterns (Batch J features)
- Provider mesh and service discovery

---

## 8. Open Questions Requiring Clarification

**Before H.1 begins, need answers to:**

1. **Default Scena Behavior**
   - Should missing `scena` declarations auto-fill with a default?
   - Or should `chord-sanity` catch and give clear error guidance?

2. **Persona Qualifier Composability**
   - Can personas have multiple qualifiers (e.g., `persona > cognition specialist routing`)?
   - Or just single qualifiers?

3. **Provider Binding Scope**
   - Where are providers bound: assembly, scena, or stage level?
   - Can lower levels override upper-level bindings?

4. **Timeout Keyword Conflict**
   - `timeout` is now reserved (from Batch G concurrency semantics)
   - Should old Chord files using `timeout` as field name get a migration path?
   - Or is this acceptable breakage (with clear upgrade path documented)?

---

## 9. Known Issues to Address (H.5 Sprint)

### 1. chord-sanity Default Scena Detection
**Problem:** Parse error "not a scena declaration" is vague  
**Expected:** Either auto-fill default scena or give clear guidance  
**Action:** Investigate lowering behavior; fix error message in H.5

### 2. Parser Grammar Drift (EBNF ↔ ANTLR4)
**Problem:** Spec drifting from grammar; Batch G made it worse  
**Example:** `timeout` keyword conflict breaks old Chord files  
**Action:** Reconcile EBNF ↔ ANTLR4 in H.5; regenerate parser if needed

### 3. Parse Error Messages Lack Context
**Problem:** `"mismatched input near 'timeout' expected '[', '}'"` doesn't explain why  
**Action:** Improve error context (line, column, grammar rule, suggestions)

### 4. Test Coverage is 90% Synthetic
**Problem:** RC audit found tests are mostly mocked/builder-pattern, not real  
**Action:** H.5 must convert high-risk synthetic tests to real wired tests

---

## 10. Success Metrics for Batch H

### Code Quality
- ✅ Zero grammar changes from CIET baseline
- ✅ Zero breaking changes to IR schema
- ✅ All lowering deterministic (provably identical output for same input)
- ✅ Backward compatibility: all CIET Chord files parse/lower correctly

### Test Coverage
- ✅ `chord-sanity tests/` passes 100%
- ✅ `chord-test-all` passes 100%
- ✅ Real wired tests for lowering (not synthetic mocks)
- ✅ Round-trip tests validate semantic equivalence

### Documentation
- ✅ Assembly semantics documented
- ✅ Persona inheritance rules documented
- ✅ Scena merging semantics documented
- ✅ Governance envelope structure documented
- ✅ No ambiguity in specifications

### Readiness for ECOS
- ✅ EffectiveIR metadata layer stable
- ✅ Provider versioning serializable
- ✅ Scena acceptance gates working
- ✅ Governance hooks in place (no retrofitting needed)

---

## 11. Architectural Principles for Batch H

### Principle 1: Determinism First
All lowering must be deterministic. No randomization, no ordering ambiguities. Same input → same output, always. This enables ECOS versioning and GOV replay validation.

### Principle 2: Metadata Preservation
All decisions made during lowering must flow through to EffectiveIR. Nothing should be silently dropped. This enables GOV auditing and DX debugging.

### Principle 3: Backward Compatibility
No breaking changes to existing Chord files or IR schema. Migration paths for any language changes (e.g., `timeout` keyword). Existing tests must keep passing.

### Principle 4: Single-Node MVP
Batch H assumes single workspace, single runtime instance. Distributed features deferred to v1.1+. Don't over-engineer for distribution yet.

### Principle 5: Governance-Ready Architecture
Batch H should pre-design governance envelope structure so GOV implementation doesn't retrofit hooks. Make sealing points explicit and extensible.

### Principle 6: Real Tests, Not Synthetic
H.5 tests must call actual lowering, not mock outputs. Real wired tests catch bugs that synthetic tests hide. These are critical for RC confidence.

---

## 12. Readiness Assessment

### ✅ Ready to Begin Batch H.1

**Preconditions met:**
- [x] CIET-2.10 complete and stable
- [x] Batch G complete and verified
- [x] Chord grammar frozen (no more BATCH-G changes)
- [x] Core runtime API frozen
- [x] Error taxonomy finalized
- [x] DECOR analysis complete
- [x] Session log in place

**Known blockers identified and plans in place:**
- [x] Grammar drift: Will reconcile in H.5
- [x] Synthetic tests: Will convert in H.5
- [x] Sanity tools: Will fix in H.5
- [x] Parse errors: Will improve in H.5

**Architecture clarity achieved:**
- [x] ECOS/GOV/DX vision documented
- [x] Batch H dependencies mapped
- [x] Success criteria defined
- [x] Timeline estimated
- [x] DECOR risks identified and mitigated

**Handoff documentation ready:**
- [x] `BRANCH_VISION_AND_DEPENDENCIES.md` — Strategic overview
- [x] `HITL-3-BATCH-H-SESSION-LOG.md` — Opening context
- [x] This document — Architectural understanding

---

## 13. Next Steps

### Immediate (Before H.1 Begins)
1. **Review:** Read this document + BRANCH_VISION_AND_DEPENDENCIES.md
2. **Clarify:** Answer 8 open questions (section 8)
3. **Prepare:** Have Chord files and test suite ready

### H.1 Kickoff
1. **Design:** Assembly grammar, inheritance rules, lowering semantics
2. **Implement:** Assembly AST, lowering functions, test suite
3. **Validate:** All CIET Chord files parse/lower correctly

### Weekly Checkpoints
- Blockers identified and escalated
- DECOR risks monitored
- Timeline adjusted if needed
- Documentation updated

---

**Document Status:** Reference Architecture  
**Prepared By:** Tech Lead (Calum)  
**Audience:** Batch H team, future reviewers  
**Date:** 2026-09-17

---

## Appendix: Glossary

| Term | Definition |
|------|-----------|
| **Batch H** | Assembly→Scena→IR→EffectiveIR lowering pipeline (HITL-3) |
| **ECOS** | Ecosystem expansion: 5+ providers, plugin architecture, versioning (post-RC) |
| **GOV** | Governance integration: audit, sealing, signatures, compliance (post-RC) |
| **DX** | Developer experience: IDE, debugger, CLI, observability (post-RC) |
| **RC-0** | Release Candidate 0: first stable release after ECOS/GOV/DX |
| **EffectiveIR** | Canonical runtime representation; ingress point for determinism sealing |
| **Lowering** | Transformation: Assembly → Scena → IR → EffectiveIR |
| **Governance Envelope** | Metadata structure capturing versioning, audit hooks, sealing points |
| **Round-Trip** | Transformation: Chord → IR → EffectiveIR → IR → Chord (semantic equivalence) |
| **Determinism** | Property: identical inputs + versions = identical outputs, always |
| **Provenance** | Chain-of-custody: what ran, when, by whom, why |
| **Versioning** | SemVer for personas, providers, tools, scenas; locked at EffectiveIR |


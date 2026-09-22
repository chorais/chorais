# Chorais Branch Vision & Dependencies
## Strategic Clarification for ECOS, GOV, RC, and Batch H Integration

**Date:** 2026-09-17  
**Audience:** Chorais maintainers, Batch H team leads  
**Status:** Reference Document for Architectural Alignment

---

## Executive Summary

Chorais is moving through three parallel post-core phases (ECOS, GOV, DX) on a path to Release Candidate (RC-0). **Batch H is the prerequisite foundation** that must stabilize *before* ECOS/GOV/DX design can proceed. This document clarifies:

1. **What Batch H delivers** and why it gates RC
2. **What ECOS, GOV, and DX represent** (vision, not implementation)
3. **How they depend on Batch H**
4. **The RC decision point** and what "RC-ready" means
5. **DECOR analysis** for Batch H (Designs, Extensions, Constraints, Opportunities, Risks)

---

## Part 1: Batch H — The Lowering Foundation

### What Batch H Is
Batch H implements the **Assembly → Scena → IR → EffectiveIR lowering pipeline**—the transformation that converts high-level Chord declarations into runtime-ready intermediate representations.

### Why Batch H Gates RC
Every downstream capability depends on correct lowering:
- **ECOS providers** must be versioned at the EffectiveIR layer (Batch H delivers this)
- **GOV audit seals** must lock provider/tool versions at scena ingress (Batch H enables this)
- **DX debugger** must trace execution through correctly-lowered IR (Batch H must work first)

**Batch H is not optional.** It's the prerequisite for all RC work.

### Batch H Deliverables (H.1–H.6)
1. **H.1:** Assembly grammar + lowering rules
2. **H.2:** Persona grammar + inheritance model
3. **H.3:** Scena merging semantics
4. **H.4:** EffectiveIR governance envelope construction
5. **H.5:** Round-trip validation + test suite passing
6. **H.6:** Completion summary + handoff to Batch I

### Batch H Success Criteria
- Deterministic Assembly → Scena → IR → EffectiveIR lowering
- Full backward compatibility (all existing Chord files parse/lower correctly)
- Zero grammar changes
- Zero breaking changes to IR schema
- All sanity utilities pass (`chord-sanity`, `chord-test-all`)
- Metadata preservation and governance envelope construction

---

## Part 2: ECOS, GOV, DX — The RC-0 Branches

### The Three Branches (High-Level Vision)

```
CIET (Core Runtime) [Complete]
    ↓
Batch H (Assembly→Scena→IR→EffectiveIR Lowering) [In Progress]
    ↓
┌───────────────────────────────────────────────────────┐
│                    RC-0 Path                          │
├─────────────┬──────────────────┬──────────────────────┤
│   ECOS      │      GOV         │       DX             │
│ (Ecosystem) │  (Governance)    │ (Developer Exp.)     │
└─────────────┴──────────────────┴──────────────────────┘
    ↓              ↓                    ↓
Integration Tests (all 3 branches)
    ↓
RC-0 Stabilization
    ↓
Chorais 1.0 RC Released
```

### Branch 1: ECOS (Ecosystem Expansion)

**Vision:** Expand provider/plugin breadth while ensuring all extensions follow governance and provenance contracts.

**What It Is:**
- 5+ new provider types (memory, storage, database, vector, message)
- Plugin interface updates with reconnect/backoff/identity hooks
- Registry metadata schema and versioning
- Version pinning at EffectiveIR layer for deterministic replay

**What It IS NOT:**
- It is NOT a complete distributed system (that's v1.1+)
- It is NOT runtime governance enforcement (that's GOV)
- It is NOT IDE tooling (that's DX)

**Dependencies on Batch H:**
- **MUST HAVE:** EffectiveIR layer stable and metadata-preserving
- **MUST HAVE:** Provider versioning serializable at Effective IR layer
- **MUST HAVE:** Scena acceptance gates (to seal versions at ingress)

**When ECOS Completes:**
- System has 5+ built-in provider types
- All providers follow governance contracts
- Version pinning works at Effective IR layer

**Key Design Question:** Which 5 provider types to prioritize?

---

### Branch 2: GOV (Governance Integration)

**Vision:** Knit together audit, security, compliance, and trust into a cohesive runtime layer.

**What It Is:**
- Audit log sealing (immutable, tamper-evident)
- Cryptographic identity and signature verification
- Replay determinism validation (hash chain verification)
- Least-privilege capability boundaries
- Governance API surface (`runtime.audit.*`, `runtime.security.*`, `runtime.determinism.*`)

**What It IS NOT:**
- It is NOT a complete identity/PKI system (that's v2+)
- It is NOT distributed governance (that's ECOS-GOV integration, post-RC)
- It is NOT real-time policy enforcement (that's v1.1+)

**Dependencies on Batch H:**
- **MUST HAVE:** Effective IR metadata layer complete (governance envelope construction)
- **MUST HAVE:** Provider versioning visible in IR (to validate replay versions)
- **MUST HAVE:** Scena acceptance semantics (to enforce governance gates at ingress)

**When GOV Completes:**
- System has verifiable audit logs
- Replays can be cryptographically validated as identical
- Tampered executions are detectable
- Capability boundaries prevent unauthorized access

**Key Design Question:** What's the minimal set of audit hooks needed for RC?

---

### Branch 3: DX (Developer Experience)

**Vision:** Make Chorais accessible and debuggable without compromising governance or determinism.

**What It Is:**
- Chord VS Code extension with LSP
- Interactive debugger (breakpoints, step-through)
- Trace viewer and replay evaluator
- CLI tools (`chord test --determinism`, `chord audit`, etc.)
- Error code taxonomy integrated into output

**What It IS NOT:**
- It is NOT a complete AI platform (that's future)
- It is NOT a distributed debugger (that's ECOS+DX, post-RC)
- It is NOT a visual workflow builder (that's v2+ UX expansion)

**Dependencies on Batch H:**
- **MUST HAVE:** IR structure stable and navigable
- **MUST HAVE:** Determinism properties documented and testable
- **SHOULD HAVE:** Provider/persona resolution working (to surface in debugger)

**When DX Completes:**
- Developers can write, debug, and validate Chord scripts
- Determinism violations are visible and fixable
- Governance decisions are transparent and auditable

**Key Design Question:** What's the MVP for a working debugger?

---

## Part 3: RC Decision Point

### What "RC-Ready" Means

**Before RC-0 can launch:**

✅ **MUST HAVE:**
- Batch H complete and verified (lowering works, all tests pass)
- ECOS: 5+ providers, version pinning working
- GOV: Audit seals tamper-detectable, replays verifiable
- DX: VS Code extension + debugger functional
- Zero contradictions in requirements

⚠️ **SHOULD HAVE:**
- Comprehensive integration tests (1000 replay cycles)
- Governance audit complete (no synthetic methods)
- Performance profiling (no regressions)

❌ **DEFERRED TO v1.1+:**
- Distributed registry consensus
- HITL framework (manual approval workflows)
- Cognition engine (stubbed for now)
- Advanced concurrency (Batch J)

### Timeline Context

```
Now (2026-09-17): Batch G complete, Batch H opening
↓
Batch H: 4–6 weeks
↓
ECOS Design: 2–3 weeks (parallel with late Batch H)
↓
GOV Design & Audit: 2–3 weeks (parallel with ECOS impl)
↓
ECOS/GOV Implementation: 6–8 weeks (parallel)
↓
DX Implementation: 4–6 weeks (can overlap, depends on ECOS/GOV contracts)
↓
Integration Testing: 3–4 weeks
↓
RC Stabilization: 2–3 weeks
↓
RC-0 Release: Q4 2026 (estimated)
```

**Key insight:** Batch H must complete on schedule or everything downstream slips.

---

## Part 4: How ECOS, GOV, DX Consume Batch H

### Batch H → ECOS Flow

**Batch H delivers:**
- Scena merging semantics (to support persona inheritance across scenas)
- Effective IR governance envelope (where versions get sealed)
- Deterministic lowering rules (so provider versions are reproducible)

**ECOS uses this to:**
- Define provider metadata at Effective IR layer
- Version all new providers (memory, storage, database, etc.)
- Ensure version pinning happens at scena acceptance time
- Make provider selection deterministic (same inputs → same provider version)

**ECOS doesn't need to re-implement lowering.** Batch H does it.

---

### Batch H → GOV Flow

**Batch H delivers:**
- Effective IR layer with sealed metadata (who decided what)
- Governance envelope structure (audit checkpoints, versioning hooks)
- IR schema that captures all decisions made during lowering

**GOV uses this to:**
- Audit all provider/version selections (via Effective IR metadata)
- Verify that replays use the same versions (by checking sealed IR)
- Detect divergence (hash the IR, compare against replay)
- Enforce capability boundaries (via governance envelope structure)

**GOV doesn't need to re-implement versioning.** Batch H captures it.

---

### Batch H → DX Flow

**Batch H delivers:**
- IR structure that's navigable and inspectable
- Lowering diagnostics (what failed, why, at what stage)
- Metadata preserved through lowering (for trace visibility)

**DX uses this to:**
- Show lowering steps in debugger
- Trace execution back to source (scena → IR → EffectiveIR → runtime)
- Display version information in error messages
- Validate determinism by comparing IR between runs

**DX doesn't need to re-implement IR.** Batch H provides it.

---

## Part 5: DECOR Analysis for Batch H

### Designs

1. **Assembly Inheritance Model**
   - How do assemblies inherit from other assemblies?
   - What metadata is inherited?
   - What can be overridden?
   - **Action:** Document inheritance semantics in H.2

2. **Scena Merging Semantics**
   - When a scena extends another, how do stages merge?
   - What happens if both define the same stage?
   - Can stages be removed/replaced?
   - **Action:** Design conflict resolution in H.3

3. **Governance Envelope Construction**
   - What metadata gets sealed at EffectiveIR layer?
   - When (ingress, lowering, runtime)?
   - How is it verified during replay?
   - **Action:** Define envelope structure in H.4

4. **Round-Trip Equivalence**
   - Chord → IR → EffectiveIR → IR → Chord must be identical
   - How do we prove this?
   - What's the test suite?
   - **Action:** Define round-trip tests in H.5

### Extensions

1. **Persona Qualification**
   - Can a persona have multiple qualifiers (e.g., `persona > cognition Assistant@1.0 specialized routing`)?
   - Should qualifiers be composable?
   - **Action:** Design qualifier semantics; extend Grammar if needed

2. **Provider Binding Scope**
   - Are providers bound at assembly, scena, or stage level?
   - How do we handle overrides?
   - **Action:** Document binding scope in lowering rules

3. **Metadata Propagation**
   - Does metadata flow from assembly → scena → IR → EffectiveIR → runtime?
   - What gets stripped? What's preserved?
   - **Action:** Define propagation policy

### Constraints

1. **No Grammar Changes**
   - MUST NOT modify Chord grammar during Batch H
   - Batch H is a lowering layer, not a language redesign
   - **Action:** Tag grammar as "Batch H frozen"

2. **Backward Compatibility**
   - All existing Chord files (from CIET) must parse and lower correctly
   - No breaking changes to IR schema
   - **Action:** Regression test suite required

3. **Determinism Requirement**
   - All lowering must be deterministic (same input → same output)
   - No randomization, no ordering ambiguities
   - **Action:** Define ordering rules for all collections in lowering

4. **Single-Node Only**
   - Batch H assumes single workspace, single runtime instance
   - Distributed features deferred to ECOS → v1.1+
   - **Action:** Document single-node assumption clearly

### Opportunities

1. **Governance Hook Scaffolding**
   - Batch H is the right place to define where GOV will plug in
   - Pre-design governance envelope structure so GOV doesn't retrofit
   - **Action:** Create GOV integration checklist in Batch H

2. **Provider Versioning Infrastructure**
   - Batch H provides the mechanism; ECOS fills in the providers
   - Build the infrastructure to be extensible
   - **Action:** Design provider versioning as pluggable

3. **Metadata Sealing**
   - Batch H can lay groundwork for audit seals (even if GOV implements them)
   - Preserve metadata hygienically through all lowering stages
   - **Action:** Design metadata sealing points in EffectiveIR

4. **Replay Validation**
   - Batch H's IR should be hashable and comparable
   - This enables GOV's replay validation later
   - **Action:** Design IR serialization to support deterministic hashing

### Risks

1. **Round-Trip Complexity**
   - Reconstructing Chord from EffectiveIR may not be perfect
   - Some information is lost during lowering (formatting, comments)
   - **Risk:** If round-trip is lossy, replica scenas may diverge
   - **Mitigation:** Accept semantic equivalence, not textual identity

2. **Persona Inheritance Conflicts**
   - If two personas define conflicting capabilities, what happens?
   - Unresolved conflicts will break ECOS provider binding
   - **Risk:** Scena compilation fails unexpectedly
   - **Mitigation:** Define clear conflict resolution rules (first-wins, error, override)

3. **Metadata Explosion**
   - Effective IR may accumulate too much metadata
   - Serialization size could become a problem for replay auditing
   - **Risk:** Storage/performance issues in GOV
   - **Mitigation:** Be selective about what gets sealed; compress metadata

4. **Test Coverage Gaps**
   - H.5 requires comprehensive test coverage to prove correctness
   - If tests are synthetic/mocked, we'll discover issues in ECOS/GOV integration
   - **Risk:** RC delayed due to late-discovered lowering bugs
   - **Mitigation:** Build real wired tests early; don't mock the lowering pipeline

5. **Chord Sanity Tools**
   - Current `chord-sanity` has gaps (missing scena declarations not caught)
   - If sanity tools aren't fixed during Batch H, they'll be a blocker later
   - **Risk:** Test suite can't validate correctness
   - **Mitigation:** Fix sanity tooling as part of H.5

6. **Parser Grammar Drift**
   - EBNF spec and ANTLR4 grammar are drifting
   - This causes parse errors that don't have clear error messages
   - **Risk:** Developers can't tell what's wrong with Chord files
   - **Mitigation:** Reconcile EBNF ↔ ANTLR4 during Batch H; improve error messages

---

## Part 6: Batch H Within the Larger Architecture

### The Release Sequence

```
CIET-2.10 (Alpha Foundations) [Complete]
├─ Single-node deterministic core
├─ Frozen API surface
├─ Error taxonomy
└─ Registry MVP

HITL-1.0.0 (Human-in-the-Loop) [In Progress → Batch H]
├─ Assembly → Scena → IR → EffectiveIR lowering (BATCH H)
├─ Persona inheritance + merging
├─ Governance envelope construction
└─ End-user validation (CLI, config, etc.)

ECOS-1.0.0 (Ecosystem Expansion) [Post-RC]
├─ Provider breadth (memory, storage, database, vector, message)
├─ Plugin architecture updates
├─ Registry metadata schema
└─ Version pinning at EffectiveIR

GOV-1.0.0 (Governance Integration) [Post-RC]
├─ Audit log sealing
├─ Cryptographic identity & signing
├─ Least-privilege boundaries
└─ Governance API surface

DX-1.0.0 (Developer Experience) [Post-RC, parallel]
├─ Chord IDE + debugger
├─ CLI tools
├─ Trace viewer
└─ Error taxonomy integration

RC-1.0.0 (Release Candidate) [Post-ECOS/GOV/DX]
└─ Stable 1.0 release ready for production
```

### Key Sequencing Rule

**Batch H must complete before ECOS design can finalize.**

Why? Because ECOS needs to know:
- How provider versions are captured in IR
- How metadata flows through lowering
- What the EffectiveIR envelope structure looks like
- How replay validation will work

If Batch H isn't done, ECOS design will be speculative and subject to rework.

---

## Part 7: How to Use This Document

### For Batch H Team
- Use Part 5 (DECOR) as a checklist during H.1–H.6
- Refer to Part 1 to understand dependencies on downstream work
- Flag any conflicts between constraints and designs early

### For ECOS Design Phase
- Read Part 2 (ECOS section) to understand scope
- Read Part 4 (Batch H → ECOS flow) to see what you're building on
- Coordinate with GOV design on provider contracts and governance hooks

### For GOV Design Phase
- Read Part 2 (GOV section) to understand scope
- Read Part 4 (Batch H → GOV flow) to see what Batch H delivers
- Coordinate with ECOS design on where governance hooks go

### For DX Implementation
- Read Part 2 (DX section) to understand scope
- Read Part 4 (Batch H → DX flow) to see what's stable
- Wait for ECOS/GOV contracts to finalize before building IDE integrations

### For RC Planning
- Read Part 3 (RC Decision Point) to understand what's in/out for v1.0
- Refer to Part 6 to see how all pieces fit together
- Plan integration tests based on ECOS/GOV/DX success criteria

---

## Part 8: Open Questions & Decisions Needed

### Before Batch H Begins
1. **Default Scena Handling:** Should missing `scena` declarations be auto-filled with a default? How does `chord-sanity` report this?
   - *Answer needed for H.1 grammar decisions*

2. **Round-Trip Fidelity:** Is semantic equivalence enough, or must Chord → IR → Chord be textually identical?
   - *Answer needed for H.5 test design*

3. **Metadata Sealing Timing:** When exactly should metadata be sealed at EffectiveIR?
   - At scena acceptance? During lowering? At runtime entry?
   - *Answer needed for H.4 governance envelope design*

### Before ECOS Design
1. **Provider Priority:** Which 5 provider types should ECOS prioritize?
   - Memory? Storage? Database? Vector? Message?
   - *Answer needed for ECOS scope planning*

2. **Registry Federation:** Should v1.0 support multi-registry discovery, or defer to v1.1+?
   - *Answer needed for ECOS scope*

### Before GOV Design
1. **Audit Log Sealing:** How immutable should audit logs be? Can they be truncated?
   - *Answer needed for GOV contract design*

2. **Signature Trust Model:** Who signs providers? Self-sign, registry-sign, or external CA?
   - *Answer needed for GOV security model*

### Before DX Implementation
1. **Debugger MVP:** Step-through execution? Breakpoints? Variable inspection?
   - *Answer needed for DX scope and effort estimation*

---

## Summary: Batch H's Role in RC-0

```
Batch H: The Lowering Foundation
├─ What it delivers: Assembly → Scena → IR → EffectiveIR pipeline
├─ What it enables: ECOS versioning, GOV auditing, DX debugging
├─ What it gates: RC cannot proceed without Batch H complete
└─ What it assumes: Single-node, deterministic, API-frozen (from CIET)

ECOS: Ecosystem Breadth
├─ What it builds on: Batch H's lowering, versioning, metadata
├─ What it delivers: 5+ providers, plugin interface, registry schema
└─ What it enables: GOV to audit providers, DX to display them

GOV: Governance & Audit
├─ What it builds on: Batch H's metadata, ECOS's versioning
├─ What it delivers: Audit seals, replays, tamper detection
└─ What it enables: DX to validate determinism, RC to certify trustworthiness

DX: Developer Experience
├─ What it builds on: Batch H's IR, ECOS's providers, GOV's audit
├─ What it delivers: IDE, debugger, CLI, observability
└─ What it enables: RC to launch with proven, debuggable system

RC-0: Release Candidate
├─ When: After Batch H + ECOS + GOV + DX all pass integration tests
├─ What: Single-node, governance-auditable, deterministically-reproducible engine
└─ Scope: v1.0 single-node; v1.1+ adds distributed/cognition/HITL
```

---

**Document Status:** Reference  
**Last Updated:** 2026-09-17  
**Audience:** Batch H leads, ECOS/GOV/DX planners, RC committee


# Architectural Understanding: ECOS, GOV, DX, and RC Branches
## Recorded for Planning & Future Reference

**Date:** 2026-09-17  
**Audience:** Tech leads, implementation agents, release planning committee  
**Purpose:** Record shared understanding of the three parallel branches leading to RC-0

---

## 🎯 Executive Summary

Chorais' path to RC-0 (Release Candidate 1.0) involves three interdependent branches:

1. **ECOS** (Ecosystem Expansion) — Provider breadth + plugin contracts
2. **GOV** (Governance Integration) — Audit, security, compliance, trust
3. **DX** (Developer Experience) — IDE, debugger, CLI, observability

These branches require **Batch H (lowering pipeline) to be stable first**. Once stable, ECOS and GOV can run in parallel; DX follows once contracts stabilize.

---

## 🌍 ECOS Branch: Ecosystem Expansion

### What ECOS Is

**ECOS** expands Chorais' provider ecosystem from single-instance to multi-provider breadth.

**Current state:** 
- Core engine works (single provider per execution)
- Registry exists but is metadata-only (no runtime provider discovery)
- MCP protocol (Model Context Protocol) exists but incomplete

**ECOS goal:** 5+ provider types, full plugin interface, versioning at EffectiveIR layer

### What ECOS Delivers

| Deliverable | Purpose | Complexity |
|---|---|---|
| **5+ new provider types** | Memory, storage, database, vector, message | Moderate |
| **Plugin interface updates** | Reconnect, backoff, identity hooks | Moderate |
| **Registry metadata schema** | Version pinning, capability discovery | Moderate |
| **Version pinning at Effective IR** | Deterministic provider binding for replay | High |
| **Governance awareness** | Provider contracts include audit/PII/identity hooks | High |

### ECOS Implementation Sequence

```
ECOS Design Phase (2–3 weeks):
  ├─ Gap analysis: what providers are missing?
  ├─ Contract design: what does each provider interface look like?
  ├─ Versioning strategy: how do versions map to EffectiveIR?
  └─ Governance integration: where do audit/PII/identity hooks fit?

  Then parallel implementation (6–8 weeks):
  ├─ E.1: Memory provider (session-scoped, encrypted)
  ├─ E.2: Storage provider (filesystem/S3 abstraction)
  ├─ E.3: Vector provider (embedding + semantic search)
  ├─ E.4: Database provider (SQL + document stores)
  ├─ E.5: Message provider (event queue, pub-sub)
  └─ Registry integration (all providers discoverable at runtime)
```

### Why ECOS Matters for RC-0

Without ECOS, Chorais is a **single-provider engine** (e.g., only OpenAI, no memory, no persistence). RC-0 needs to demonstrate multi-provider richness to be credible for v1.0.

**Critical rule:** ECOS design precedes GOV design so governance hooks are baked into provider contracts from day 1, not retrofitted.

---

## 🔐 GOV Branch: Governance Integration

### What GOV Is

**GOV** makes Chorais' determinism, provenance, and auditability runtime-enforced and cryptographically verified.

**Current state:** 
- Determinism exists at compile-time (IR validation, no randomness)
- Provenance recorded in metadata (audit trail captured but not sealed)
- Auditability exists in replay engine (can replay executions)
- Trust mechanisms absent (no signatures, no tampering detection)

**GOV goal:** Tamper-evident seals, cryptographic signatures, audit API, replay integrity proofs

### What GOV Delivers

| Deliverable | Purpose | Complexity |
|---|---|---|
| **Audit log sealing** | Immutable, tamper-evident, hash-chain verified | High |
| **Cryptographic identity** | Signatures, key management, identity proofs | High |
| **Standard library hashing** | Deterministic hashing for replay validation | Moderate |
| **Replay determinism validation** | Hash chain verification across replay cycles | High |
| **Least-privilege boundaries** | Capability-based access to shared resources | Moderate |
| **PII redaction patterns** | Automated redaction for audit sharing | Moderate |
| **Governance API surface** | runtime.audit.*, runtime.security.*, runtime.determinism.* | High |

### GOV Implementation Sequence

```
GOV Design + Audit Phase (2–3 weeks):
  ├─ Existing code audit: what governance infrastructure exists?
  ├─ Gap analysis: what's missing before RC-0?
  ├─ Contract design: what does governance API look like?
  ├─ Sealing strategy: where/when does sealing happen?
  └─ Integration points: how does GOV hook into ECOS, DX, runtime?

  Then parallel implementation (6–8 weeks):
  ├─ G.1: Audit log sealing (immutable append-only log)
  ├─ G.2: Cryptographic identity (key generation, signing)
  ├─ G.3: Replay hash validation (determinism proofs)
  ├─ G.4: Governance API (runtime.audit.*, runtime.security.*)
  ├─ G.5: PII redaction tooling (safe audit sharing)
  └─ Security gates (pre-RC gating, post-RC vulnerability reporting)
```

### Why GOV Matters for RC-0

**Determinism without auditability is just engineering.** Determinism + auditability + tamper detection = **trust.** 

RC-0 needs to demonstrate:
- ✅ Byte-identical replay (provable determinism)
- ✅ Immutable audit trail (tampering detectable)
- ✅ Cryptographic verification (provenance traceable)

Without GOV, Chorais is a "nice deterministic engine." With GOV, it's **the auditability standard for AI systems.**

---

## 💻 DX Branch: Developer Experience

### What DX Is

**DX** makes Chorais accessible and discoverable without compromising governance or determinism.

**Current state:**
- CLI tools exist (chord run, chord test, basic commands)
- No IDE support (syntax highlighting, LSP, diagnostics)
- No debugger (no breakpoints, no step-through)
- No trace viewer (hard to understand what happened in execution)
- No error code taxonomy in output

**DX goal:** IDE + debugger + trace viewer + CLI tools + comprehensive docs

### What DX Delivers

| Deliverable | Purpose | Complexity |
|---|---|---|
| **VS Code extension** | LSP, syntax highlighting, diagnostics | High |
| **Interactive debugger** | Breakpoints, step-through, variable inspection | High |
| **Trace viewer** | Timeline, execution graph, replay eval | High |
| **CLI enhancements** | chord test --determinism, chord audit --trace | Moderate |
| **Error code taxonomy** | All errors visible with solutions | Low |
| **Non-determinism detector** | Find what's breaking determinism | Moderate |
| **Redaction tooling** | Safe audit sharing (PII removal) | Moderate |
| **Presence dashboard** | Governance visibility, real-time execution view | Moderate |
| **Developer docs & guides** | Examples, patterns, troubleshooting | Moderate |

### DX Implementation Sequence

```
DX Scaffolding Phase (early, in parallel with ECOS/GOV):
  ├─ VS Code extension structure (folder layout, build pipeline)
  ├─ LSP server skeleton (ready to consume stable grammar)
  ├─ Debugger protocol design (breakpoint model, step semantics)
  └─ Trace format design (what data flows from runtime → viewer)

  Then implementation (4–6 weeks, can overlap with ECOS/GOV):
  ├─ D.1: VS Code extension (syntax highlight + basic LSP)
  ├─ D.2: Interactive debugger (breakpoints, step-through)
  ├─ D.3: Trace viewer (timeline, execution graph)
  ├─ D.4: CLI tool upgrades (determinism checker, audit viewer)
  ├─ D.5: Error code taxonomy (all errors in output)
  └─ D.6: Developer docs (guides, examples, troubleshooting)
```

### Why DX Matters for RC-0

Powerful systems need good ergonomics. **DX doesn't add functionality; it makes Chorais' functionality discoverable and usable.**

Without DX:
- Users can't understand what their code is doing
- Bugs are hard to find (no debugger)
- Errors are cryptic (no error codes)
- Adoption is friction-heavy

With DX:
- Users have IDE support (familiar workflow)
- Bugs are findable (step-through debugging)
- Errors are clear (taxonomy + solutions)
- Adoption is smooth

---

## 🏗️ Dependency Map: How They Fit Together

```
CIET-2.10 (Batch G complete)
  ↓ [provides: frozen grammar, basic registry, concurrency semantics]
  
BATCH H (Lowering pipeline)
  ↓ [provides: Assembly → Scena → IR → EffectiveIR]
  
┌─────────────┬─────────────────┬──────────────┐
│             │                 │              │
v             v                 v              v

ECOS Design   GOV Design        DX Scaffolding
(2-3 weeks)   (2-3 weeks)       (parallel)
  │             │                 │
  └─────────────┴─────────────────┘
          │
  (Design complete, contracts stable)
          │
    ┌─────┴─────┐
    │           │
    v           v
ECOS Impl    GOV Impl    DX Impl
(6-8 w)     (6-8 w)     (4-6 w)
(parallel)  (parallel)  (parallel)
    │           │           │
    └─────┬─────┴─────┬─────┘
          │           │
    Integration Tests (3-4 weeks)
          │
    RC Stabilization (2-3 weeks)
          │
    RC-0 Release (Q4 2026+)
```

**Critical path:** Batch H stability → ECOS/GOV design → implementation overlap → integration

---

## 🔄 Why These Branches Must Exist

### ECOS Can't Wait for GOV (and vice versa)
If we designed ECOS without governance, then tried to retrofit GOV later, we'd have to redesign all 5 providers' contracts. By designing them together, we build governance-aware providers from day 1.

### DX Can't Start Until Contracts Are Stable
The debugger needs to understand the IR schema, the IDE needs to understand the grammar, the trace viewer needs to understand the runtime model. These contracts stabilize during ECOS/GOV design, so DX scaffolds early but finalizes late.

### All Three Must Complete Before RC
- **ECOS:** Without it, Chorais is thin (single provider). No ecosystem = no enterprise adoption.
- **GOV:** Without it, determinism claims are unverifiable. No auditability = no trust.
- **DX:** Without it, adoption friction is high. No IDE/debugger = slow ramp-up.

RC-0 needs **breadth** (ECOS) + **trust** (GOV) + **usability** (DX).

---

## 📋 Release Candidate (RC-0) Definition

### What RC-0 Is
**RC-0 is the first Release Candidate for v1.0.** It's a frozen, tested, documented system ready for external users (public or private early access).

### RC-0 Scope

**✅ MUST HAVE (in RC-0):**
1. Deterministic execution (core engine working)
2. Frozen API surface (no breaking changes)
3. Error taxonomy (all errors documented)
4. Capability-based binding (single-node working)
5. Query parameter propagation (metadata flows)
6. Persona/cluster/chorus (core semantics)
7. Replay auditing (4-phase replay working)
8. Presence dashboard (observability UI)
9. CLI + API infrastructure (basic commands work)

**⚠️ NICE-TO-HAVE (in RC-0, via ECOS/GOV/DX):**
1. 5+ provider types (ECOS)
2. Audit sealing (GOV)
3. Cryptographic identity (GOV)
4. IDE support (DX)
5. Interactive debugger (DX)
6. Trace viewer (DX)

**❌ DEFERRED (to v1.1+):**
1. Distributed consensus (mesh, failover)
2. Cognition engine full implementation (currently stubbed)
3. HITL framework full wiring (currently stubbed)
4. Auto-correcting replay (divergence detection only, no healing)
5. MCP full schema negotiation (transport only)

### RC-0 Success Criteria

- ✅ All MUST-HAVE features complete + tested
- ✅ ECOS/GOV/DX integration passing (determinism + audit + debugger working)
- ✅ 1000 replay cycles with zero divergence
- ✅ Zero known critical bugs
- ✅ Documentation complete (README, guides, API reference)
- ✅ Security audit passed
- ✅ Performance baseline established

### RC-0 Timeline Estimate
**6–8 months from now (Q4 2026)**
- Batch H: 4–6 weeks
- ECOS/GOV/DX design: 2–3 weeks
- ECOS/GOV/DX implementation: 6–8 weeks
- Integration testing: 3–4 weeks
- RC stabilization: 2–3 weeks

---

## 🎯 Chorais' Position in the Market

### Core Value Proposition
Chorais is the **deterministic, auditable, reproducible orchestration engine for AI systems.**

### Why This Matters
- **Determinism:** AI systems are notoriously non-deterministic. Chorais proves it can orchestrate deterministic AI workflows.
- **Auditability:** Enterprise + regulated industries need full chain-of-custody. Chorais provides immutable audit trails.
- **Reproducibility:** Replay-able executions enable debugging, compliance verification, and incident response.

### Why ECOS/GOV/DX Are Essential
- **ECOS:** Extends Chorais beyond single-provider to ecosystem of breadth → enterprise readiness
- **GOV:** Hardens auditability to cryptographically verifiable proofs → regulatory confidence
- **DX:** Makes all of this discoverable and usable → adoption velocity

Without all three, Chorais is a "nice prototype."  
With all three, Chorais is **the standard for trustworthy AI orchestration.**

---

## 💡 Key Insights for Agents Implementing ECOS/GOV/DX

### 1. Contracts First
Design provider contracts, governance API, IDE protocols **before** implementation. Once contracts are stable, implementation is straightforward.

### 2. Governance Isn't Overhead
Don't retrofit governance later. Build it into every provider, every API, every tool from day 1. The cost of retrofitting is 3–5x the cost of building in.

### 3. Round-Trip Testing is Your Friend
Every ECOS/GOV/DX feature should have a round-trip test: Chord → Execute → Audit → Replay → Verify Equivalence. This catches bugs early.

### 4. Metadata Propagation is Hard
Metadata flows from Chord source → AST → IR → EffectiveIR → Runtime → Audit Trail. Each layer can lose information. Be explicit about what's preserved.

### 5. Test Coverage Must Be Real
The RC audit found 90% of tests are synthetic (mocked output shapes, not actual behavior). For ECOS/GOV/DX, **wired tests only.** Call real providers, real governance functions, real IDE APIs. Synthetic tests hide bugs.

---

## 📚 Related Documentation

| Topic | Location | Purpose |
|---|---|---|
| **RC-0 Roadmap** | docs/deliverables/rc-0/RC-0_ROADMAP.md | Comprehensive roadmap (436 lines) |
| **ADRs 0001–0027** | docs/adr/ | Architectural decisions underpinning ECOS/GOV |
| **Batch H Design** | conversation_history/HITL-3-BATCH-H/ | Lowering pipeline (foundation for all three branches) |
| **ECOS Design** | conversation_history/ECOS-ecosystem-expansion/ | Provider contracts, plugin interface |
| **GOV Design** | conversation_history/GOV-governance-integration/ | Audit, security, compliance |
| **DX Design** | conversation_history/DX-developer-experience/ | IDE, debugger, CLI tools |
| **RC Stabilization** | conversation_history/RC-release-candidate/ | Release readiness, final hardening |

---

## ✅ Confirmation: What We're Committing To

By implementing Batch H, then ECOS/GOV/DX in parallel, we are committing to:

1. ✅ **Single-node MVP for RC-0** (distributed = v1.1+)
2. ✅ **Determinism as the core promise** (provable, auditable, reproducible)
3. ✅ **Governance as a first-class concern** (not bolted on later)
4. ✅ **Provider breadth for ecosystem** (5+ providers = credible ecosystem)
5. ✅ **Developer experience for adoption** (IDE, debugger, docs = smooth on-ramp)
6. ✅ **Real, wired tests** (no synthetic test fraud)
7. ✅ **4–6 month timeline** (Q4 2026 target, flexible)

---

## 🚀 Next Actions

### Immediate (This Week)
1. ✅ Batch H.1 kickoff (Assembly grammar + lowering)
2. ⬜ ECOS design kickoff meeting (identify provider gaps)
3. ⬜ GOV design kickoff meeting (identify audit/trust gaps)

### Next 2–3 Weeks
1. ⬜ Batch H (all six sub-tranches) in flight
2. ⬜ ECOS design phase (provider contracts frozen)
3. ⬜ GOV design phase (governance API design frozen)
4. ⬜ DX scaffolding (folder structure, build pipeline ready)

### Weeks 4–7
1. ⬜ Batch H complete (all sanity tests passing)
2. ⬜ ECOS/GOV/DX implementation begins (parallel tracks)

---

## 📍 Document Maintenance

This document is a **reference for planning and future implementation.**

**Updates required:**
- [ ] When ECOS design is complete (Q4 2026)
- [ ] When GOV design is complete (Q4 2026)
- [ ] When DX design is complete (Q4 2026)
- [ ] Before each implementation phase begins
- [ ] Before RC-0 stabilization (Q4 2026)

---

**Prepared by:** Calum (Tech Lead)  
**For:** GC (Agent) + Future ECOS/GOV/DX implementation teams  
**Date:** 2026-09-17  
**Status:** ✅ Reference document (ready for consultation)

---

## Appendix: Metrics to Track

As ECOS/GOV/DX proceed, track these metrics:

| Metric | Target for RC-0 | Current | Goal |
|--------|-------|---------|------|
| Provider types available | 5+ | 2 | ✅ ECOS |
| Audit log tamper detection | 100% | 0% | ✅ GOV |
| Replay determinism (100 cycles) | 100% match | ~95% | ✅ GOV |
| IDE coverage (grammar rules) | 100% | 0% | ✅ DX |
| Debugger breakpoint accuracy | 95%+ | N/A | ✅ DX |
| Test coverage (real vs synthetic) | 80%+ real | 10% real | ✅ All |
| Documentation completeness | 100% | ~60% | ✅ All |
| Security audit findings | 0 critical | TBD | ✅ GOV |

---

**End of document.**

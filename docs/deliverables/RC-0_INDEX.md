# RC-0 Release Candidate: Master Index

**Date:** 2026-09-17  
**Status:** Planning & Documentation Phase  
**Target Release:** Chorais 1.0 Release Candidate

---

## Overview

This index documents the **RC-0 roadmap**, which defines three parallel development branches required to move Chorais from beta (v0.14.x) to a stable, enterprise-ready Release Candidate:

- **ECOS** — Ecosystem Expansion (plugin breadth, registry contracts)
- **GOV** — Governance Integration (audit, security, compliance, trust)
- **DX** — Developer Experience (IDE, debugger, CLI, observability)

All three branches must complete successfully before RC-0 stabilization.

---

## Primary Documents

### 📘 RC-0 Roadmap Directory
**Location:** `docs/deliverables/rc-0/`

| Document | Purpose | Size |
|----------|---------|------|
| **README.md** | Start here—overview and navigation | 8.2 KB |
| **QUICK_REFERENCE.md** | One-page summary for busy audiences | 4.0 KB |
| **RC-0_ROADMAP.md** | Comprehensive 436-line roadmap with all details | 20.8 KB |

**→ Start with README.md, then drill down as needed.**

---

## The Three Branches at a Glance

### ECOS (Ecosystem Expansion)
**Goal:** Provider breadth + governance-aware plugin architecture

**Deliverables:**
- 5+ new provider types (memory, storage, database, vector, message)
- Plugin interface updates with reconnect, backoff, identity hooks
- Registry metadata schema and versioning
- Version pinning at Effective IR layer for deterministic replay
- Governance awareness checklist for each tranche

**Why:** Without ecosystem breadth, Chorais remains single-provider thin. Without governance hooks baked in, we'll have to retrofit security later.

**Timeline:** 2–3 weeks (design) + 6–8 weeks (implementation)

---

### GOV (Governance Integration)
**Goal:** Audit, security, compliance, and trust hardened at the runtime level

**Deliverables:**
- Audit log sealing (immutable, tamper-evident)
- Cryptographic identity and signature verification
- Standard library comprehensive hashing
- Replay determinism validation (hash chain verification)
- Least-privilege capability boundaries
- PII redaction patterns
- Governance API surface (runtime.audit.*, runtime.security.*, runtime.determinism.*)
- Comprehensive governance audit of existing code
- Integration tests proving tamper detection and replay integrity

**Why:** Determinism, provenance, and auditability are what make Chorais valuable. These can't be added as an afterthought.

**Timeline:** 2–3 weeks (design + audit) + 6–8 weeks (implementation)

---

### DX (Developer Experience)
**Goal:** Make Chorais accessible without compromising governance or determinism

**Deliverables:**
- Chord VS Code extension with LSP, syntax highlighting, diagnostics
- Interactive debugger (breakpoints, step-through, variable inspection)
- Trace viewer and replay evaluator
- CLI commands: `chord test --determinism`, `chord audit --trace`, `chord run --pin-versions`
- Full error code taxonomy visible in output
- Determinism checker and non-determinism detection
- Redaction tooling for PII-safe audit sharing
- Presence dashboard with governance visibility
- Developer documentation with guides and examples

**Why:** Powerful systems need good ergonomics. DX makes Chorais' capabilities discoverable and usable.

**Timeline:** 4–6 weeks (can overlap with ECOS/GOV once contracts stabilize)

---

## Sequencing & Dependencies

```
ECOS Design (identify gaps) → GOV Design (ensure governance hooks)
           ↓
      ECOS Implementation ↔ GOV Implementation (parallel)
           ↓
    Integration Testing (all three)
           ↓
      DX Implementation (in parallel)
           ↓
     RC Stabilization (2–3 weeks)
```

**Critical rule:** ECOS design must precede GOV design so governance hooks are built into provider contracts from day one, not retrofitted.

---

## Success Criteria Summary

| Category | Success Metrics |
|----------|-----------------|
| **ECOS** | 5+ providers with governance contracts; plugin interface updated; zero GOV gaps |
| **GOV** | Audit seals tamper-detectable; signatures verifiable; replay determinism with zero drift |
| **DX** | VS Code extension shipped; debugger functional; CLI tools working |
| **Integration** | All three branches pass together; 1000 replay cycles with zero drift; capability boundaries enforced |

---

## Timeline & Estimation

**Total Duration: 6–8 months** (with parallel execution)

| Phase | Duration | Branch |
|-------|----------|--------|
| Design | 2–3 weeks | ECOS (gap analysis, contracts, design review) |
| Design & Audit | 2–3 weeks | GOV (existing code audit, design governance surface) |
| Implementation | 6–8 weeks | ECOS (5+ providers, registry integration) |
| Implementation | 6–8 weeks | GOV (sealing, signing, boundaries, testing) |
| Implementation | 4–6 weeks | DX (IDE, debugger, CLI—can overlap with ECOS/GOV) |
| Integration Testing | 3–4 weeks | All three branches |
| RC Stabilization | 2–3 weeks | Final hardening and release prep |

---

## Governance Foundation

### Why Governance Isn't Overhead

Chorais prioritizes:

- **Determinism:** Byte-identical replays across any execution
- **Versioning:** Everything is versioned (personas, providers, tools, capabilities)
- **Auditability:** Full chain-of-custody for every execution
- **Trust:** Cryptographic identity and tampering detection built-in
- **Privacy:** Least-privilege access to shared resources (PII protection)

These aren't "nice to have"—they're what makes Chorais valuable in a field where most AI systems are non-deterministic, untraceable, and unauditable.

### Existing Governance Resources

Chorais already has:
- **27 Architectural Decision Records (ADRs):** Registry, provenance, security, governance semantics
- **Hashing & deterministic replay infrastructure:** Partially implemented in codebase
- **Standard library canonical tools:** Some hashing in place
- **Effective IR sealing:** Ingress-time locking for determinism
- **Error taxonomy:** Runtime error namespaces defined

**GOV branch will audit these, surface them, complete them, and harden them.**

### Key ADRs for Reference

- **Registry & Discovery:** ADRs 0001–0008 (hub architecture, contracts, metadata, precedence)
- **Provenance & Audit:** ADRs 0009–0013 (contracts, invariants, serialization, semantics)
- **Versioning & Compatibility:** ADRs 0014–0017 (version model, deprecation, governance)
- **Security & Trust:** ADRs 0018–0027 (security gates, trust model, signatures, tamper detection)

**Location:** `docs/adr/`

---

## Session Log Locations

Track progress and decisions in:

- `conversation_history/ECOS-ecosystem-expansion/` — ECOS session logs
- `conversation_history/GOV-governance-integration/` — GOV session logs
- `conversation_history/DX-developer-experience/` — DX session logs
- `conversation_history/RC-release-candidate/` — RC stabilization logs

---

## Related Documentation

| Topic | Location |
|-------|----------|
| **Project Overview** | `README.md` |
| **Architecture & Design** | `docs/design/architecture/` |
| **Architectural Decisions** | `docs/adr/` (27 ADRs) |
| **Phases & Deliverables** | `docs/phases/`, `docs/deliverables/` |
| **Test Results** | `tests/results/` |
| **Existing DX Work** | `conversation_history/HITL/` (CLI, debugger work to date) |

---

## Key Insights

### 1. Design Phase Is Critical
ECOS design must identify provider/plugin contract gaps. GOV design then ensures those contracts include governance hooks. This forward-planning minimizes retrofitting.

### 2. Implementation Overlaps, Not Serializes
ECOS and GOV implementation can run in parallel because they're interdependent but not blocking. Governance work during ECOS (metadata schema, provenance fields) enables GOV to move faster.

### 3. Governance Awareness in Execution
Every ECOS tranche should include:
- Governance concern checklist
- Reference to relevant ADRs and GOV design
- Versioning compliance verification
- Provenance traceability proof

### 4. Integration Testing Bridges All Three
Once ECOS providers are available and GOV audit/compliance is live, integration tests verify the system works as a whole—determinism, audit integrity, tampering detection, capability boundaries.

### 5. DX Consumes Stable Contracts
IDE tooling, debugger, and CLI tools are scaffolded early but finalized once ECOS/GOV contracts are stable. This prevents rework.

---

## Next Steps for Execution

### Phase 1: Planning (Weeks 1–3)
- [ ] Review full RC-0_ROADMAP.md
- [ ] Study related ADRs (0001–0027)
- [ ] Conduct governance audit of existing Chorais code
- [ ] Plan ECOS design kickoff

### Phase 2: Design (Weeks 4–7)
- [ ] Complete ECOS provider/plugin contract design
- [ ] Complete GOV governance API surface design
- [ ] Identify gaps in existing governance code
- [ ] Plan staged hardening for GOV implementation

### Phase 3: Implementation (Weeks 8–23)
- [ ] Implement ECOS providers (memory, storage, database, vector, message)
- [ ] Implement GOV audit sealing, signing, boundaries
- [ ] Scaffold DX IDE extension and debugger
- [ ] Build integration tests

### Phase 4: Testing & Stabilization (Weeks 24–30)
- [ ] Cross-branch integration testing
- [ ] Determinism validation (1000 replay cycles)
- [ ] Audit seal and tamper detection verification
- [ ] Performance profiling and tuning
- [ ] RC-0 stabilization and release prep

---

## Questions & Clarifications

This roadmap is ready for team review and planning kickoff. Key questions to address early:

1. **ECOS Prioritization:** Which provider types should be prioritized first?
2. **GOV Audit:** What's the expected scope of existing governance code that needs hardening?
3. **DX MVP:** What's the minimum viable set of IDE/debugger features for RC-0?
4. **Integration Testing:** What are the critical determinism test scenarios?
5. **Timeline Feasibility:** Can the team commit 6–8 months with these parallel workstreams?

---

## Document Status

| Document | Status | Last Review |
|----------|--------|-------------|
| RC-0_ROADMAP.md | Draft | 2026-09-17 |
| QUICK_REFERENCE.md | Draft | 2026-09-17 |
| README.md | Draft | 2026-09-17 |
| RC-0_INDEX.md | Draft | 2026-09-17 |

**Next Review:** Before ECOS design phase begins

---

**Prepared by:** Chorais Architecture & Planning  
**Date:** 2026-09-17  
**Distribution:** Chorais maintainers, architecture leads, feature team leads

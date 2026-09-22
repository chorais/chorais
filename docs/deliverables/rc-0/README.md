# RC-0 Release Candidate Roadmap

**Status:** Planning Phase  
**Created:** 2026-09-17  
**Audience:** Chorais maintainers, architecture leads, feature team leads

This directory documents the three parallel development branches required to move Chorais from beta (v0.14.x) toward a stable, enterprise-ready 1.0 Release Candidate.

---

## What Is RC-0?

RC-0 represents the first Release Candidate milestone—the point where Chorais is:

- ✅ **Extensible:** Plugin architecture supports diverse providers (memory, storage, databases, etc.)
- ✅ **Trustworthy:** Governance, audit, and security are hardened and proven
- ✅ **Debuggable:** Developers have IDE integration, debugging tools, and observability
- ✅ **Deterministic:** Replays are byte-identical with cryptographic proof
- ✅ **Production-ready:** All three branches pass integration tests together

---

## The Three Branches

### 1. **ECOS** — Ecosystem Expansion
Expand the provider ecosystem while ensuring all extensions follow governance and provenance contracts.

**Includes:**
- Memory providers (ephemeral, persistent, distributed)
- Storage providers (S3, Blob, GCS, filesystem)
- Database connectors (PostgreSQL, MongoDB, DynamoDB)
- Vector query providers (Pinecone, Weaviate, ChromaDB)
- Message brokers (Kafka, RabbitMQ)
- Plugin interface updates with reconnect, backoff, identity hooks
- Registry contracts with versioning and provenance tracking

**Why it matters:** Without ecosystem breadth, Chorais can't solve real problems. Without governance, we can't trust extensions.

---

### 2. **GOV** — Governance Integration
Knit together audit, security, compliance, and trust into a cohesive runtime layer.

**Includes:**
- Audit log sealing (immutable, tamper-evident)
- Cryptographic identity and signature verification
- Standard library comprehensive hashing
- Least-privilege capability boundaries
- Replay determinism validation (hash chain verification)
- PII redaction patterns
- Governance API surface (runtime.audit.*, runtime.security.*, etc.)
- Provider/tool version pinning at Effective IR layer
- Comprehensive audit of existing governance code

**Why it matters:** Determinism, provenance, and auditability aren't overhead—they're what makes Chorais valuable in a field where most AI systems are non-deterministic, untraceable, and unauditable.

---

### 3. **DX** — Developer Experience
Make Chorais accessible and debuggable without compromising governance or determinism.

**Includes:**
- Chord VS Code extension with LSP and syntax highlighting
- Interactive debugger (breakpoints, step-through, variable inspection)
- Trace viewer and replay evaluator
- CLI tools: `chord test --determinism`, `chord audit --trace`, `chord run --pin-versions`
- Full error code taxonomy in output
- Determinism checker and non-determinism detection
- Redaction tooling for PII-safe audit sharing
- Presence dashboard governance visibility
- Developer documentation and guides

**Why it matters:** Powerful systems need good ergonomics. DX makes Chorais' capabilities discoverable and usable without needing to understand the full governance model.

---

## Documents in This Directory

| Document | Purpose |
|----------|---------|
| **RC-0_ROADMAP.md** | Complete roadmap with branches, dependencies, sequencing, success criteria, and timeline |
| **QUICK_REFERENCE.md** | One-page summary of the three branches and why they matter |
| **README.md** | This file—overview and navigation |

---

## Key Insights

### Governance Is Not Overhead

Chorais prioritizes:
- **Determinism:** Identical inputs + versions = identical outputs, always
- **Versioning:** Everything is versioned (personas, providers, tools, capabilities)
- **Auditability:** Full chain-of-custody for every execution
- **Trust:** Cryptographic identity and tampering detection built-in
- **Privacy:** Least-privilege access to shared resources

These aren't compliance checkboxes. They're essential infrastructure for shipping a trustworthy system in a probabilistic field.

### Design Flows Into Implementation

```
ECOS Design
    ↓ (identifies provider/plugin gaps)
GOV Design (ensures contracts include governance hooks)
    ↓
ECOS Implementation ↔ GOV Implementation (parallel, overlapping)
    ↓
Integration Tests (all three branches)
    ↓
DX Implementation (in parallel, consuming stable contracts)
    ↓
RC Stabilization (bug fixes, tuning, final hardening)
```

**Critical rule:** ECOS design must precede GOV design so governance hooks are baked into provider contracts from day one, not retrofitted.

---

## Timeline

**Total: 6–8 months** (with parallel work)

| Phase | Duration | Notes |
|-------|----------|-------|
| ECOS Design | 2–3 weeks | Gap analysis, contract design, review |
| GOV Design & Audit | 2–3 weeks | Governance audit of existing code |
| ECOS Implementation | 6–8 weeks | 5+ provider types, registry integration |
| GOV Implementation | 6–8 weeks | Sealing, signing, boundaries, testing |
| Integration Testing | 3–4 weeks | Cross-branch validation |
| DX Implementation | 4–6 weeks | IDE, debugger, CLI, observability |
| RC Stabilization | 2–3 weeks | Final hardening and release prep |

---

## Success Criteria

### ECOS ✅
- Minimum 5 new provider types with full governance contracts
- Plugin interface updated with reconnect, backoff, identity hooks
- Registry metadata schema finalized and validated
- Zero governance gaps identified by GOV audit

### GOV ✅
- Audit seals proven tamper-detectable across 1000s of test executions
- Cryptographic signatures live and verifiable
- Replay determinism with zero drift on integration tests
- Least-privilege boundaries preventing unauthorized access
- Governance API surface exposed and functional

### DX ✅
- VS Code extension shipping with full language support
- Interactive debugger functional with breakpoints and step-through
- Determinism test mode and audit CLI commands working
- Full error code taxonomy visible in output
- Developer documentation complete with guides and examples

### Integration ✅
- All three branches pass together
- 1000 replay cycles show zero drift
- Tampered logs detected, seals verified
- Capability boundaries enforced, PII redacted
- No performance regressions

---

## Next Steps

1. **Read Full Roadmap:** Start with `RC-0_ROADMAP.md` for detailed scope, sequencing, and design considerations

2. **Explore Existing Governance:**
   - Review `docs/adr/0001-0027` for registry, provenance, security, governance ADRs
   - Check `docs/design/architecture/` for system design context
   - Review `conversation_history/HITL/` for existing DX work

3. **Plan ECOS Design Phase:**
   - Identify provider/plugin contract gaps
   - Update plugin interface specifications
   - Design registry metadata schema
   - Document versioning and discovery patterns

4. **Plan GOV Design Phase:**
   - Conduct governance audit of `chorais/`, `chord/`, `cognition/`, `sutarti/`
   - Identify gaps, missing implementations, dead code
   - Design governance API surface
   - Plan staged hardening and testing

5. **Plan DX Implementation:**
   - Scaffold VS Code extension
   - Set up LSP infrastructure
   - Begin debugger/trace viewer design

---

## Session Log Locations

- `conversation_history/ECOS-ecosystem-expansion/` — ECOS session logs
- `conversation_history/GOV-governance-integration/` — GOV session logs
- `conversation_history/DX-developer-experience/` — DX session logs
- `conversation_history/RC-release-candidate/` — RC stabilization logs

---

## Related Documentation

- **Project Overview:** `/README.md`
- **Architecture & Design:** `docs/design/architecture/`
- **Architectural Decisions:** `docs/adr/`
- **Phases & Deliverables:** `docs/phases/`, `docs/deliverables/`
- **Test Results:** `tests/results/`

---

## Questions?

This roadmap reflects the vision of Chorais moving toward a trustworthy, extensible, and user-friendly AI runtime. Questions about sequencing, scope, or success criteria should be raised early in the planning phase.

---

**Document Status:** Planning  
**Last Updated:** 2026-09-17  
**Target Review Date:** Before ECOS design begins

# RC-0 Quick Reference

**Goal:** Document the three parallel branches required before Release Candidate stabilization.

## Three Branches to RC-0

### 1. ECOS (Ecosystem Expansion)
**Focus:** Plugin architecture, provider breadth, registry contracts  
**Key Deliverables:**
- 5+ new provider types (memory, storage, database, vector, message)
- Updated plugin interface contracts with governance hooks
- Registry metadata schema and versioning
- Version pinning at Effective IR layer

**Why It Matters:**  
Without ecosystem expansion, Chorais remains single-provider thin. ECOS ensures extensibility is baked in with governance from the start.

---

### 2. GOV (Governance Integration)
**Focus:** Trust, audit, compliance, security sealing  
**Key Deliverables:**
- Audit log sealing (append-only, tamper-detectable)
- Cryptographic identity & signature verification
- Least-privilege capability boundaries
- Replay determinism validation
- Governance API surface (runtime.audit.*, runtime.security.*)

**Why It Matters:**  
Determinism, provenance, and auditability aren't add-ons—they're core to Chorais's value proposition in AI. GOV ensures these guarantees are ironclad in 1.0.

---

### 3. DX (Developer Experience)
**Focus:** IDE, debugger, CLI tools, observability  
**Key Deliverables:**
- Chord VS Code extension with LSP and syntax highlighting
- Interactive debugger with breakpoints and trace inspection
- Determinism test mode and audit CLI commands
- Error code taxonomy and governance visibility in tools
- Documentation and debugging guides

**Why It Matters:**  
Powerful systems need good ergonomics. DX makes Chorais accessible without compromising governance or determinism.

---

## Sequencing

```
ECOS Design → ECOS + GOV Design in Parallel
            ↓
    ECOS Impl ↔ GOV Impl (overlapping)
            ↓
     Integration Tests (all three)
            ↓
      DX Implementation (in parallel)
            ↓
     RC Stabilization
```

**Key Rule:** ECOS design must precede GOV design so governance hooks are built into provider contracts from day one.

---

## Why Not Treat Governance as Overhead?

In Chorais, governance isn't about compliance theater. It's about:

- **Determinism:** Byte-identical replays across any execution
- **Versioning:** Everything is versioned (personas, providers, tools, capabilities)
- **Auditability:** Full chain-of-custody for every execution
- **Trust:** Cryptographic identity and tampering detection built-in
- **Privacy:** Least-privilege access to shared resources (PII protection)

These aren't "nice to have"—they're what makes Chorais valuable in a field where "probably correct" is the status quo.

---

## Success Looks Like

✅ Minimum 5 new providers, all versioned and traceable  
✅ Audit seals proven tamper-evident across 1000s of test executions  
✅ Replays with zero drift even with distributed state changes  
✅ VS Code extension shipping with full language support  
✅ Least-privilege boundaries preventing unauthorized access to PII  
✅ Determinism tests integrated into CI  

---

## Timeline

Total: **6–8 months** (with parallel work)

- ECOS Design: 2–3 weeks
- ECOS + GOV Implementation: 6–8 weeks each
- DX Implementation: 4–6 weeks
- Integration Testing: 3–4 weeks
- RC Stabilization: 2–3 weeks

---

## Starting Points

- Read full roadmap: `docs/deliverables/rc-0/RC-0_ROADMAP.md`
- ECOS context: Review `docs/adr/0001-0008` (registry, contracts, metadata)
- GOV context: Review `docs/adr/0009-0027` (provenance, security, governance)
- DX context: Check `conversation_history/HITL/` for existing CLI/debugger work

---

## References

- **Full Roadmap:** `RC-0_ROADMAP.md`
- **ADRs:** `docs/adr/` (27 total, covering registry, provenance, security, governance)
- **Session Logs:** `conversation_history/ECOS-*`, `conversation_history/GOV-*`, `conversation_history/DX-*`, `conversation_history/RC-release-candidate/`

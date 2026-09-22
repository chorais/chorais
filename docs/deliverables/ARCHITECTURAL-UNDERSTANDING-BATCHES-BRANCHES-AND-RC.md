# ECOS, GOV, DX, and RC Branches: Architectural Understanding

**Date:** 2026-09-17  
**Status:** Pre-Implementation Understanding  
**Audience:** Tech lead, RC planning committee, future branch leads  
**Purpose:** Establish shared mental model for all branches leading to v1.0 RC

---

## 🎯 Overview: Three Parallel Branches Leading to RC-1.0.0

Chorais v1.0 requires **three parallel branches** to mature before Release Candidate readiness:

```
BATCH G.1–G.6 (Concurrency Layer)
    ↓
BATCH H.1–H.6 (ECOS Lowering Pipeline)
    ↓
┌───────────────────────────────────────────────────────────┐
│  THREE PARALLEL BRANCHES TO RC-1.0.0                      │
│                                                            │
│  ┌─────────────────┬──────────────────┬──────────────────┐ │
│  │ ECOS            │ GOV              │ DX               │ │
│  │ (Ecosystem)     │ (Governance)     │ (Developer Exp)  │ │
│  │ Provider APIs   │ Audit + Compliance│ IDE + CLI       │ │
│  │ Plugin system   │ Trust model      │ Debugger         │ │
│  │ Registry        │ Security         │ Observability    │ │
│  └─────────────────┴──────────────────┴──────────────────┘ │
│                        ↓                                    │
│                   INTEGRATION PHASE                        │
│                   (Cross-branch tests)                     │
│                        ↓                                    │
│                  RC-1.0.0 RELEASE                          │
└───────────────────────────────────────────────────────────┘
```

---

## 🏭 BATCH H (ECOS Lowering Pipeline): What We're Doing Now

### Batch H Phases (H.1–H.6)

| Phase | Scope | Status | Acceptance |
|-------|-------|--------|-----------|
| **H.1** | Assembly → Scena lowering | ✅ COMPLETE | 23/23 tests |
| **H.2** | Persona inheritance + merge | 🟡 STARTING | 50+ tests |
| **H.3** | Scena inheritance + merge | 📋 PLANNED | TBD |
| **H.4** | EffectiveIR governance envelope | 📋 PLANNED | TBD |
| **H.5** | Round-trip validation | 📋 PLANNED | TBD |
| **H.6** | Completion summary + handoff | 📋 PLANNED | TBD |

### What Batch H Delivers
- Complete **Assembly → Scena → IR → EffectiveIR** lowering pipeline
- Deterministic persona inheritance and scena merging
- Governance metadata propagation through IR layers
- Foundation for both ECOS and GOV branches

### Batch H Critical Path
```
H.1 (complete) → H.2 (now) → H.3 → H.4 → H.5 → H.6
                              ↓
                        (Feeds ECOS + GOV)
```

---

## 🌐 ECOS Branch: Ecosystem Expansion

### What is ECOS?

**Goal:** Expand Chorais from single-provider to ecosystem-aware orchestration.

**Scope:**
- **Provider breadth:** 5+ new provider types (memory, storage, database, vector, message)
- **Plugin system:** Registry contracts with governance hooks
- **Provider discovery:** MCP-based or native registry
- **Version pinning:** Deterministic provider version selection at EffectiveIR layer
- **Governance awareness:** Every provider operation tagged with governance context

### Key Deliverables

#### 1. Provider Interface Upgrade
```python
# Current (Batch I, single provider)
class Provider:
    invoke(capability: str, args: Dict) -> Result

# ECOS Target
class ProviderV2:
    invoke(capability: str, args: Dict, context: ExecutionContext) -> Result
    on_reconnect() -> None           # Resilience hook
    on_backoff(attempt: int) -> None  # Retry hook
    provide_identity() -> str         # Cryptographic identity
```

#### 2. Registry Contracts (5+ Provider Types)
- **Memory Provider:** Ephemeral state, session cache
- **Storage Provider:** Persistent files, S3-like API
- **Database Provider:** Queries, transactions
- **Vector Provider:** Embeddings, similarity search
- **Message Provider:** Pub/sub, queues

#### 3. Governance-Aware Plugin Architecture
```python
# Each provider registers capabilities with governance context
class StorageProvider(ProviderV2):
    def invoke(self, capability: str, args: Dict, context: ExecutionContext):
        # context.governance_tags: ["pii-protected", "audit-enabled"]
        if "pii-protected" in context.governance_tags:
            # Apply PII redaction before storage
        
        # context.provenance: Full execution trace
        # Record operation in audit log
```

#### 4. Version Pinning at EffectiveIR
```python
# EffectiveIR freezes provider versions at compile-time
EffectiveIR:
    persona_metadata: {..., "model": "gpt-4", "model_version": "gpt-4-2024-08-06"}
    provider_versions: {
        "memory": "1.2.3",
        "storage": "2.0.1",
        "llm": "openai-gpt4-2024-08-06"
    }
    # Deterministic replay: Always use same versions
```

### ECOS Timeline
- **Design:** 2–3 weeks (gap analysis, contracts, design review)
- **Implementation:** 6–8 weeks (5+ providers, registry integration)
- **Testing:** 3–4 weeks (integration tests, cross-provider scenarios)
- **Total:** ~4–5 months (can overlap with GOV + DX)

### ECOS Success Criteria
- ✅ 5+ providers implemented with governance hooks
- ✅ Plugin interface updated and tested
- ✅ Registry metadata schema versioned
- ✅ Version pinning working in EffectiveIR
- ✅ Zero governance gaps (every provider action auditable)
- ✅ Deterministic replay across all providers
- ✅ Backward compatible with H.1–H.6 lowering

---

## 🔐 GOV Branch: Governance Integration

### What is GOV?

**Goal:** Harden Chorais as auditable, tamper-proof, compliant system.

**Core Promise:** Every execution is:
- ✅ **Deterministic:** Byte-identical replays, no randomness
- ✅ **Provable:** Cryptographic signatures + tamper detection
- ✅ **Auditable:** Immutable audit logs, full chain-of-custody
- ✅ **Trustworthy:** Least-privilege, capability boundaries
- ✅ **Private:** PII redaction, compliance controls

### Key Deliverables

#### 1. Audit Log Sealing (Immutable, Tamper-Evident)
```python
class AuditLogEntry:
    timestamp: DateTime
    execution_id: str
    persona: str
    action: str
    input_hash: str   # Deterministic hash of input
    output_hash: str  # Deterministic hash of output
    signature: Bytes  # Cryptographic proof
    previous_hash: str  # Chain-of-custody link
    
    @property
    def is_tampered(self) -> bool:
        """Verify hash chain intact."""
        return compute_hash(self) != self.signature
```

#### 2. Cryptographic Identity & Signature Verification
```python
class ExecutionIdentity:
    executor_public_key: Bytes
    execution_signature: Bytes
    timestamp: DateTime
    
    def verify(self) -> bool:
        """Cryptographic proof of execution origin and integrity."""
```

#### 3. Replay Determinism Validation
```python
class ReplayValidator:
    def validate_determinism_across_cycles(
        self,
        execution_id: str,
        cycles: int = 1000,
    ) -> DeterminismReport:
        """
        Run same execution 1000x, verify:
        - All outputs are byte-identical
        - All audit logs are identical (except timestamps)
        - All hashes match
        """
        # Report: 100% deterministic or identify divergence point
```

#### 4. Governance API Surface
```python
# Runtime access to governance context
runtime.audit.log_entry(category: str, details: Dict)
runtime.security.verify_signature(message: Bytes, signature: Bytes) -> bool
runtime.determinism.verify_replay_hash(expected_hash: str) -> bool
runtime.compliance.redact_pii(text: str) -> str
runtime.capability.check_permission(capability: str) -> bool
```

#### 5. PII Redaction Patterns
```python
# Declarative PII redaction rules
PII_PATTERNS = {
    "email": r"[a-z0-9]+@[a-z0-9]+\.[a-z]{2,}",
    "ssn": r"\d{3}-\d{2}-\d{4}",
    "credit_card": r"\d{4}-\d{4}-\d{4}-\d{4}",
    "phone": r"\+?[1-9]\d{1,14}",
}

# Apply redaction before audit log storage
audit_text = redact_pii(original_text, patterns=PII_PATTERNS)
```

### GOV Timeline
- **Design + Audit:** 2–3 weeks (existing governance code audit, API surface design)
- **Implementation:** 6–8 weeks (sealing, signing, boundaries, testing)
- **Integration:** 3–4 weeks (GOV + ECOS + DX cross-validation)
- **Total:** ~4–5 months (overlaps with ECOS + DX)

### GOV Success Criteria
- ✅ Audit seals tamper-detectable (1000 cycle hash verification)
- ✅ Signatures verifiable (cryptographic proof)
- ✅ Replay determinism validated (zero drift across cycles)
- ✅ Capability boundaries enforced (least-privilege)
- ✅ PII redaction working (safe audit sharing)
- ✅ Governance API surface available (runtime.audit.*, runtime.security.*, etc.)
- ✅ Zero compliance gaps

---

## 🎨 DX Branch: Developer Experience

### What is DX?

**Goal:** Make Chorais' capabilities discoverable, usable, debuggable.

**Scope:**
- **IDE Integration:** VS Code extension with LSP, syntax highlighting, diagnostics
- **Debugger:** Breakpoints, step-through, variable inspection, trace replay
- **CLI Tools:** `chord test`, `chord audit`, `chord run` with governance visibility
- **Error Visibility:** Full error taxonomy in output + recovery hints
- **Observability:** Presence dashboard with real-time execution + determinism validation

### Key Deliverables

#### 1. Chord VS Code Extension
```
Features:
- LSP support (hover docs, go-to-definition, autocomplete)
- Syntax highlighting (Chord grammar aware)
- Diagnostics (real-time error feedback)
- Snippets (assembly, persona, scena templates)
- Diff view (original vs reconstructed Chord)
```

#### 2. Interactive Debugger
```
Features:
- Breakpoints (at stage level)
- Step through (next stage, into stage, out of stage)
- Variable inspection (persona metadata, stage outputs)
- Trace replay (rewind to any point)
- Determinism checker (verify replay matches original)
```

#### 3. CLI Commands
```bash
chord test --determinism              # Verify determinism
chord audit --trace                   # Analyze audit logs
chord run --pin-versions              # Lock all provider versions
chord replay --compare                # Compare original vs replay
chord validate --governance           # Check governance compliance
```

#### 4. Error Code Taxonomy
```
Error Categories:
- PARSE_ERROR (001–099)
- INGESTION_ERROR (100–199)
- LOWERING_ERROR (200–299)
- RUNTIME_ERROR (300–399)
- GOVERNANCE_ERROR (400–499)

Each with recovery hints + links to docs.
```

#### 5. Presence Dashboard
```
UI Features:
- Real-time execution graph (stages, personas, providers)
- Determinism validation indicator
- Audit trail (scrollable, searchable)
- Governance visibility (tags, compliance status)
- Performance metrics (latency, throughput)
```

### DX Timeline
- **Design:** 1–2 weeks (MVP features, mockups)
- **IDE Extension:** 3–4 weeks (LSP, syntax, diagnostics)
- **Debugger:** 3–4 weeks (breakpoints, step, replay)
- **CLI + Dashboard:** 2–3 weeks (commands, UI)
- **Total:** ~2–3 months (can overlap heavily with ECOS/GOV)

### DX Success Criteria
- ✅ VS Code extension shipped and working
- ✅ Debugger functional (breakpoints, step-through)
- ✅ CLI tools operational (`chord test`, `chord audit`, `chord run`)
- ✅ Error codes visible in all outputs
- ✅ Presence dashboard live with governance visibility
- ✅ Determinism checker integrated
- ✅ Developer can debug without reading source code

---

## 🎬 RC-1.0.0: Release Candidate Phase

### What is RC?

**Goal:** Prepare Chorais for stable v1.0 release.

### RC Prerequisites (All Three Branches)
1. **ECOS Complete:** 5+ providers integrated, governance-aware
2. **GOV Complete:** Audit sealing, signatures, boundaries, PII protection
3. **DX Complete:** IDE, debugger, CLI, dashboard operational
4. **Integration:** All three branches tested together
5. **Determinism:** 1000+ replay cycles, zero drift

### RC Roadmap
```
ECOS-1.0.0 (Provider ecosystem)
GOV-1.0.0  (Governance + compliance)
DX-1.0.0   (Developer tools + observability)
        ↓
INTEGRATION-PHASE (Cross-branch testing)
        ↓
RC-1.0.0 (Release Candidate)
        ↓
v1.0 RELEASE
```

### RC Success Criteria (from earlier audit)
- ✅ 16/21 core requirements complete
- ✅ 1/15 secondary requirements complete
- ✅ Zero critical gaps (contradiction resolution done)
- ✅ Authentication gate passed or risk accepted
- ✅ Schema lock extended to Q3 2026
- ✅ 1000+ replay cycles verified deterministic
- ✅ Zero breaking changes from H.1–H.6
- ✅ All governance promises fulfilled
- ✅ All ecosystem providers operational
- ✅ All DX tools shipped

---

## 📊 Dependency Graph

```
BATCH H.1–H.6 (Lowering Pipeline)
    ↓
┌───┴──────┬──────────┬──────────┐
│          │          │          │
ECOS-1.0   GOV-1.0    DX-1.0   
(5+ prov.) (audit)    (IDE/CLI)
  │          │          │
  └─────┬────┴────┬─────┘
        │         │
        INTEGRATION
        (Cross test)
        │
        RC-1.0.0
        │
        v1.0 RELEASE
```

### Critical Dependencies
1. **ECOS depends on:** H.1–H.6 (lowering complete)
2. **GOV depends on:** H.1–H.6 (EffectiveIR governance envelope ready)
3. **DX depends on:** H.1–H.6 (stable IR for tooling)
4. **Integration depends on:** ECOS + GOV + DX (all complete)
5. **RC depends on:** Integration (all three branches tested together)

### Timeline Overlap
```
H.1–H.3 (concurrent)    H.4–H.6 (sequential)
    ↓                          ↓
ECOS Design (2–3w)     ECOS Implementation (6–8w)
    ↓                          ↓
GOV Design (2–3w)      GOV Implementation (6–8w)
    ↓
DX Design (1–2w)       DX Implementation (2–3w)
                       ↓
                    Integration (3–4w)
                       ↓
                    RC Stabilization (2–3w)
```

**Total Duration:** ~6–8 months with parallel execution

---

## 💡 Key Insights for Architecture

### 1. Batch H is Foundation, Not Feature
**Batch H.1–H.6** is the lowering pipeline. ECOS, GOV, DX all build on top.

Without H.1–H.6 complete:
- ❌ Cannot implement provider versioning (ECOS)
- ❌ Cannot enforce governance envelope (GOV)
- ❌ Cannot build stable IDE (DX)

### 2. ECOS and GOV are Interdependent
**ECOS design must precede GOV design** so governance hooks are baked into provider contracts from day one.

Without early coordination:
- ❌ Providers ship without governance awareness
- ❌ Retrofitting governance later is expensive
- ❌ Audit completeness at risk

### 3. DX Consumes Stable Contracts
**IDE, debugger, CLI must wait** until ECOS and GOV stabilize their APIs.

If DX starts too early:
- ❌ Tooling invalidated when APIs change
- ❌ Wasted implementation effort
- ❌ User confusion with changing CLI

### 4. Determinism is Non-Negotiable
**Every phase of H, ECOS, GOV, DX must verify determinism.**

If determinism is lost anywhere:
- ❌ Audit logs unreliable
- ❌ Replay engine broken
- ❌ Governance promises void
- ❌ Release blocker

### 5. Integration Testing is Critical
**Three branches must be tested together** before RC.

Without integration:
- ❌ Provider + governance conflicts undiscovered
- ❌ IDE tooling doesn't match runtime behavior
- ❌ Compliance gaps surface late
- ❌ RC delays

---

## 🎯 Future Tranche Windows (After RC)

### v1.1 Roadmap (Post-Release)
1. **Cognition Engine Implementation** — Currently stubbed (H.1 prompt references)
2. **HITL Framework** — Human-in-the-loop approval workflows
3. **Distributed Consensus** — Multi-instance registry replication
4. **MCP Protocol Upgrade** — Full schema negotiation, capability exchange
5. **Advanced Governance** — Runtime policy application, not compile-time only
6. **Auto-Correcting Replay** — Divergence detection + automatic healing
7. **Test Coverage Modernization** — Convert synthetic tests to wired

---

## ✅ Understanding Summary

### I Understand That:

1. **Batch H (H.1–H.6)** is the foundation lowering pipeline ✅
   - Delivers: Assembly → Scena → IR → EffectiveIR
   - Current: H.1 complete, H.2 starting
   - Critical path: Everything depends on this

2. **ECOS (Ecosystem)** expands provider breadth + governance awareness ✅
   - Delivers: 5+ providers, plugin system, version pinning
   - Depends on: Batch H complete, GOV design complete
   - Timeline: 4–5 months (overlaps with H.4–H.6)

3. **GOV (Governance)** hardens audit, security, compliance ✅
   - Delivers: Audit sealing, signatures, boundaries, PII protection
   - Depends on: Batch H complete, ECOS contracts stable
   - Timeline: 4–5 months (overlaps with ECOS + DX)

4. **DX (Developer Experience)** makes Chorais usable ✅
   - Delivers: IDE, debugger, CLI, dashboard, observability
   - Depends on: ECOS + GOV stable (APIs don't change)
   - Timeline: 2–3 months (overlaps with ECOS/GOV tail)

5. **RC-1.0.0** integrates all three branches ✅
   - Prerequisites: ECOS + GOV + DX complete + integration tested
   - Definition of done: 1000+ replay cycles deterministic, zero gaps
   - Timeline: ~6–8 months total with parallel execution

6. **Key Interdependencies** ✅
   - ECOS design → GOV design → GOV + ECOS implementation
   - H.1–H.3 concurrent → H.4–H.6 sequential (feeds ECOS/GOV/DX)
   - DX starts after ECOS/GOV stabilize contracts
   - Integration testing bridges all three
   - RC waits for all three complete

7. **Determinism is Bedrock** ✅
   - Every phase must verify: Same input → same output × 1000
   - Audit logs depend on determinism
   - Replay engine depends on determinism
   - Governance promises depend on determinism

---

## 📝 Questions I Should Ask (For Next Phase)

If proceeding with ECOS, GOV, or RC planning:

1. **ECOS:** Which provider types should be prioritized first (memory, storage, database, vector, message)?
2. **ECOS:** Should provider discovery use MCP or native registry?
3. **GOV:** What audit retention policy (keep forever, archive after X days)?
4. **GOV:** Should cryptographic signing use RSA, EdDSA, or other?
5. **DX:** What's the minimum viable IDE feature set for RC?
6. **DX:** Should debugging work on local or also support remote execution?
7. **Integration:** What's the test scenario count for cross-branch validation?
8. **RC:** What's the firm release date for v1.0 (Q4 2026, Q1 2027, flexible)?
9. **Risk:** Are there organizational dependencies or blockers we should know?
10. **Rollout:** Should v1.0 be private developer-only or open public release?

---

## 📚 Reference Materials

- **RC-0 Index:** [docs/deliverables/RC-0_INDEX.md](../RC-0_INDEX.md)
- **Architecture Decisions:** [docs/adr/](../../adr/) (27 ADRs covering registry, provenance, security, governance)
- **ECOS Branch:** [conversation_history/ECOS-ecosystem-expansion/](../../conversation_history/ECOS-ecosystem-expansion/)
- **GOV Branch:** [conversation_history/GOV-governance-integration/](../../conversation_history/GOV-governance-integration/)
- **DX Branch:** [conversation_history/DX-developer-experience/](../../conversation_history/DX-developer-experience/)
- **RC Journey:** [conversation_history/RC-release-candidate/](../../conversation_history/RC-release-candidate/)

---

**Document Owner:** Calum Shaw-MacKay (Tech Lead)  
**Status:** Ready for architecture review  
**Next Step:** Clarify remaining questions, proceed with ECOS/GOV/DX planning  
**Last Updated:** 2026-09-17


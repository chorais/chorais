# RC-0 Roadmap: Path to Release Candidate

**Status:** Future Planning  
**Last Updated:** 2026-09-17  
**Target:** Stable 1.0 Release

---

## Executive Summary

Chorais is transitioning from core runtime development toward a stable, enterprise-ready 1.0 release. The path to Release Candidate (RC-0) involves three parallel, interdependent branches that must complete before RC stabilization:

1. **ECOS** — Ecosystem Expansion (Plugin Architecture & Registry Breadth)
2. **GOV** — Governance Integration (Trust, Audit, Compliance)
3. **DX** — Developer Experience (IDE Integration, Debugging, Observability)

All three build on existing governance foundations while expanding the system's trustworthiness, extensibility, and usability. This is **not** a bureaucratic layer—it's essential infrastructure for shipping a deterministic, auditable runtime in a probabilistic field.

---

## Context: Why Governance Isn't Overhead

Chorais is built around **determinism, provenance, and auditability**—not as afterthoughts, but as first-class concerns. This matters uniquely in generative AI where:

- **Replays must be byte-identical** across runs with the same inputs
- **Versioning applies to everything**: personas, clusters, memory providers, database connectors
- **Tampering detection and audit seals** prevent post-hoc modifications
- **Least-privilege access** restricts visibility of PII in shared environments (e.g., memory or abyss items)
- **Identity and signing** must be part of the plugin/provider contract, not bolted on later

The ECOS, GOV, and DX branches ensure these guarantees are built into the first release—not retrofitted.

---

## Branch 1: ECOS (Ecosystem Expansion)

### Purpose
Expand the breadth and depth of Chorais's built-in tools, providers, and plugin ecosystem while ensuring all extensions work within the governance and provenance framework.

### Current State
Today's provider/tool ecosystem is thin:
- **Memory providers:** Only ephemeral (in-memory)
- **Abyss/storage providers:** None (no S3, blob storage, etc.)
- **Database connectors:** None
- **Interpolators:** Limited
- **Registry:** Exists, but plugin surface is incomplete

### What ECOS Delivers

#### 1. Provider Breadth
- **Memory providers:** Ephemeral, persistent, distributed (Redis, etc.)
- **Storage providers:** S3, Azure Blob, GCS, local filesystem
- **Database connectors:** PostgreSQL, MongoDB, DynamoDB, etc.
- **Query providers:** Vector DBs (Pinecone, Weaviate, ChromaDB)
- **LLM providers:** Multi-backend support (OpenAI, Anthropic, Ollama, vLLM)
- **Message brokers:** Kafka, RabbitMQ integrations

#### 2. Plugin Architecture & Registry Contracts
Each new provider type must define:
- **Metadata schema:** Capabilities, version, dependencies, author, license
- **Provenance tracking:** Which version was used, when, by whom
- **Governance gates:** Access control, least-privilege boundaries
- **Versioning rules:** SemVer constraints, compatibility matrix
- **Signature/identity:** Cryptographic identity and signing (tooling deferred to DX)
- **Monitoring hooks:** Traces, metrics, error codes

**Key design work:**
- Update plugin interface contracts (e.g., reconnect methods, backoff timing, circuit breakers)
- Define new registry object types (memory profiles, storage profiles, connector profiles)
- Establish versioning and discovery patterns for all extensions
- Create provenance sealing at ingress (Effective IR layer) to lock provider versions at scena acceptance time

#### 3. Registry Integration
- **Hub & federation support:** Multi-registry discovery and precedence
- **Metadata harmonization:** All providers/tools expose canonical metadata
- **Version pinning for replay:** Stopped scenas only resume against labeled versions they knew at ingress
- **Audit trail:** Registry lookups and version selections recorded in scena traces

#### 4. Governance Awareness
ECOS must be aware of GOV work in parallel:
- Design with audit log sealing in mind
- Support capability boundaries (e.g., memory items visible only to authorized personas)
- Enable redaction patterns for PII
- Surface identity requirements at plugin definition time

### ECOS Deliverables Checklist
- [ ] Provider breadth expansion (memory, storage, database, query, message)
- [ ] Plugin interface contract updates with governance hooks
- [ ] Registry metadata schema finalization
- [ ] Version pinning and replay semantics at Effective IR layer
- [ ] Provenance tracking in scena traces
- [ ] Registry discovery and precedence documentation
- [ ] Design audit: governance gaps and integration points for GOV

---

## Branch 2: GOV (Governance Integration)

### Purpose
Knit together all governance, audit, compliance, and security concerns into a cohesive runtime layer that is **exposed where needed and sealed where necessary**.

### Current State
Chorais has scattered governance foundations:
- **Hashing & deterministic replay:** In codebase, partially implemented
- **ADRs on provenance, security, trust, tamper detection:** 19+ ADRs (0001–0027)
- **Registry contracts:** Partially defined
- **Standard library hashing:** Exists but not comprehensively applied
- **Audit & compliance:** Gaps remain; some patterns are synthetic/unimplemented

### What GOV Delivers

#### 1. Core Governance Layers

**A. Cryptographic Identity & Signing**
- **Provider/bundle identity:** Signed manifests with cryptographic identity
- **Standard library hashing:** Deterministic hashing of all canonical tools and functions
- **Signature verification:** Runtime verification that providers haven't been tampered with
- **Trust model:** Configure which signers/registries are trusted
- **Deferred tooling:** Actual key management and signing tools live in DX; GOV provides the runtime contract

**B. Audit & Compliance**
- **Audit log sealing:** Immutable, tamper-evident logs of all meaningful runtime actions
- **Provenance tracking:** Full chain-of-custody for each scena execution
  - Input ingestion (Effective IR layer)
  - Provider/persona resolution
  - Each capability invocation
  - Output sealing
- **Replay determinism validation:** Cryptographic verification that replays match original execution
- **Tamper detection:** Hash verification, signature validation, log integrity checks

**C. Access Control & Least Privilege**
- **Capability boundaries:** Memory/abyss items locked to authorized personas/assemblies
- **Persona-scoped access:** Different departments/roles cannot see shared resource contents
- **Redaction patterns:** PII stripping from audit logs and traces
- **Identity propagation:** User/service identity flows through execution context

**D. Determinism Sealing at Ingress**
- **Effective IR locking:** Provider versions, tool versions, capability sets sealed at scena acceptance
- **Replay versioning:** Runtime enforces that restarts use only known-good versions
- **Scena acceptance gates:** Governance checks before a scena enters the system

#### 2. Runtime Implementation

**Governance API Surface** (what the runtime exposes):
- `runtime.audit.*` — Log reads, searches, verification
- `runtime.governance.*` — Trust model queries, version pinning validation
- `runtime.security.*` — Access control checks, redaction helpers
- `runtime.determinism.*` — Replay validation, hash verification

**Governance Internal Surface** (what the runtime protects):
- Audit log writes (sealed, append-only)
- Provider signature validation (internal process)
- Capability resolution (internal, enforced by least-privilege)
- Scena ingress gates (CI/enforcement)

#### 3. Audit Trail Structure
Each execution produces a sealed trace containing:
- Scena version & acceptance timestamp
- Provider/persona versions used
- Each capability invocation with inputs/outputs
- Audit log entries (user actions, access attempts, governance decisions)
- Hash chain proving no tampering

#### 4. Integration with ECOS
GOV consumes ECOS's:
- Provider metadata and versioning
- Registry contracts with provenance fields
- Capability definitions with governance hooks
- Plugin interface updates with identity requirements

### GOV Deliverables Checklist
- [ ] Audit log sealing implementation (append-only, tamper detection)
- [ ] Cryptographic identity & signing runtime contract
- [ ] Standard library comprehensive hashing
- [ ] Replay determinism validation (hash chain verification)
- [ ] Capability boundary enforcement (least privilege)
- [ ] Redaction and PII patterns
- [ ] Governance API surface (runtime.audit.*, runtime.security.*, etc.)
- [ ] Effective IR locking for provider/tool versions
- [ ] Trust model and signature verification
- [ ] Audit of existing governance code (gap analysis, synthetic methods)
- [ ] Integration tests: audit seal integrity, replay validation, tampering detection

---

## Branch 3: DX (Developer Experience)

### Purpose
Make Chorais accessible and debuggable for developers building AI systems, without compromising governance or determinism.

### Current State
- **Chord syntax highlighting:** Exists but needs updates as language evolves
- **CLI/CI tooling:** HITL branch has focused here; tools exist but scattered
- **Debugger & trace inspection:** Partial implementations
- **IDE integration:** Limited (MCP server access exists but incomplete)
- **Error messages:** Typed error codes exist but not fully integrated

### What DX Delivers

#### 1. Chord Language IDE Support
- **Syntax highlighting:** Updated for current language spec
- **VS Code extension:** Chord LSP server integration
- **Intelligent completions:** Persona, cluster, tool references with context
- **Inline diagnostics:** Scena validation as you type
- **Hover documentation:** Capability definitions, provider info, error codes

#### 2. Debugger & Trace Tools
- **Interactive debugger:** Step-through execution, breakpoints, variable inspection
- **Trace viewer:** Navigate execution paths, inspect capability invocations, audit decisions
- **Replay evaluator:** Compare original and replayed execution, show divergences
- **Determinism checker:** Highlight non-deterministic operations or versions
- **Profile analyzer:** Identify bottlenecks, provider latencies, capability costs

#### 3. CLI & CI/CD Tooling
- **Determinism test mode:** `chord test --determinism` validates replays
- **Governance audit mode:** `chord audit --trace` inspects audit logs and seals
- **Tracing output:** Structured JSON traces with full provenance
- **Redaction mode:** `chord run --redact-pii` for safe audit sharing
- **Provider pinning:** `chord run --pin-versions` locks provider versions for reproducibility
- **Signing/identity tools:** Key generation, manifest signing, trust model configuration

#### 4. Error Message & Diagnostics Integration
- **Typed error codes:** Full taxonomy from `runtime.binding.*`, `runtime.tool.*`, `runtime.execution.*`
- **Contextual help:** Error messages link to ADRs and recovery patterns
- **Governance error context:** Audit decisions, access denials, version mismatches in error output
- **Trace breadcrumbs:** Error messages include execution path and capability context

#### 5. Observability & Monitoring
- **Dashboard integration:** Presence web UI shows live execution with governance context
- **Metric export:** Prometheus endpoints for provider latencies, error rates, audit volumes
- **Log aggregation:** Structured audit logs exportable to ELK, Splunk, etc.
- **Alert rules:** Governance violations, non-determinism, tampering attempts

### DX Deliverables Checklist
- [ ] Chord VS Code extension with LSP and syntax highlighting
- [ ] Interactive debugger with step-through and breakpoints
- [ ] Trace viewer and replay evaluator tools
- [ ] CLI commands: `chord test --determinism`, `chord audit`, `chord run --pin-versions`
- [ ] Signing & identity tooling (key gen, manifest signing)
- [ ] Error code taxonomy fully integrated into CLI output
- [ ] Presence dashboard extensions for governance visibility
- [ ] Determinism checker and non-determinism detection
- [ ] Redaction tooling and PII-safe trace export
- [ ] Documentation: Chord language guide, debugging guide, audit guide

---

## Branch Sequencing & Dependencies

### Order of Execution

```
ECOS (Design & Gap Analysis)
  ↓
ECOS (Implementation) ↔ GOV (Design & Audit)
  ↓                    ↓
  ↓            GOV (Implementation)
  ↓                    ↓
  ↓→→→→→→→→→→→→→→→→→→ ↓
  └─────────────────────┤
        Integration Tests
                ↓
            DX (In Parallel)
                ↓
           RC Stabilization
```

### Key Dependencies

1. **ECOS design must precede GOV design**
   - ECOS identifies provider/plugin contract gaps
   - GOV then ensures those contracts include governance hooks
   - Minimize retrofitting by forward-planning

2. **ECOS and GOV implementation can overlap**
   - ECOS adds providers; GOV hardens governance in parallel
   - Governance work already in Chorais must be audited and surfaced (ADRs, hashing, sealing)
   - Some governance work happens during ECOS (e.g., metadata schema, provenance fields)

3. **DX can start early but depends on ECOS/GOV contracts**
   - IDE tooling can be scaffolded while ECOS/GOV are in progress
   - Final integration awaits stable provider contracts and governance API surface

4. **Integration testing bridges all three**
   - Once ECOS providers are available and GOV audit/compliance is live, integration tests verify
   - Determinism tests, audit seal integrity, tampering detection, capability boundaries
   - DX tools are validated against integration tests

---

## Governance Standing & Audit Strategy

### Existing Governance in Chorais
The system already has:
- **ADRs (0001–0027):** Registry, provenance, security, governance semantics
- **Hashing & deterministic replay:** Partial implementation
- **Standard library canonical tools:** Some hashing in place
- **Effective IR sealing:** Ingress-time locking for determinism
- **Error taxonomy:** Runtime error namespaces defined

### GOV Audit Strategy
During GOV, conduct a **comprehensive governance audit** across:
- `chorais/` — Core runtime
- `chord/` — Language compiler
- `cognition/` — Cognition engine
- `sutarti/` — Distributed runtime

For each subsystem:
1. Identify **what exists** (hashing, sealing, audit points, synthetic methods)
2. Identify **what's missing** (gaps in coverage, unimplemented methods)
3. Identify **what's broken** (dead code, non-deterministic operations)
4. Plan **staged hardening** (priority order for implementation)

### Governance Awareness in ECOS
Every ECOS tranche should include:
- **Governance concern checklist:** What audit/security/compliance hooks does this provider type need?
- **Reference to GOV design:** Link to relevant ADRs and GOV design docs
- **Versioning compliance:** Does this provider follow registry version contracts?
- **Provenance traceability:** Is this provider traceable in scena execution traces?

---

## Deliverables & Documentation Structure

### Primary Deliverables
- `docs/deliverables/rc-0/RC-0_ROADMAP.md` — This document
- `docs/deliverables/rc-0/ECOS_SCOPE.md` — ECOS detailed scope & acceptance criteria
- `docs/deliverables/rc-0/GOV_SCOPE.md` — GOV detailed scope & acceptance criteria
- `docs/deliverables/rc-0/DX_SCOPE.md` — DX detailed scope & acceptance criteria
- `docs/deliverables/rc-0/INTEGRATION_TEST_PLAN.md` — Cross-branch integration testing

### Design Documentation
- `docs/design/ecosystem/` — ECOS provider/plugin architecture
- `docs/design/governance/` — GOV audit, security, compliance design
- `docs/design/developer-experience/` — DX IDE, debugger, CLI design

### Session Logs
- `conversation_history/ECOS-ecosystem-expansion/` — ECOS session logs
- `conversation_history/GOV-governance-integration/` — GOV session logs
- `conversation_history/DX-developer-experience/` — DX session logs
- `conversation_history/RC-release-candidate/` — RC stabilization logs

### ADR References
Key existing ADRs for reference during implementation:
- **Registry & Discovery:** 0001–0008 (hub architecture, contracts, metadata, precedence)
- **Provenance & Audit:** 0009–0013 (contracts, invariants, serialization, semantics)
- **Versioning & Compatibility:** 0014–0017 (version model, deprecation, governance)
- **Security & Trust:** 0018–0027 (security gates, trust model, signatures, tamper detection)

---

## Success Criteria

### ECOS Success
- ✅ Minimum 5 new provider types fully implemented with governance contracts
- ✅ Plugin interface updated with reconnect, backoff, and identity hooks
- ✅ Registry metadata schema complete and validated
- ✅ All new providers versioned, discoverable, and traceable in execution
- ✅ Zero governance gaps identified by GOV audit

### GOV Success
- ✅ Audit log sealing implemented and tamper-detectable
- ✅ Cryptographic identity & signature verification live in runtime
- ✅ All provider/tool versions locked at Effective IR layer
- ✅ Least-privilege capability boundaries enforced
- ✅ Replay determinism validated with zero drift on integration tests
- ✅ Governance API surface exposed (`runtime.audit.*`, `runtime.security.*`)
- ✅ Comprehensive governance audit complete; no synthetic methods remain

### DX Success
- ✅ Chord VS Code extension with LSP, syntax highlighting, diagnostics
- ✅ Interactive debugger with step-through and breakpoints
- ✅ Determinism test mode and audit inspection CLI commands
- ✅ Full error code taxonomy visible in CLI
- ✅ Trace viewer and replay evaluator tools functional
- ✅ Developer documentation complete and walkthrough videos available

### Integration Test Success
- ✅ All three branches pass integration tests together
- ✅ Determinism: 1000 replay cycles show zero drift
- ✅ Audit integrity: Tampered logs detected, seals verified
- ✅ Governance: Capability boundaries enforced, PII redacted, least-privilege working
- ✅ Performance: No regressions from ECOS/GOV/DX additions

---

## Timeline & Estimation

| Phase | Branch | Estimated Duration | Notes |
|-------|--------|-------------------|-------|
| Design & Scope | ECOS | 2–3 weeks | Gap analysis, contract updates, design review |
| Design & Audit | GOV | 2–3 weeks | Audit existing code, design governance surface |
| Implementation | ECOS (Providers) | 6–8 weeks | 5+ new provider types, registry integration |
| Implementation | GOV (Audit/Security) | 6–8 weeks | Sealing, signing, capability boundaries, testing |
| Implementation | DX (IDE/Debugger) | 4–6 weeks | Can overlap with ECOS/GOV once contracts stable |
| Integration Testing | All branches | 3–4 weeks | Cross-branch validation, determinism testing |
| RC Stabilization | All branches | 2–3 weeks | Bug fixes, performance tuning, final hardening |
| **Total** | — | **6–8 months** | Parallel work reduces actual duration |

---

## Glossary

| Term | Definition |
|------|-----------|
| **ECOS** | Ecosystem expansion: providers, plugins, registry breadth |
| **GOV** | Governance integration: audit, security, compliance, trust |
| **DX** | Developer experience: IDE, debugger, CLI, observability |
| **RC-0** | Release Candidate 0: first stable release cycle |
| **Effective IR** | Canonical runtime representation; ingress point for determinism sealing |
| **Provenance** | Chain-of-custody for execution: what ran, when, by whom, why |
| **Capability** | A named function/tool exposed by a provider (e.g., `llm.generate`, `storage.write`) |
| **Persona** | Named AI entity with capability bindings (e.g., assistant, researcher) |
| **Scena** | Chord script describing orchestration logic and data flow |
| **Provider** | Plugin offering capabilities (LLM, memory, storage, database, etc.) |
| **Audit seal** | Cryptographic proof of integrity for execution traces and logs |
| **Tampering detection** | Runtime checks for unauthorized modifications to code/data/logs |
| **Least privilege** | Principle: grant minimum access needed for a task |
| **Replay** | Re-execution of a prior scena against the same inputs and versions |
| **Determinism** | Property: identical inputs + versions = identical outputs, always |

---

## References

- **README.md** — Chorais project overview
- **docs/adr/** — Architectural Decision Records (0001–0027)
- **docs/design/architecture/** — System architecture documentation
- **conversation_history/HITL/** — Human-in-the-loop session logs (DX work to date)
- **conversation_history/BRANCH-0_core-runtime/** — Core development history

---

**Document Status:** Draft  
**Last Reviewed:** 2026-09-17  
**Next Review:** Before ECOS design phase begins

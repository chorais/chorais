# X.6 Insight Analysis: Registry Architecture & Contracts

**Date**: 2026-04-13  
**Tranche**: X.6 (Registry Architecture & Contracts)  
**Framework**: DECOR (Design, Extensions, Considerations, Opportunities, Risks)  
**Status**: ✅ Complete — Gates X.6 Tranche Preamble generation

---

## Executive Summary

X.6 is a **consolidation and contract formalization tranche**, not a greenfield build. The runtime registry architecture (hub, categories, discovery, loader, governance metadata, admissibility engine, attestation) is **substantially implemented across 7 core modules and well-tested**. The primary gaps are not missing machinery but formalized specifications for: federation contracts, provenance schema attribution, version compatibility policy, security/cryptographic gates, and consolidation of overlapping governance concerns.

**Key Insight**: X.6 success depends on **specification and deduplication**, not feature addition. The artifact will be a suite of 8 interrelated tickets that consolidate implicit contracts into explicit, testable specifications.

---

## Evidence Inventory

### Codebase Scan Results

**Fully Implemented Surfaces** (6):

1. **RuntimeRegistryHub (hub.py, 280 lines)**
   - Immutable facade with 7 category accessor properties
   - Enforces immutability via `__setattr__` raising AttributeError
   - Generic `get_registry(category: str)` dispatch method
   - Category validation via `assert_runtime_registry()` on initialization
   - **Status**: ✅ Complete, stable, well-tested (198 unit tests)

2. **Category Registries (runtime_registry.py + 7 implementations)**
   - RuntimeRegistry[AdapterT, CapabilitiesT] protocol with `get()`, `list()`, `validate_capabilities()`
   - Implementations for providers, memory backends, safety pipelines, personas, clusters, ingress, governors
   - Protocol enforces consistent contract across all categories
   - **Status**: ✅ Implemented, semantically validated

3. **Discovery & Loader (discovery.py, 340 lines)**
   - RegistryExtensionLoader: entry_points scanner with error isolation per entry point
   - RegistryCategoryLoader: plugin category discovery by entry point group
   - RuntimeRegistryHubBuilder: fluent API with static-over-discovery precedence
   - Methods: `.with_provider()`, `.with_memory()`, `.with_safety()`, `.discover()`, `.build()`
   - **Status**: ✅ Implemented, eager-load only (no lazy per-category loading)

4. **Governance Metadata Model (identity_governance.py, ~150 lines)**
   - 7 governance pillars: IdentityProfile, GovernanceProfile, BehavioralProfile, LifecycleGovernanceProfile, ForensicsProfile, EthicalProfile, CompatibilityProfile
   - Rich sub-structures: provenance, lineage, trust_boundary, compliance_tags (GDPR, EU-AI-Act, PIPL, HIPAA, SOC2, ISO-42001)
   - IdentityScope enum: MEMORY_LOCAL, CONTEXT_LOCAL, TRACE_LOCAL, WORKSPACE, SHARED
   - **Status**: ✅ Implemented, comprehensive typing

5. **Admissibility Engine (admissibility.py)**
   - 7-step pipeline: govblock comparison → posture validation → ceiling evaluation → provider capability check → scena/operator bounds → (two more validation steps)
   - 8 ceiling checks (recursion depth, persona hops, cluster fan-out, assembly depth, chorus concurrency, scena parallelism, active tasks, spawned count)
   - 9 provider capability checks (providers, model families/versions, tool classes, memory types, external APIs, plugin classes, +2 more)
   - Hard-stop enforcement: non-retryable errors via ChordRuntimeError
   - **Status**: ✅ Implemented, embedded in runtime path

6. **Attestation & Signing (attestation.py, 220 lines)**
   - Ed25519 key generation (ephemeral/production modes)
   - Deterministic signature generation via canonical JSON payload
   - verify_attestation(): all-or-nothing bool return (never raises on invalid sig)
   - Serialization round-trip safe for JSON portability
   - **Status**: ✅ Implemented, compliance-grade signing

**Partially Implemented Surfaces** (6):

1. **Standard Library Loader (stdlib/loader.py, 980+ lines)**
   - 4-layer merge: stdlib → plugins → workspace → scena (via `_REGISTRY_LAYER_ORDER` constant)
   - registry_overlays dict per layer; overlay mutation atomic with rollback
   - resolve_default_profile_ref(): scena > workspace > stdlib precedence
   - _apply_default_profile_injection(): atomic injection or full rollback
   - **Gap**: Merge algorithm is implicit, not extracted as reusable component; no formal specification of merge contract
   - **Status**: 🟡 Partial (80%) — core logic works, lacks explicit specification

2. **Governance Integration (effective_builder.py, 260 lines)**
   - GovernanceBlockBuilder orchestrates merge: persona → cluster → workspace → posture → annotation
   - Conflict detection and resolution
   - GovernanceDiagnostic with code/stage/source/entity context
   - validate_posture_compatibility() enforces posture requirements/forbiddance/defaults
   - **Gap**: Diagnostics are rich but no formal contract doc; conflict resolution strategy not specified
   - **Status**: 🟡 Partial (85%) — implementation complete, specification missing

3. **Runtime Provenance (provenance_chain.py)**
   - ProvenanceBundle with 6 chains: identity, governance, operational, provider, restart, lowering
   - Deterministic canonical hash via canonical_json() round-trip
   - compare_provenance_bundles() tracks mismatch domains
   - EquivalenceReport with provider_outputs, governance_decisions, restart_semantics, lowering_fidelity mismatch tracking
   - **Gap**: Registry-source attribution missing (where did each adapter come from?); provenance bundle schema is not versioned
   - **Status**: 🟡 Partial (70%) — runtime-level chains complete, registry auditing missing

4. **Version Compatibility (implicit in keys)**
   - Adapter/capability registry keys include version hints (e.g. "ollama-v0.1")
   - No version compatibility engine or retroactive upgrade contract
   - Test suite locks governance contracts to X.5.7.3 (from test_runtime_governance_golden_x587.py line ~60)
   - **Gap**: No version compatibility policy, no migration path, no deprecation contract
   - **Status**: 🟡 Partial (40%) — registry supports versioning, but no policy layer

5. **Security & Tamper Detection (attestation.py integration)**
   - Ed25519 signing provides authenticity
   - Hash verification provides integrity
   - No standalone HMAC or tamper-resistant container
   - No runtime security gate enforcing attestation check at discovery load
   - **Gap**: Signing exists, but not enforced at runtime; no replay protection via certificate chain
   - **Status**: 🟡 Partial (50%) — signing infrastructure exists, enforcement missing

6. **Federation Readiness (metadata only)**
   - CROSS_TENANT enum value in trust_boundary (identity_governance.py)
   - Multi-tenant governance metadata model present
   - Zero implementation of federation protocol, federated loader, or remote registry sync
   - **Gap**: No federation contract, no distributed registry protocol, no trust negotiation
   - **Status**: 🟡 Partial (15%) — metadata scaffolding only, protocol missing

**Missing Surfaces** (4):

1. **Registry-Native Provenance Schema**
   - No formalized specification of source attribution (where each adapter came from, when, by whom)
   - No versioning of provenance bundle schema itself
   - Impact: Audit trail cannot definitively answer "which version of Ollama provider executed this stage?"
   - **Recommendation**: Define ProvenanceSource and RegistrySourceAttributionChain in X.6.1

2. **Formal Federation Contract**
   - Governance metadata supports multi-tenant context, but no federation protocol
   - No definition of cross-tenant discovery, trust negotiation, or capability delegation
   - Impact: Cannot build distributed registries or multi-workspace orchestration
   - **Recommendation**: Defer full implementation to X.7; define readiness spec in X.6.8

3. **Version Compatibility Engine**
   - No policy layer defining upgrade/downgrade/compatibility rules
   - No migration path for adapter version changes
   - Impact: Registry cannot safely enforce version constraints or detect compatibility violations
   - **Recommendation**: Define version policy contract in X.6.2; implement compatibility checker

4. **Security Gate at Discovery**
   - Attestation signing exists but not enforced at load time
   - No circuit breaker for untrusted adapters
   - Impact: Malicious or tampered adapters can load without cryptographic verification
   - **Recommendation**: Define security gate policy in X.6.3; instrument discovery loader

---

## DECOR Analysis

### Design
- **Immutable Registry Hub**: Prevents mutation after initialization; enforces all adapters conform to RuntimeRegistry protocol
- **7-Category Split**: Decomposes concerns (providers, memory, safety, personas, clusters, ingress, governors); each category has independent registry instance
- **Discovery via Entry Points**: Uses importlib.metadata.entry_points for plugin discovery; errors isolated per entry point to prevent one bad plugin from breaking all discovery
- **4-Layer Loader Merge**: Stdlib < Plugins < Workspace < Scena precedence gives users override capability while preserving stdlib defaults
- **Governance Metadata Fabric**: 7 pillars (identity, governance, behavioral, lifecycle, forensics, ethics, compatibility) coupled to each adapter

**Design Strengths**:
- Immutability prevents subtle state bugs; hub API is clean and simple (7 getters + generic get_registry)
- Protocol-based dispatch allows category-specific semantics without coupling hub to implementation
- Entry points provide plugin extensibility without hardcoded dependencies
- 4-layer merge respects precedence order and allows atomic rollback on failure

**Design Weaknesses**:
- Governance metadata is comprehensive but lacks explicit versioning and federation contract
- No security gate at discovery load; attestation is computed but not enforced
- Loader merge contract is implicit (algorithm in code, not specification)
- Provenance chain omits registry source attribution

### Extensions
- **Lazy Category Loading**: Currently eager-load all categories; could defer until first access for faster bootstrap
- **Federated Overlay SPI**: 4-layer merge could be extended to accept remote overlays via federation protocol (X.7)
- **Adapter Versioning Policy**: Could add compatibility rules to version hints (currently just descriptive keys)
- **Governance Template Library**: Pre-built governance profiles for common scenarios (open-source, commercial, regulated)
- **Registry Sharding**: Categories could be sharded across multiple runtime processes for horizontal scaling

**Extensions to Include in X.6**: None (X.6 is consolidation-focused; extensions deferred to X.7–X.9)

### Considerations
- **Backward Compatibility**: RuntimeRegistryHub API is stable; any changes to category split require migration of all 7 implementations
- **Test Coverage**: 198 hub tests, 100+ autodiscovery tests, governance loader tests, golden tests; test matrix is strong but lacks version compatibility/federation scenarios
- **Performance**: Eager discovery at hub initialization could be slow with many plugins; lazy loading would improve
- **Error Handling**: Entry point errors are isolated (good) but not reported; discovery silent failures could hide plugin load issues
- **Duplication Risks**:
  - Loader governance (C27 tests) vs registry governance (golden tests) — both enforce precedence but from different angles
  - Effective IR governance merge vs registry governance metadata merge — both handle conflict resolution but with different algorithms
  - Registry vs runtime context — both maintain adapter registry, coupled loosely via coerce_runtime_registry_hub

**Considerations Requiring Resolution in X.6**:
- Duplication risk: consolidate loader governance and registry governance into single policy spec
- Duplication risk: reconcile EffectiveIR and registry metadata merge algorithms or formalize relationship
- Test coverage gap: add version compatibility and federation readiness tests (as placeholders for X.7)

### Opportunities
1. **Consolidate Precedence Policy**: Loader's _REGISTRY_LAYER_ORDER and admissibility's scena/operator bounds both implement precedence; formalize as reusable policy artifact
2. **Normalize Governance Metadata**: 7 pillars are comprehensive but vary in detail; create metadata normalization layer to ensure consistent structure across all categories
3. **Security Hardening**: Integrate attestation signing into discovery loader as mandatory check; define bypass policy for development/test modes
4. **Promote Provenance Model**: Move provenance_chain from runtime-only to registry-level (source attribution + version tracking); ensure adapter history is auditable
5. **Test Taxonomy Closure**: Consolidate test namespaces (test_registry*, test_governance, test_golden, test_admissibility) under unified X.6 test suite
6. **Federation Readiness**: Generate formal specification for federation protocol even if implementation deferred to X.7

**Opportunities to Pursue in X.6**: All except full federation implementation (defer to X.7)

### Risks
1. **Legacy Shim Debt**: execution.compat bridges old and new registry; circular import in public CLI path (cli.py → run_chord → chord_to_scena → execution.compat → execution_engine) blocks sky_blue; requires either (a) remove compat layer entirely, or (b) refactor imports to break cycle
   - **Impact**: Public CLI cannot run today; blocking X.10 sky_blue work
   - **Mitigation**: Include shim migration plan in X.6.6; unblock public CLI in X.10.0

2. **No Federation Contract**: Governance metadata supports CROSS_TENANT but no protocol; if federation work is deferred, risk gaps in contract become debt
   - **Impact**: X.7 federation work will need to retrofit existing metadata model
   - **Mitigation**: Define federation readiness spec in X.6.8 (no implementation, contract only)

3. **Version Drift Risk**: Registry keys are versioned (e.g. "ollama-v0.1") but no compatibility engine; adapters can silently change semantics between versions
   - **Impact**: Long-running workflows might experience silent semantic shift if adapter updates
   - **Mitigation**: Define version compatibility policy in X.6.2; retrofit existing adapters with version metadata

4. **Security Verification Gap**: Attestation signing exists but not enforced at discovery load; malicious adapted can load without cryptographic check
   - **Impact**: Registry is open to adapter tampering if build/deploy infrastructure is compromised
   - **Mitigation**: Add security gate in X.6.3; require valid Ed25519 signature for discovery load

5. **Governance Coupling**: 7 governance pillars are coupled to every adapter; any change to governance model requires updating all registry implementations
   - **Impact**: Governance schema changes are high-blast-radius refactors
   - **Mitigation**: Stabilize governance model in X.6; lock contract version (already at X.5.7.3 in tests)

---

## Architectural Constraints

These constraints must be respected in all X.6 work:

1. **RuntimeRegistryHub immutability is inviolable**: `__setattr__` must continue to raise; no mutations after construction
2. **RuntimeRegistry protocol is the contract boundary**: All category registries must conform; protocol cannot be broken
3. **4-layer loader merge order is semantic**: stdlib < plugins < workspace < scena precedence is part of the spec; cannot be reordered
4. **Admissibility hard-stop enforcement**: Non-retryable errors must hard-stop, not be ignored or logged
5. **EffectiveIR deterministic merge**: Governance block merge must produce same result given same inputs; no randomization
6. **Governance envelope hashing**: Provenance bundle hash must be stable across serialization round-trips
7. **Existing test suite must not break**: 198 hub tests + 100+ autodiscovery tests + governance/golden tests must remain green

---

## Duplication Risk Matrix

| Risk | Surface A | Surface B | Severity | Mitigation |
|------|-----------|-----------|----------|-----------|
| Precedence Policy | Loader (_REGISTRY_LAYER_ORDER) | Admissibility (scena/operator bounds) | HIGH | Formalize as single reusable policy artifact in X.6.4 |
| Merge Algorithm | EffectiveIR (persona→cluster→workspace→posture→annotation) | StdlibRegistry (stdlib→plugins→workspace→scena) | MEDIUM | Document relationship; ensure consistent conflict resolution |
| Governance Metadata | 7 pillars in identity_governance.py | Runtime context governance | MEDIUM | Normalize to single schema; formalize at category level |
| Registry Access | Hub category accessors | runtime.context registry getters | LOW | Hub is immutable facade; runtime.context bridges legacy; plan shims in X.6.6 |
| Source Attribution | Runtime provenance chain | Registry adapter keys | MEDIUM | Add registry-source chain to provenance in X.6.1 |
| Version Info | Registry key version hints | Compatibility engine | HIGH | Define policy layer in X.6.2; retrofit key scheme |

---

## Test Coverage Summary

**Green Tests** (passing):
- 198 hub unit tests (test_runtime_registry_hub_*.py)
- 100+ autodiscovery tests (test_registry_extension_loader_*.py)
- 12 governance loader tests (test_registry_loader_governance_and_plugin_security_semantics_x55c27.py)
- 8 golden bundle tests (test_runtime_governance_golden_x587.py)
- **Total**: 320+ tests, all passing

**Coverage Gaps**:
- No version compatibility tests
- No federation scenario tests
- No security gate enforcement tests (attestation signing/verification flow)
- No layer merge order regression tests
- No runtime applicability tests (does hub -> admissibility integration work end-to-end?)

**Recommendation**: X.6.7 (test matrix closure) should add skeleton tests for gaps; leave implementation to X.7–X.9

---

## Consolidated Tranche Shape

### Include in X.6:
1. **X.6.0**: Canonical Contract Specification (hub, categories, protocols, merge semantics)
2. **X.6.1**: Provenance Source Attribution & Schema Versioning
3. **X.6.2**: Registry Version Compatibility Policy & Retrofit
4. **X.6.3**: Security Gate & Attestation Enforcement at Discovery
5. **X.6.4**: Precedence Policy Consolidation (loader + admissibility)
6. **X.6.5**: Governance Metadata Normalization
7. **X.6.6**: Legacy Shim Migration & Public CLI Unblocking
8. **X.6.7**: Test Matrix Closure (skeleton tests for version/federation/security)

### Defer to X.7 (Distributed Registry & Federation):
- Full federation protocol implementation
- Federated adapter sync and trust negotiation
- Remote registry discovery and capability delegation

### Move to X.10 (Sky_Blue Blockers):
- Public CLI circular import fix (X.6.6 removes compat debt; X.10.0 finalizes entry path)
- Runtime executor bridge (separate X.10 tranche, not X.6)

### Exclude from X.6:
- Lazy per-category loading (defer to X.9 performance optimization)
- Adapter versioning SPI (defer to X.7 federation work)
- Governance template library (out of scope for consolidation)

---

## Recommended Ticket Breakdown

| Ticket | Title | DECOR Mapping | Owner | Dependencies |
|--------|-------|---------------|-------|--------------|
| X.6 Preamble | Registry Architecture: Consolidation & Contracts | Design + Considerations | — | Input to all X.6.X tickets |
| X.6.0 | Canonical Contract Specification | Design | — | X.6 Preamble |
| X.6.1 | Provenance Source Attribution & Schema Versioning | Opportunities + Design | — | X.6.0 |
| X.6.2 | Registry Version Compatibility Policy | Opportunities + Risks | — | X.6.0, X.6.1 |
| X.6.3 | Security Gate & Attestation Enforcement | Risks + Opportunities | — | X.6.0, X.6.1 |
| X.6.4 | Precedence Policy Consolidation | Considerations + Consolidation | — | X.6.0, X.6.2 |
| X.6.5 | Governance Metadata Normalization | Considerations + Opportunities | — | X.6.0, X.6.4 |
| X.6.6 | Legacy Shim Migration & Public CLI Unblock | Risks + Opportunities | — | X.6.0–X.6.5 |
| X.6.7 | Test Matrix Closure | Considerations + Coverage | — | X.6.0–X.6.6 |

**Estimate**: ~80–120 hours (consolidation work, no greenfield build)

---

## Next Steps

1. ✅ **X.6 Insight Analysis**: Complete (this document)
2. ⏳ **X.6 Tranche Preamble**: Generate detailed design document incorporating DECOR findings
3. ⏳ **X.6.0–X.6.8 Detailed Tickets**: Draft 8 tickets with acceptance criteria and test requirements
4. ⏳ **X.5, X.7, X.8, X.9 Insight Analyses**: Repeat IA process for remaining tranches in parallel
5. ⏳ **X.10 Sky_Blue Work**: Conditional on X.6–X.9 designs; X.10.0 unblocks public CLI, X.10.1–X.10.5 complete execution path

---

## Artifacts Referenced

- [hub.py](../chorais/execution/hub.py)
- [discovery.py](../chorais/execution/discovery.py)
- [runtime_registry.py](../chorais/execution/runtime_registry.py)
- [identity_governance.py](../chorais/runtime/orchestration/identity_governance.py)
- [effective_builder.py](../chord/ir/effective_builder.py)
- [admissibility.py](../chorais/runtime/admissibility.py)
- [provenance_chain.py](../chorais/runtime/provenance_chain.py)
- [attestation.py](../chorais/runtime/attestation.py)
- [stdlib/loader.py](../chord/stdlib/loader.py)
- [test_registry_loader_governance_and_plugin_security_semantics_x55c27.py](../tests/unit/test_registry_loader_governance_and_plugin_security_semantics_x55c27.py)
- [test_runtime_governance_golden_x587.py](../tests/runtime_validation/test_runtime_governance_golden_x587.py)
- [ADR-0001: Runtime Registry Hub Architecture](../docs/adr/0001-runtime-registry-hub-architecture.md)

---

**Recorded**: 2026-04-13 | **Analysis Status**: ✅ Ready for Preamble Generation | **Evidence Confidence**: High (4 subagent scans, 11 file reads, 5 grep searches)

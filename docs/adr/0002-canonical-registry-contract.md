# ADR-0002: Canonical Registry Contract

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Registry Architecture & Contracts  
**Deciders**: Runtime Architecture Team, GC (Agent)

---

## Context

### Problem

By the end of X.5, the Chorais registry had become **powerful but fragmented**:

- The RuntimeRegistryHub was immutable and well-designed ✅
- 7 category registries existed and were type-safe ✅
- Plugin discovery via entry_points worked ✅
- 4-layer stdlib loader (stdlib → plugins → workspace → scena) was functional ✅

**BUT**:

- There was **no unified contract** for what a registry entry *is*
- Governance metadata was rich but **not formalized in registry contract**
- Provenance, versioning, security were **implicit not explicit**
- Precedence rules existed but were **scattered across modules** (loader, discovery, hub, admissibility)
- **No federation contract** for multi-source registries
- **No clear shim migration path** for legacy code

This fragmentation creates risks:
1. **Duplication**: Precedence rules live in multiple places (loader vs admissibility)
2. **Invisibility**: Security/provenance requirements are implicit
3. **Drift**: Governance metadata shape varies across categories
4. **Unmaintainability**: No single source of truth for "what is a registry entry?"

### Historical Context

- **X.5.x**: Registry was implemented; governance metadata evolved organically
- **X.6.IA**: Insight Analysis identified 6 implemented + 6 partially implemented + 4 missing surfaces
- **X.6 Preamble**: Established X.6 as "consolidation and contract formalization" tranche
- **Now (X.6.0)**: Defining the canonical contract that consolidates all prior work

### Design Constraints

1. **Backward Compatibility**: Existing RuntimeRegistryHub API must remain unchanged
2. **Forward Compatibility**: Contract must enable X.7 (federation), X.8 (execution), X.9 (governance tooling)
3. **Immutability**: RuntimeRegistryHub immutability inviolable
4. **Determinism**: All operations must be deterministic (same input → same output)
5. **Auditability**: All changes must be recorded in provenance

---

## Decision

**Adopt the Canonical Registry Contract as the single authoritative specification for all registry operations.**

The contract specifies:

### 1. Unified Registry Entry Schema

All registry entries conform to:
```
RegistryEntry:
  id, category, namespace, version, metadata, provenance, security, adapter_config, created_at, updated_at
```

- **No variations per category**: A provider, memory backend, and safety pipeline all have same schema
- **Metadata is mandatory**: All 7 governance pillars + compatibility required
- **Provenance is immutable**: 6-chain audit trail, deterministically hashable
- **Security is explicit**: Signature, tamper detection, trust boundaries
- **Versioning is formal**: SemanticVersion with compatibility rules

### 2. Unified Governance Metadata Model

All entries carry **7 governance pillars** (not category-specific):

1. **Identity**: Who/what principal? What scope?
2. **Governance**: Risk? Impact? Compliance? Auditability?
3. **Behavioral**: Deterministic? Idempotent? Timeouts?
4. **Lifecycle**: Created when? Deprecated when? Retired when?
5. **Forensics**: Execution history? Failure rate?
6. **Ethics**: Bias assessment? Fairness? Transparency?
7. **Compatibility** (extension): Version rules, deprecation, retirement

### 3. Unified Precedence Model

Registry lookups follow deterministic 4-layer precedence:

```
scena > workspace > plugins > stdlib
```

- Later layers override earlier layers
- Lookup stops at first match
- No ambiguity (transitive, antisymmetric, total order)

### 4. Unified Provenance Model

Every entry carries 6 immutable audit chains:

- **Identity Chain**: Principal/identity changes over time
- **Governance Chain**: Governance decisions/overrides
- **Operational Chain**: Load, validate, cache, serve actions
- **Provider Chain**: Provider-specific actions
- **Restart Chain**: Restart/recovery events
- **Lowering Chain**: Adaptation for execution

Plus **source attribution**:
- Where did this entry come from? (stdlib, workspace, scena, remote:tenant-x, etc.)
- When? (timestamp)
- What hash for verification? (deterministic artifact hash)

### 5. Unified Version Compatibility Model

All entries use **Semantic Versioning** with explicit policy:

- Format: `major.minor.patch[-prerelease]`
- Compatibility rule: Major version must match
- Forward-compat within major: version 2.1.0 compatible with requirement 2.0.0
- Deprecation: Optional, with grace period
- Retirement: Hard-stop rejection

### 6. Unified Security Model

All entries have explicit security metadata:

- **Signature** (optional but recommended): Ed25519 signature over entry hash
- **Tamper Detection** (mandatory): Flag if tampering detected (hard-stop if True)
- **Trust Boundaries** (mandatory): "internal" | "external" | "cross-tenant"
- **Manifest Verification** (mandatory): Was signature verified?
- **Security Gate** (X.6.3): Enforce verification at discovery load time

### 7. Federation Readiness (Contract Only)

Define the contract (not implementation) for multi-source registries:

- **Registry Source**: Where entries come from (local, remote, federated)
- **Trust Levels**: How much to trust sources (trusted, authorized, guest)
- **Conflict Arbitration**: What if local and remote define same entry? (local_wins | remote_wins | merge | manual)
- **Forward-Compatibility**: Contract enables X.7 federation protocol

### 8. Shim Boundary & Migration (Contract Only)

Inventory existing shims and their lifecycle:

- **Shim: execution.compat** (bridges old/new registries)
- **Shim: bootstrap.run_chord** (no-op executor)
- **Lifecycle**: Active → Deprecated → Removed
- **Migration Path**: How code transitions from shim to non-shim path

---

## Rationale

### Why a Single Contract?

**Single source of truth**: When in doubt about registry entry structure, check the canonical contract. No more searching multiple modules.

**Consistency**: All entries follow same schema, so code can assume consistent structure.

**Evolvability**: Future changes are isolated to contract; implementations follow.

**Governance**: Contract explicitly encodes governance requirements (not optional or ad-hoc).

### Why These 8 Components?

1. **Entry schema** → Defines structure
2. **Metadata model** → Encodes governance requirements
3. **Precedence model** → Specifies lookup order (consolidates duplicate logic)
4. **Provenance model** → Enables replay and tamper detection
5. **Version model** → Enables upgrade/downgrade decisions
6. **Security model** → Enables cryptographic enforcement
7. **Federation** → Enables future multi-source registries
8. **Shims** → Clears migration path for legacy code

Together, they form a **complete, coherent, governance-first contract**.

### Why 7 Governance Pillars?

- **Identity** (1): Needed to know who/what is executing
- **Governance** (1): Needed for compliance, risk assessment
- **Behavioral** (1): Needed for execution planning (determinism, idempotency)
- **Lifecycle** (1): Needed for deprecation/retirement
- **Forensics** (1): Needed for debugging, SRE, audits
- **Ethics** (1): Needed for responsible AI, bias assessment
- **Compatibility** (1 extension): Needed for versioning

7 is not too few (would lose visibility) and not too many (would be overwhelming).

### Why Deterministic Hashing?

Enables **replay validation**: Hash provenance before/after execution; if hashes match, execution was deterministic.

Enables **tamper detection**: If stored hash ≠ computed hash, entry was modified.

Enables **caching**: Same hash = same results (deterministic).

### Why Immutable Entries?

Prevents **subtle state bugs**: Registry state is predictable.

Enables **replaying**: Can re-execute with confidence (state doesn't change under us).

Simplifies **reasoning**: No need to track state changes.

---

## Consequences

### Positive Consequences

1. **Clarity**: Single source of truth for "what is a registry entry?" No more ambiguity.

2. **Consistency**: All entries follow same schema; code expects consistent structure.

3. **Governance**: Governance requirements are explicit in contract, not implicit.

4. **Auditability**: Provenance chains provide complete audit trail.

5. **Replay**: Deterministic hashing enables validation of replay equivalence.

6. **Tamper Detection**: Signatures enable detection of entry tampering.

7. **Federation-Ready**: Contract positions system for X.7 federation work.

8. **Consolidation**: Scattered logic (precedence in 3 places) is unified.

### Negative Consequences

1. **Complexity**: Contract is large and detailed (25 invariants, 8 components). Learning curve is steep.

2. **Backward Compat Burden**: Existing code written before contract must be validated against contract.

3. **Performance**: 25 invariant checks at load time could be expensive (mitigation: cache validation results).

4. **Migration Effort**: Moving from implicit to explicit governance requires effort (X.6.1–X.6.8).

### Mitigations

1. **Documentation**: Extensive docs and diagrams help learning curve.

2. **Validation Tests**: 25 invariants + test suite validate contract adherence.

3. **Lazy Validation**: Can defer some checks to first use (not critical path).

4. **Gradual Migration**: X.6.1–X.6.8 proceed in parallel, not sequential bottleneck.

---

## Alternatives Considered

### Alternative 1: Minimal Contract (Version + Config Only)

Keep registry entries simple: just version + adapter_config (7 fewer pillars, no provenance).

**Rejected**: Loses governance visibility, cannot enforce compliance, breaks admissibility.

### Alternative 2: Per-Category Schema Variants

Each category defines its own entry schema (provider entries differ from memory entries).

**Rejected**: Creates inconsistency, complicates dispatch logic, duplicates governance.

### Alternative 3: Runtime Governance Checks

Skip governance metadata in registry; add all checks at runtime admissibility gate.

**Rejected**: Pushes governance burden to runtime (slower), harder to reason about, governance becomes invisible in data.

### Alternative 4: Non-Deterministic Hashing

Allow varying hash algorithms or hash implementations per source.

**Rejected**: Makes replay validation unreliable, breaks tamper detection.

---

## Implementation Plan

### X.6.0 (This Ticket)
- [x] Define RegistryEntry, RegistryMetadata, RegistryVersion, RegistrySecurity, RegistryProvenance, RegistrySource
- [x] Define 25 invariants
- [x] Specification document (contract, metadata, precedence, provenance, versioning, security, federation, errors)
- [x] Design document (architecture, rationale, examples)
- [x] Error model (9 error types)
- [x] 8 ADRs (this one + 7 others)
- [x] Diagrams (8 Mermaid diagrams)

### X.6.1 (Provenance)
- [ ] Implement canonical_hash() deterministic hashing
- [ ] Implement is_replay_equivalent() validation
- [ ] Provenance serialization/deserialization
- [ ] Source attribution tracking

### X.6.2 (Versioning)
- [ ] Implement CompatibilityChecker.check_compatibility()
- [ ] Version upgrade/downgrade logic
- [ ] Deprecation grace period handling
- [ ] Retirement hard-stop

### X.6.3 (Security)
- [ ] Implement security gate at discovery load time
- [ ] Signature verification integration
- [ ] Tamper detection activation
- [ ] Trust boundary enforcement

### X.6.4 (Precedence)
- [ ] Consolidate precedence rules (loader + admissibility)
- [ ] Unify precedence across all registry operations
- [ ] Add precedence conflict detection

### X.6.5 (Metadata)
- [ ] Normalization of governance metadata across categories
- [ ] Metadata schema enforcement
- [ ] Pillar consistency validation

### X.6.6 (Shims)
- [ ] Shim inventory and lifecycle
- [ ] Migration path documentation
- [ ] Deprecation warnings

### X.6.7 (Tests)
- [ ] Test matrix closure
- [ ] Skeleton tests for versioning/federation
- [ ] Invariant validation tests

### X.6.8 (Federation)
- [ ] Federation readiness spec
- [ ] Federated registry contract
- [ ] Forward-compatibility validation

---

## Validation

### How Will We Know This Worked?

1. **Consistency**: All registry entries conform to canonical schema. Zero ad-hoc variations.

2. **Tests Pass**: All 320+ existing tests pass; no breaking changes to hub API.

3. **Invariants Validated**: All 25 invariants are checked at load time; violations raise errors.

4. **Governance Visible**: Looking at any registry entry, governance requirements are explicit and understandable.

5. **Federation-Ready**: X.7 team confirms contract enables federation protocol design without modification.

6. **Shim Boundaries Clear**: Every shim has documented lifecycle and migration path.

---

## References

- [Canonical Registry Contract Specification](../docs/design/x6-canonical-registry-contract-specification.md)
- [Canonical Registry Design Document](../docs/design/x6-canonical-registry-architecture-design.md)
- [Canonical Registry Invariants](../docs/specs/registry/canonical-registry-invariants.md)
- [X.6.0 Ticket](../.fugue/history/2026-04-13-branch-0-x6-0-ingestion-session-log.md)
- [X.6.IA Insight Analysis](../.fugue/history/2026-04-13-branch-0-x6-insight-analysis.md)

---

**Status**: Proposed | **Decision**: Adopt Canonical Registry Contract | **Next**: X.6.1–X.6.8 implement components

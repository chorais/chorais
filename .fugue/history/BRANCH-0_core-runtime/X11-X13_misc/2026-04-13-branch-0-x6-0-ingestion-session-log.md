# X.6.0 Ticket Ingestion Session Log

**Date**: 2026-04-13  
**Ticket**: X.6.0 — Canonical Registry Contract Specification  
**Status**: ✅ Ingested; Ready for Implementation  
**Dependencies**: X.6.IA (complete), X.6 Preamble (complete)

---

## Ticket Summary

**X.6.0** is the foundational, contract-defining ticket for the entire X.6 tranche.

It does **not** implement; it **specifies**.

All work in X.6.1–X.6.8 derives directly from the contracts, data models, invariants, and interfaces defined here.

---

## Scope Breakdown

### **In Scope** (8 Contract Categories)

1. **Canonical Registry Entry Contract**
   - Unified schema for all registry entries
   - Identity, category, version, metadata, provenance, security, compatibility, governance
   - Single authoritative definition

2. **Canonical Registry Metadata Model**
   - 7 governance pillars + compatibility + provenance extensions
   - Unified typed structure across all category registries
   - Invariants and constraints

3. **Canonical Precedence Model**
   - Single model unifying: loader precedence, discovery precedence, runtime registry hub, overlays, plugin overrides
   - Deterministic ordering rules
   - Conflict resolution semantics

4. **Canonical Registry Provenance Model** (Contract Only)
   - Defines provenance schema and structure
   - Does NOT implement provenance serialization (X.6.1)
   - Source attribution, audit trail, deterministic hashing spec

5. **Canonical Registry Version Compatibility Model** (Contract Only)
   - Major/minor versioning semantics
   - Compatibility evaluator interface (not implementation)
   - Deprecation lifecycle model

6. **Canonical Registry Security Model** (Contract Only)
   - Signature verification requirements
   - Tamper detection semantics
   - Trust boundaries and manifest structures

7. **Federation Readiness Contract**
   - Registry source model
   - Trust level definitions
   - Conflict arbitration rules
   - Precedence boundaries
   - Forward-compatible extension points

8. **Shim Boundary & Migration Contract**
   - Inventory of existing shims
   - Purpose of each shim
   - Lifecycle definition
   - Migration path and deprecation strategy

### **Out of Scope** (Implementation Deferred to X.6.1–X.6.8)
- Provenance serialization (X.6.1)
- Version compatibility evaluator code (X.6.2)
- Signature verification implementation (X.6.3)
- Precedence consolidation code (X.6.4)
- Federation resolver implementation (X.7)
- Shim migration execution (X.6.6)

**Critical Rule**: X.6.0 produces **specifications** and **data models**; it does not produce **implementations**.

---

## Deliverables (9 Categories)

### **A. Canonical Registry Contract Specification Document**
- **Format**: Formal specification (markdown, ~5000 words)
- **Contents**:
  - Registry entry schema (all fields, types, constraints)
  - Metadata schema (governance model, compatibility, provenance)
  - Provenance schema (identity chain, governance chain, operational chain, provider chain, restart chain, lowering chain)
  - Version schema (major/minor/patch versioning model)
  - Security schema (signature, tamper, trust boundary, manifest)
  - Compatibility schema (compatibility matrix, rejection rules, deprecation rules)
  - Federation schema (source, trust level, conflict arbitration, precedence)
  - Precedence model (formal ordering, conflict resolution, override rules)
  - Invariants (20–30 invariants across all schemas)
  - Error semantics (error codes, error contexts, recovery strategies)
  - Governance semantics (how governance metadata flows through loader/discovery/hub)

### **B. Canonical Registry Data Models**
- **Format**: Typed Python dataclasses/protocols in `chorais/execution/canonical_registry_contract.py`
- **Models**:
  - `RegistryEntry` (root)
  - `RegistryMetadata` (7 pillars + compatibility + provenance)
  - `RegistryProvenance` (source attribution, chains)
  - `RegistryVersion` (major/minor/patch, compatibility)
  - `RegistrySecurity` (signature, tamper, trust)
  - `RegistryCompatibility` (matrix, rejection, deprecation)
  - `RegistrySource` (identity, location, trust level)
  - `RegistryCategory` (enum: provider, memory, safety, persona, cluster, ingress, governor)
  - `RegistryContractError` (error type hierarchy)

### **C. Canonical Registry Interfaces**
- **Format**: Typed protocols in `chorais/execution/canonical_registry_contract.py`
- **Interfaces**:
  - `CanonicalRegistryLoader` (load entry from source)
  - `CanonicalRegistryValidator` (validate entry against contract)
  - `CanonicalRegistryNormalizer` (normalize entry to canonical form)
  - `CanonicalRegistryGovernanceChecker` (governance metadata validation)
  - `CanonicalRegistryProvenanceAttributor` (source attribution)
  - `CanonicalRegistryVersionChecker` (version compatibility check interface)
  - `CanonicalRegistrySecurityChecker` (signature/tamper check interface)
  - `PrecedenceResolver` (deterministic ordering)

### **D. Canonical Registry Invariants**
- **Format**: Documented list (invariants.md in docs/)
- **Invariants** (20–30 total, examples):
  1. Every registry entry must have a category
  2. Every registry entry must have a version
  3. Every registry entry provenance must be deterministically hashable
  4. Governance metadata must conform to schema
  5. Precedence ordering must be transitive (A > B, B > C implies A > C)
  6. Metadata from higher precedence layers must override lower layers
  7. Shim boundaries must be explicitly marked
  8. Version compatibility must be reflexive (A compatible with A)
  9. Trust levels must be monotonic (higher trust includes lower trust capabilities)
  10. Security signatures must be verified before use (enforcement in X.6.3)
  11. Provenance chains must be immutable after creation
  12. etc. (full list in ADRs and spec doc)

### **E. Canonical Registry Error Model**
- **Format**: Error hierarchy in `chorais/execution/canonical_registry_contract.py`
- **Error Classes**:
  - `RegistryContractError` (base)
  - `ProvenanceError`
  - `VersionCompatibilityError`
  - `SecurityVerificationError`
  - `PrecedenceError`
  - `MetadataError`
  - `GovernanceError`
  - `ShimBoundaryError`

### **F. Architecture Decision Records (8 ADRs)**
- **Location**: `docs/adr/`
- **ADRs**:
  1. ADR-0002 (or next number): Canonical Registry Contract
  2. ADR: Registry Metadata Model
  3. ADR: Registry Precedence Model
  4. ADR: Registry Provenance Model (Contract Only)
  5. ADR: Registry Version Compatibility Model (Contract Only)
  6. ADR: Registry Security Model (Contract Only)
  7. ADR: Federation Readiness Contract
  8. ADR: Shim Boundary & Migration Contract

- **Contents per ADR**:
  - Status: Proposed
  - Context: Problem statement
  - Decision: What is being formalized
  - Rationale: Why this design
  - Consequences: What follows
  - Validation: How this will be tested/verified
  - References: Links to other ADRs, tickets, spec doc

### **G. High-Level Design Document**
- **Format**: Markdown design doc (~4000 words)
- **Location**: `docs/design/x6-canonical-registry-contract.md`
- **Sections**:
  - Registry Architecture Overview (how hub, categories, loader fit together)
  - Contract Boundaries (what is locked, what can change)
  - Metadata Model (how all 7 pillars + compatibility + provenance are structured)
  - Precedence Model (how ordering works, conflict resolution)
  - Provenance Model (how audit trails and source attribution work)
  - Version Compatibility Model (how versioning impacts adapter loading)
  - Security Model (how signatures and trust are enforced)
  - Federation Readiness Model (how multi-source registry would work)
  - Shim Migration Model (how legacy code transitions)
  - Appendix: Canonical Entry Example (JSON/YAML example of a fully annotated registry entry)

### **H. Diagrams (8 Mermaid Diagrams)**
- **Format**: Mermaid diagrams in `docs/diagrams/` and embedded in design doc
- **Diagrams**:
  1. Registry Architecture (hub + categories + loader + discovery)
  2. Registry Metadata Model (7 pillars, compatibility, provenance structure)
  3. Registry Precedence Model (layer ordering, conflict resolution)
  4. Registry Provenance Model (audit chains, source attribution)
  5. Registry Version Compatibility Model (version matrix, upgrade/downgrade paths)
  6. Registry Security Model (signature verification, tamper detection, trust boundaries)
  7. Federation Readiness Model (multi-source registry, conflict arbitration)
  8. Shim Boundary Model (existing shims, migration path, deprecation timeline)

---

## Acceptance Criteria

This ticket is **complete** when:

- [ ] Canonical registry contract specification exists and is complete
- [ ] All 8 registry data models are defined and typed
- [ ] All 7 registry interfaces are defined as protocols
- [ ] All 20–30 invariants are documented
- [ ] All error semantics are defined with error hierarchy
- [ ] All 8 ADRs are produced (Proposed status)
- [ ] Design document is produced (~4000 words)
- [ ] All 8 diagrams are produced (Mermaid format)
- [ ] GC confirms contract is internally consistent
- [ ] GC confirms contract is implementable by X.6.1–X.6.8
- [ ] No ambiguities remain; all clarifications are documented
- [ ] All X.6 sub-tickets can be derived directly from this contract
- [ ] Existing test suite continues to pass (no breaking changes to hub API)

---

## Sequencing for X.6.1–X.6.8

Once X.6.0 is complete, the 7 sub-tickets proceed in this order:

| Ticket | Title | Depends On | Implements | Estimated Hours |
|--------|-------|-----------|-----------|-----------------|
| X.6.1 | Registry Provenance Contract | X.6.0 | Provenance serialization, source attribution, audit trail | 8–12h |
| X.6.2 | Registry Version Compatibility Policy | X.6.0, X.6.1 | Version evaluator, compatibility checks | 10–14h |
| X.6.3 | Loader/Discovery Security Gate | X.6.0, X.6.1, X.6.2 | Signature verification, tamper detection, security gate at load | 10–14h |
| X.6.4 | Precedence & Overlay Consolidation | X.6.0, X.6.3 | Consolidate loader + admissibility precedence into reusable policy | 8–12h |
| X.6.5 | Governance Metadata Unification | X.6.0, X.6.4 | Normalize governance schema, deduplicate metadata | 8–12h |
| X.6.6 | Shim Boundary & Migration Contract | X.6.0, X.6.5 | Shim inventory, migration automation, deprecation tracking | 6–10h |
| X.6.7 | Registry Contract Test Matrix | X.6.0–X.6.6 | Test matrix closure, skeleton tests for federation/versioning | 10–14h |
| X.6.8 | Federation Readiness Spec | X.6.0–X.6.7 | Federation protocol spec (no implementation), forward-compat validation | 6–10h |

**Total**: 80–120 hours (consistent with preamble estimate)

---

## Governance Requirements

The canonical registry contract must:

- ✅ Preserve deterministic replay (no breaking changes to provenance model)
- ✅ Preserve governance envelopes (all 7 pillars remain)
- ✅ Preserve admissibility semantics (ceilings and capability checks intact)
- ✅ Preserve EffectiveIR semantics (merge algorithm unchanged)
- ✅ Preserve existing loader/runtime behavior (backward compat)
- ✅ Remain backward compatible with existing registry entries
- ✅ Define forward-compatible extension points (federation, new metrics, etc.)
- ✅ Define explicit migration boundaries for shims

---

## Critical Notes for Implementation

### **1. Contract Consistency Check**
Before declaring X.6.0 complete, GC must verify that:
- Hub immutability constraints are respected in all models
- Governance metadata is consistent across all 7 pillars
- Precedence model matches loader implementation
- Provenance model supports deterministic hashing
- Version compatibility model is sound (reflexive, transitive, antisymmetric)
- Security model does not weaken existing attestation
- Federation model does not constrain X.7 implementation
- Shim migration path is clear and executable

### **2. Backward Compatibility**
The contract must **not** break:
- RuntimeRegistryHub API (existing 198 tests must pass)
- Category registry protocols (all 7 implementations must remain valid)
- Loader/discovery semantics (existing loader behavior unchanged)
- Governance envelope structure (all 7 pillars remain)
- Test suite (320+ tests must pass)

### **3. Forward Compatibility**
The contract must **enable**:
- X.6.1–X.6.8 implementations (all 8 sub-tickets must fit into contract)
- X.7 federation work (federation schema is forward-compatible)
- X.8 scena execution (contract does not constrain scena behavior)
- X.9 governance tooling (metrics/diagnostics extensible)

### **4. Ambiguity Resolution**
GC must identify and resolve any ambiguities in:
- Precedence ordering when multiple sources claim priority
- Governance metadata merge conflicts (which pillar wins?)
- Provenance chain ordering (which chain has authority?)
- Version compatibility edge cases (what if versions are incompatible but no override?)
- Security model gaps (what happens if signature verification fails?)
- Federation boundaries (what if remote and local sources conflict?)
- Shim migration (how long do shims remain active during X.6–X.10?)

---

## Implementation Readiness

GC is ready to implement X.6.0 when:

- [ ] X.6.IA and X.6 Preamble are fully ingested
- [ ] All 8 contract categories are understood
- [ ] No questions remain about scope boundaries
- [ ] No ambiguities in governance requirements

GC can proceed with implementation using this ticket as the **authoritative guide** for all details.

---

## Schedule

**X.6.0 Estimated Duration**: 12–16 hours

**Start**: When user confirms readiness

**Deliverables Sequence**:
1. Data models (foundational)
2. Interfaces and protocols
3. Error model
4. Invariants document
5. Contract specification doc
6. Design document
7. ADRs (8 total)
8. Diagrams (8 total)
9. Final consistency check

---

## Session Status

- ✅ Ticket ingested
- ✅ Scope boundaries clear
- ✅ Deliverables enumerated
- ✅ Acceptance criteria defined
- ✅ Sequencing for X.6.1–X.6.8 planned
- ✅ Governance requirements documented
- ⏳ Ready for implementation (awaiting user confirmation)

---

**Recorded**: 2026-04-13 | **Ticket Status**: ✅ Ingested, Ready for Implementation | **Next Gate**: X.6.0 Implementation Kickoff

# Release v1.0 sutarti.engine.distributed.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.distributed.contract-definition
Theme: distributed-engine-contract-definition
Semantic Name: contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Path-B Overview and boundary split governance
- Sutarti namespace reservation in distributed-runtime ADRs
- Release v1.0 Path-B SIDAS surface
- Chord/Chorais boundary architecture notes

## 1. Scope and Non-Goals

This tranche defines the distributed engine contract for Sutarti as a contract-consumptive wrapper around a local Chorais engine and a local registry surface.

The contract defines:
- the local engine wrapper boundary
- the local hub and distributed registry surfaces
- resolution scopes and scope precedence
- privacy modes and redaction obligations
- hashing, canonical identity, and versioning rules
- cross-instance persona composition rules
- deterministic failure modes and diagnostics

This tranche defines contract semantics only.

Governance Elevation Addendum (X lane):
- local execution authority is delegated to Chorais runtime execution surfaces
- local governance authority is delegated to Chorais runtime hub and evaluator surfaces
- local identity and replay sealing authority is delegated to Chorais identity/replay metadata
- local registry lookup authority is delegated to Chorais RuntimeRegistryHub
- Sutarti remains authoritative only for distributed projection, cross-instance composition, and deterministic conflict wrapping

This tranche does not implement or modify:
- Chorais runtime execution semantics
- persona routing semantics
- capability resolution semantics
- safety enforcement semantics
- transport, replication, or consensus algorithms
- persistence backends
- CLI parser behavior
- evaluator/provider runtime behavior

## 2. Sutarti Distributed Engine Model

### 2.1 Engine Boundary

The Sutarti distributed engine is a deterministic facade that wraps a local Chorais engine instance and exposes distributed-runtime contract surfaces without mutating the underlying local execution model.

The wrapped local engine remains authoritative for local execution, local routing, and local registry reads.

The Sutarti layer adds:
- distributed identity projection
- cross-instance resolution scopes
- privacy-aware metadata projection
- composition and reconciliation rules
- deterministic hashing and version sealing

Governance elevation constraints:
- Sutarti must not implement an alternate local execution semantic for persona/scena/ir when Chorais delegation is available
- Sutarti must not supersede Chorais local precedence decisions for local registry entries
- Sutarti may add distributed lineage/privacy/conflict metadata, but must preserve Chorais-local claim identity and replay fields

### 2.2 Core Objects

The contract defines these core surfaces:
- local_engine: the wrapped Chorais engine instance
- local_registry: the instance-local registry surface
- distributed_registry: the cross-instance registry view
- local_hub: facade for local-only resolution
- distributed_hub: facade for distributed resolution and composition
- privacy_policy: contract-bound privacy mode and redaction policy
- version_contract: schema and contract version coordination surface

### 2.3 Engine Identity

Engine identity is canonical and stable:
- engine_id
- engine_version
- contract_version
- instance_id
- deployment_scope

Identity invariants:
- engine_id is unique within the Sutarti namespace
- instance_id identifies the current local runtime boundary
- contract_version is read-only from the perspective of runtime consumers
- identity material is canonicalized before hashing or comparison

## 3. Local Hub and Distributed Registry

### 3.1 Local Hub

The local hub is the minimal wrapper around the local Chorais engine and its local registry.

Local hub responsibilities:
- resolve local persona, capability, and governance claims
- expose local deterministic lookup order
- emit canonical local metadata envelopes
- refuse distributed composition unless the current scope permits it

Local hub invariants:
- no implicit network access
- no background replication side effects
- no nondeterministic registry iteration

### 3.2 Distributed Registry

The distributed registry is a cross-instance contract surface, not a transport implementation.

Distributed registry responsibilities:
- expose registry claims from multiple instances under a canonical ordering contract
- preserve instance provenance on every claim
- return redacted or hashed views according to privacy mode
- support deterministic conflict detection and resolution

Distributed registry invariants:
- entries are ordered by canonical tuple:
  1. instance_id
  2. engine_id
  3. persona_id
  4. claim_digest
- registry output is stable for equivalent inputs
- unresolved conflicts surface as deterministic failure records

### 3.3 Registry Projection Rules

Projection from local registry to distributed registry must preserve:
- identity keys
- lineage keys
- contract version keys
- provenance keys

Projection may redact or hash:
- sensitive metadata fields
- instance-local operational state
- private binding hints

Projection must not:
- rewrite persona identity
- fabricate capability claims
- reorder claims nondeterministically

## 4. Resolution Scopes

### 4.1 Scope Types

The contract defines these resolution scopes:
- local: resolve only against the wrapped local engine and local registry
- instance: resolve against the current instance plus instance-local caches
- distributed: resolve against the distributed registry view
- reconcile: resolve with deterministic merge of local and distributed claims

### 4.2 Scope Precedence

Scope precedence is deterministic:
1. explicit caller scope
2. engine default scope
3. contract fallback scope

Fallback rules:
- local is the default fallback when no distributed material is required
- distributed is never assumed implicitly
- reconcile must be explicitly requested

### 4.3 Scope Invariants

- scope selection is pure and deterministic
- scope changes require a new evaluation boundary
- scope resolution never mutates the wrapped local engine
- scope selection is recorded in the output envelope

## 5. Privacy Modes

### 5.1 Privacy Mode Set

The contract defines these privacy modes:
- private: local-only visibility, no cross-instance disclosure
- scoped: share within an authorized cluster scope with redaction of sensitive fields
- shared: share canonical identity and lineage surfaces across participating instances
- redacted: share only the minimal deterministic claim set required for resolution

### 5.2 Privacy Rules

Privacy mode governs which surfaces may be exported:
- private may export only local digests and non-sensitive status markers
- scoped may export canonical identity plus redacted metadata
- shared may export canonical claim material required for deterministic composition
- redacted may export hashed identity and lineage surrogates only

### 5.3 Privacy Invariants

- privacy mode is explicit and auditable
- redaction order is canonical and deterministic
- privacy mode never changes the underlying local claim
- privacy violations are hard failures, not warnings

## 6. Hashing and Versioning

### 6.1 Canonical Hashing

Every Sutarti claim envelope has a canonical hash computed from normalized content.

Hashing rules:
- inputs are normalized before hashing
- map keys are sorted lexically
- list ordering is preserved only when contract-defined
- redacted fields are removed before hash materialization when privacy mode requires it

Hash surface examples:
- engine_hash
- registry_hash
- claim_hash
- lineage_hash
- composition_hash

### 6.2 Versioning Rules

Versioned surfaces:
- contract_version
- engine_version
- registry_version
- envelope_schema_version

Versioning invariants:
- version metadata is explicit in every published envelope
- incompatible versions fail closed
- compatible minor revisions preserve deterministic decoding
- version comparison is lexical-semver aware and deterministic

### 6.3 Hash/Version Relationship

Hashing must be computed over the versioned canonical surface.

If the version changes, the hash changes unless the contract explicitly defines a compatibility alias.

## 7. Cross-Instance Persona Composition

### 7.1 Composition Model

Cross-instance persona composition combines persona claims from multiple Sutarti instances into one deterministic resolved surface.

Composition inputs may include:
- persona identity claims
- capability claims
- lineage claims
- governance claims
- privacy redaction claims

### 7.2 Composition Order

Composition order is deterministic:
1. sort candidate instances by instance_id
2. sort claims within each instance by claim_digest
3. apply local claims before distributed claims when the scope permits both
4. resolve conflicts according to the contract conflict policy

### 7.3 Conflict Policy

Conflict classes:
- identity conflict
- lineage conflict
- capability conflict
- governance conflict
- privacy conflict

Conflict policy:
- identity conflicts fail closed
- lineage conflicts fail closed unless explicitly reconciled
- capability conflicts resolve only if both claims are compatible and authorized
- governance conflicts require deterministic precedence markers
- privacy conflicts fail closed

### 7.4 Composition Invariants

- composition is deterministic for equivalent inputs
- composition preserves provenance for every contributing instance
- composition never fabricates a new persona identity
- composition cannot widen privacy disclosure beyond the requested mode

## 8. Failure Modes and Diagnostics

### 8.1 Failure Families

The contract defines deterministic failure families:
- E-SUT-ENGINE: engine wrapper or identity failures
- E-SUT-REGISTRY: local or distributed registry failures
- E-SUT-SCOPE: invalid or unsupported resolution scope
- E-SUT-PRIVACY: privacy policy or redaction violations
- E-SUT-HASH: hash mismatch or canonicalization failure
- E-SUT-VERSION: version incompatibility
- E-SUT-COMPOSE: cross-instance composition failure
- E-SUT-RECONCILE: reconciliation conflict or divergence

### 8.2 Failure Rules

- failures are deterministic and machine-readable
- failure ordering is stable across runs
- failed composition leaves the local engine unchanged
- partial results must be explicitly marked partial and incomplete

### 8.3 Diagnostic Requirements

Diagnostic payloads must include:
- failure code
- failure family
- scope
- privacy mode
- engine_id
- instance_id
- canonical hash material or hash mismatch indicator

## 9. Boundary Rules with Chorais and Path B

### 9.1 Chorais Boundary

Sutarti may wrap Chorais, query Chorais, and project Chorais claim material.

Sutarti may not:
- alter Chorais runtime semantics
- redefine Chorais registries
- inject nondeterministic side effects into Chorais execution

### 9.2 Path B Boundary

Sutarti remains the distributed-runtime namespace for Path B and forward lanes.

Contractual boundary rules:
- Chorais is local runtime and observability
- Sutarti is distributed runtime and lineage composition
- cross-domain calls occur only through typed contract surfaces

## 10. Published Surfaces and Future Implementation Hooks

### 10.1 Intended Public Surfaces

This contract anticipates these implementation surfaces:
- sutarti.engine.distributed
- sutarti.registry.distributed
- sutarti.registry.local
- sutarti.compose
- sutarti.reconcile
- sutarti.hashing
- sutarti.privacy

### 10.2 Future Implementation Constraints

Any future implementation must preserve:
- deterministic resolution order
- explicit privacy mode handling
- canonical hash derivation
- fail-closed conflict handling
- stable envelope versioning

## 11. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- contract-consumption tests for local hub and distributed registry
- privacy-mode matrix tests
- hash/version stability tests
- cross-instance composition determinism tests
- failure-mode conformance tests

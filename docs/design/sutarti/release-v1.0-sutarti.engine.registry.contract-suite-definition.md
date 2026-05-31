# Release v1.0 sutarti.engine.registry.contract-suite-definition Contract Suite

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.registry.contract-suite-definition
Theme: engine
Semantic Name: registry.contract-suite-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche defines the deterministic contract suite for Sutarti registries.

The suite covers execution registries, provider registries, infrastructure registries, and the registry hub as a registry-of-registries.

This tranche defines contract semantics only.

This tranche does not define:
- execution semantics
- provider/tool/memory implementation behavior
- persona, scena, or IR semantics
- transport or message implementation details
- consensus or replication internals

## 2. Registry Families

### 2.1 Execution Registry Family

The execution family includes:
- personas
- scenas
- pipes
- pipe_chains
- workspace

### 2.2 Provider Registry Family

The provider family includes:
- providers
- memory providers
- ingress providers
- governor providers

### 2.3 Infrastructure Registry Family

The infrastructure family includes:
- clusters
- safety

### 2.4 Family-Wide Contract Principles

All registry families MUST provide:
- canonical identity schema
- versioning rules
- deterministic metadata schema
- capability surfaces where applicable
- privacy/export rules
- hashing and signature rules
- precedence rules
- cross-instance resolution rules

## 3. Registry Identity, Versioning, Metadata, and Hashing

### 3.1 Identity Schema

Every registry entry MUST define a canonical identity surface:
- registry_id
- registry_type
- registry_version
- instance_id
- contract_version
- source

Identity invariants:
- registry_id is stable within the contract scope
- instance_id identifies the local runtime boundary
- registry_type is family-bound and immutable for the entry
- identity material is canonicalized before hashing or signature generation

### 3.2 Versioning Rules

Versioned surfaces:
- registry_version
- contract_version
- schema_version
- envelope_version

Versioning rules:
- major version incompatibility fails closed
- minor version compatibility is allowed only when canonical decoding is preserved
- version aliases must be explicit and deterministic
- unknown incompatible versions are rejected

### 3.3 Metadata Schema

Each registry type MAY define family-specific metadata, but every entry MUST preserve deterministic common metadata:
- provenance
- ownership
- lifecycle
- visibility
- precedence
- integrity
- export policy

Metadata invariants:
- map ordering is canonical lexical ordering
- absent optional metadata remains absent
- runtime-local transient values are excluded unless contract-bound

### 3.4 Hashing Rules

Hashing MUST use canonicalized registry identity and metadata.

Hashing rules:
- the hash input is the canonical registry envelope projection
- metadata is included only after canonical ordering and privacy redaction
- equivalent logical entries produce identical hashes across instances and runtimes

Signature rules:
- signatures MUST cover the canonical hash material
- signature inputs MUST exclude non-contract runtime noise

## 4. Execution Registry Contracts

### 4.1 Persona Registry

Identity:
- persona_id
- persona_version
- family_id
- namespace

Versioning:
- persona_version participates in all resolution compatibility checks

Metadata:
- identity surface
- lineage surface
- governance surface
- export policy
- safety metadata

Capability surfaces:
- capability declarations
- capability compatibility markers
- binding eligibility markers

Privacy/export rules:
- private persona entries are local-only by default
- exported persona entries must carry explicit export metadata

Hashing/signatures:
- hash canonical persona identity, metadata, lineage, and export policy
- sign the canonical persona envelope

Precedence rules:
- higher precedence is given to explicitly governed entries over inferred entries
- newer compatible versions do not override explicit authoritative entries without precedence metadata

Distributed resolution rules:
- remote persona entries require version, hash, and signature verification before composition

Deterministic failure envelopes:
- E-SUT-REG-PERSONA-IDENTITY
- E-SUT-REG-PERSONA-VERSION
- E-SUT-REG-PERSONA-HASH
- E-SUT-REG-PERSONA-SIGNATURE

### 4.2 Scena Registry

Identity:
- scena_id
- scena_version
- namespace

Versioning:
- scena_version governs compatibility with canonical resolution metadata

Metadata:
- binding surface
- routing surface
- governance surface
- visibility surface

Capability surfaces:
- capability requirements
- invocation eligibility markers

Privacy/export rules:
- scenas export only contract-bound binding metadata

Hashing/signatures:
- hash canonical scena identity and binding metadata
- sign canonical scena envelope

Precedence rules:
- explicit scene declarations override inferred defaults

Distributed resolution rules:
- remote scena claims require hash and version verification

Deterministic failure envelopes:
- E-SUT-REG-SCENA-IDENTITY
- E-SUT-REG-SCENA-VERSION
- E-SUT-REG-SCENA-HASH

### 4.3 Pipe Registry

Identity:
- pipe_id
- pipe_version
- namespace

Versioning:
- pipe_version governs compatibility with chain assembly and execution routing

Metadata:
- route metadata
- contract metadata
- export policy
- provenance

Capability surfaces:
- pipe capability descriptors
- pipe binding eligibility markers

Privacy/export rules:
- pipe definitions MAY be exported only with explicit visibility policy

Hashing/signatures:
- hash canonical pipe identity and route metadata
- sign canonical pipe envelope

Precedence rules:
- explicit pipe route declarations override inferred route suggestions

Distributed resolution rules:
- remote pipe claims require canonical hash comparison

Deterministic failure envelopes:
- E-SUT-REG-PIPE-IDENTITY
- E-SUT-REG-PIPE-VERSION
- E-SUT-REG-PIPE-HASH

### 4.4 Pipe Chain Registry

Identity:
- pipe_chain_id
- pipe_chain_version

Versioning:
- pipe_chain_version governs compatibility of chain composition and ordering

Metadata:
- chain topology
- step metadata
- governance metadata
- export policy

Capability surfaces:
- chain-level capability compatibility markers

Privacy/export rules:
- chain exports require explicit contract visibility

Hashing/signatures:
- hash canonical chain topology and step metadata
- sign canonical chain envelope

Precedence rules:
- explicit chain ordering overrides inferred chain ordering

Distributed resolution rules:
- remote chain claims require version and hash verification

Deterministic failure envelopes:
- E-SUT-REG-PIPE-CHAIN-IDENTITY
- E-SUT-REG-PIPE-CHAIN-VERSION
- E-SUT-REG-PIPE-CHAIN-HASH

### 4.5 Workspace Registry

Identity:
- workspace_id
- workspace_version

Versioning:
- workspace_version governs compatibility of workspace claim decoding

Metadata:
- workspace scope
- visibility
- provenance
- export policy

Capability surfaces:
- workspace capability markers where applicable

Privacy/export rules:
- workspace claims are private by default

Hashing/signatures:
- hash canonical workspace identity and visibility metadata
- sign canonical workspace envelope

Precedence rules:
- local workspace claims outrank remote claims unless explicit precedence metadata says otherwise

Distributed resolution rules:
- remote workspace claims require hash, version, and signature verification

Deterministic failure envelopes:
- E-SUT-REG-WORKSPACE-IDENTITY
- E-SUT-REG-WORKSPACE-VERSION
- E-SUT-REG-WORKSPACE-HASH

## 5. Provider Registry Contracts

### 5.1 Provider Registry

Identity:
- provider_id
- provider_version
- provider_family

Versioning:
- provider_version governs compatibility with provider capability decoding

Metadata:
- provider lifecycle
- provider health
- route metadata
- export policy
- provenance

Capability surfaces:
- provider capabilities
- routing compatibility markers
- lifecycle markers

Privacy/export rules:
- provider claims are private unless exported explicitly

Hashing/signatures:
- hash canonical provider identity, capabilities, and lifecycle metadata
- sign canonical provider envelope

Precedence rules:
- active authoritative provider entries outrank stale or inferred claims

Compatibility rules:
- capability claims must be semantically compatible with the target registry family

Cross-instance resolution:
- remote provider claims require hash, version, and signature verification

Deterministic failure envelopes:
- E-SUT-REG-PROVIDER-IDENTITY
- E-SUT-REG-PROVIDER-VERSION
- E-SUT-REG-PROVIDER-HASH
- E-SUT-REG-PROVIDER-SIGNATURE

### 5.2 Memory Provider Registry

Identity:
- memory_provider_id
- memory_provider_version

Metadata:
- lifecycle
- health
- export policy
- provenance

Capability surfaces:
- memory capability markers
- retrieval/write compatibility markers

Privacy/export rules:
- memory providers are private by default

Hashing/signatures:
- hash canonical memory-provider identity and metadata
- sign canonical memory-provider envelope

Precedence rules:
- active local memory providers outrank stale distributed claims

Cross-instance resolution:
- remote memory provider claims require deterministic verification

Deterministic failure envelopes:
- E-SUT-REG-MEMORY-PROVIDER-IDENTITY
- E-SUT-REG-MEMORY-PROVIDER-VERSION
- E-SUT-REG-MEMORY-PROVIDER-HASH

### 5.3 Ingress Provider Registry

Identity:
- ingress_provider_id
- ingress_provider_version

Metadata:
- lifecycle
- health
- export policy
- route metadata

Capability surfaces:
- ingress routing markers

Privacy/export rules:
- ingress providers are private by default

Hashing/signatures:
- hash canonical ingress-provider identity and metadata
- sign canonical ingress-provider envelope

Precedence rules:
- canonical ingress routing takes precedence over inferred fallback routing when explicitly declared

Cross-instance resolution:
- remote ingress provider claims require hash and signature verification

Deterministic failure envelopes:
- E-SUT-REG-INGRESS-PROVIDER-IDENTITY
- E-SUT-REG-INGRESS-PROVIDER-VERSION
- E-SUT-REG-INGRESS-PROVIDER-HASH

### 5.4 Governor Provider Registry

Identity:
- governor_provider_id
- governor_provider_version

Metadata:
- lifecycle
- health
- governance scope
- export policy

Capability surfaces:
- governance control markers

Privacy/export rules:
- governor providers are private by default

Hashing/signatures:
- hash canonical governor-provider identity and governance metadata
- sign canonical governor-provider envelope

Precedence rules:
- explicit governance authority metadata outranks inferred control claims

Cross-instance resolution:
- remote governor provider claims require canonical verification and fail closed on mismatch

Deterministic failure envelopes:
- E-SUT-REG-GOVERNOR-PROVIDER-IDENTITY
- E-SUT-REG-GOVERNOR-PROVIDER-VERSION
- E-SUT-REG-GOVERNOR-PROVIDER-HASH

## 6. Infrastructure Registry Contracts

### 6.1 Cluster Registry

Identity:
- cluster_id
- cluster_version

Metadata:
- cluster scope
- cluster health
- lifecycle
- privacy/export policy

Capability surfaces:
- cluster capability markers
- distributed routing markers

Privacy/export rules:
- cluster claims are private by default unless explicitly exported

Hashing/signatures:
- hash canonical cluster identity, capabilities, and lifecycle metadata
- sign canonical cluster envelope

Precedence rules:
- local authoritative cluster claims outrank remote summaries

Cross-instance resolution:
- remote cluster claims require hash, version, and signature verification

Deterministic failure envelopes:
- E-SUT-REG-CLUSTER-IDENTITY
- E-SUT-REG-CLUSTER-VERSION
- E-SUT-REG-CLUSTER-HASH
- E-SUT-REG-CLUSTER-SIGNATURE

### 6.2 Safety Registry

Identity:
- safety_rule_id
- safety_rule_version

Metadata:
- safety scope
- enforcement boundaries
- lifecycle
- export policy

Capability surfaces:
- safety enforcement markers
- compatibility markers

Privacy/export rules:
- safety rules are private by default and only exportable with explicit contract authorization

Hashing/signatures:
- hash canonical safety rule identity, metadata, and enforcement boundaries
- sign canonical safety envelope

Precedence rules:
- stricter safety rules outrank weaker compatible rules when precedence metadata is absent

Cross-instance resolution:
- remote safety rules require hash, version, and signature verification

Deterministic failure envelopes:
- E-SUT-REG-SAFETY-IDENTITY
- E-SUT-REG-SAFETY-VERSION
- E-SUT-REG-SAFETY-HASH
- E-SUT-REG-SAFETY-SIGNATURE

## 7. Registry Hub Contract

### 7.1 Hub Identity

The registry hub is the registry-of-registries contract surface.

Hub identity:
- hub_id
- hub_version
- instance_id
- contract_version

### 7.2 Hub Metadata

Hub metadata MUST include:
- family membership summary
- registry inventory digest
- provenance
- export policy
- sync policy

### 7.3 Hub Sync Rules

The hub is the aggregation point and distributed sync point for registry families.

Hub sync rules:
- hub sync is deterministic and family-scoped
- hub sync preserves registry provenance and family identity
- hub sync cannot reorder entries nondeterministically

### 7.4 Hub Privacy and Export Rules

- hub is private by default
- hub exports only contract-authorized summaries unless explicit export metadata permits full registry visibility

### 7.5 Hub Hashing and Signatures

- hash canonical hub identity, metadata, and registry inventory digest
- sign canonical hub envelope

### 7.6 Hub Precedence Rules

- family-specific authoritative entries outrank aggregated summaries
- local authoritative registries outrank remote summaries unless explicit precedence metadata says otherwise

### 7.7 Hub Failure Semantics

Deterministic hub failures:
- E-SUT-REG-HUB-IDENTITY
- E-SUT-REG-HUB-VERSION
- E-SUT-REG-HUB-HASH
- E-SUT-REG-HUB-SIGNATURE
- E-SUT-REG-HUB-CONFLICT

## 8. Registry Sync Contract

### 8.1 Sync Modes

The contract defines these synchronization modes:
- push
- pull
- gossip
- event-driven

### 8.2 Sync Message Types

Sync message families:
- registry_snapshot
- registry_delta
- registry_ack
- registry_revocation
- registry_conflict
- registry_checkpoint

### 8.3 Sync Frequency Rules

- push MAY be periodic or threshold-triggered
- pull MUST be explicit or scheduled under deterministic cadence
- gossip MUST respect bounded fanout and bounded hop rules
- event-driven sync MUST preserve queue ordering within the contract

### 8.4 Partial Update Rules

- partial updates MUST be marked partial
- partial batches MUST preserve validated claims and reject invalid fragments unless segmented commit is explicitly authorized

### 8.5 Conflict Resolution Rules

Conflict precedence:
1. explicit revocation
2. authoritative local claim
3. latest valid signed claim
4. canonical tie-break by registry_id then claim_hash

### 8.6 Revocation Propagation Rules

- revocations MUST propagate deterministically
- revoked claims MUST be tombstoned with retention metadata
- stale revocations MUST not resurrect revoked claims

### 8.7 Deterministic Sync Failure Envelopes

Deterministic sync failures:
- E-SUT-REG-SYNC-NETWORK
- E-SUT-REG-SYNC-TIMEOUT
- E-SUT-REG-SYNC-DROP
- E-SUT-REG-SYNC-CONFLICT
- E-SUT-REG-SYNC-REVOCATION

## 9. Registry Privacy and Export Contract

### 9.1 Privacy Modes

The contract defines:
- private mode (default)
- public mode
- explicit export

### 9.2 Privacy Enforcement Rules

- private entries MUST remain local unless explicit export metadata authorizes disclosure
- public entries MAY be shared only to the extent contract metadata permits
- export metadata MUST be canonical and deterministic

### 9.3 Cross-Instance Visibility Rules

- visibility is derived from privacy mode and explicit export metadata
- remote consumers MUST not infer hidden fields from absent metadata

### 9.4 Deterministic Privacy Failure Envelopes

Deterministic privacy failures:
- E-SUT-REG-PRIVACY-LEAK
- E-SUT-REG-PRIVACY-MISSING-EXPORT
- E-SUT-REG-PRIVACY-UNAUTHORIZED

## 10. Registry Integrity and Security

### 10.1 Hashing Rules

- canonical registry envelopes are hashed after privacy redaction and canonical ordering
- equivalent logical registry claims produce identical hashes across instances and runtimes

### 10.2 Signature Rules

- registry envelopes MUST be signed when exported beyond the local private scope
- signatures MUST verify before remote resolution or hub aggregation

### 10.3 Tamper Detection Rules

Tamper detection is fail-closed:
- hash mismatch rejects the claim
- signature mismatch rejects the claim
- missing signature rejects the claim when required by the scope

### 10.4 Signature Verification Rules

Verification order:
1. verify version compatibility
2. verify canonical hash
3. verify signature
4. verify replay and freshness metadata when present

### 10.5 Deterministic Security Failure Envelopes

Deterministic security failures:
- E-SUT-REG-HASH-MISMATCH
- E-SUT-REG-SIGNATURE-MISMATCH
- E-SUT-REG-MISSING-SIGNATURE

## 11. Registry Precedence and Conflict Resolution

### 11.1 Version Precedence

- newer compatible versions outrank older compatible versions only when precedence metadata does not specify otherwise
- incompatible versions fail closed

### 11.2 Metadata Precedence

- explicit authoritative metadata outranks inferred metadata
- canonical metadata keys outrank non-canonical extension keys when conflicts arise

### 11.3 Capability Precedence

- explicit capability declarations outrank inferred capability claims
- capability removals require deterministic deny metadata

### 11.4 Cluster Precedence

- local authoritative cluster claims outrank remote summaries

### 11.5 Safety Precedence

- stricter valid safety rules outrank weaker compatible rules

### 11.6 Deterministic Fallback Rules

- fallback MUST preserve provenance and failure traceability
- fallback MUST never silently downgrade privacy, integrity, or version checks

## 12. Cross-Instance Registry Resolution

### 12.1 Reference Schema

Cross-instance references MUST include:
- registry_type
- registry_id
- registry_version
- instance_id
- claim_hash
- signature
- export_mode

### 12.2 Resolution Rules

- remote registry claims MUST be resolved only through canonical reference material
- resolution MUST verify identity, version, hash, and signature before acceptance

### 12.3 Compatibility Checks

- version compatibility must be explicit
- metadata compatibility must satisfy the family contract
- capability compatibility applies where applicable

### 12.4 Deterministic Cross-Instance Failure Rules

Deterministic failures:
- E-SUT-REG-XI-UNRESOLVED
- E-SUT-REG-XI-VERSION
- E-SUT-REG-XI-HASH
- E-SUT-REG-XI-SIGNATURE
- E-SUT-REG-XI-COMPAT

## 13. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.tool-and-memory.substrate.contract-definition
  - requires provider-family identity and export rules for memory and ingress/gov pathways
- sutarti.engine.safety.semantic-enforcement
  - requires safety registry identity, hashing, signature, precedence, and cross-instance resolution semantics
- sutarti.engine.verification.golden-dark-fastlane
  - requires deterministic registry envelopes, failure codes, and sync verification semantics

## 14. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- registry identity and version conformance tests
- metadata canonicalization tests
- privacy/export verification tests
- sync mode verification tests
- integrity and signature verification tests
- precedence and conflict resolution tests
- cross-instance registry resolution tests
- deterministic failure envelope tests

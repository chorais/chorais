# Pipes Pack v1 - Design Specification (X.13.3)
version: 1.0-beta
status: Design Only
tranche: X.13.3

## 1. Purpose
Pipes Pack v1 defines the canonical Beta pipe set, its identity and metadata contracts, and governance-grade execution constraints. This tranche is design-only and does not introduce runtime implementation changes.

### 1.1 Chord Filter Boundary
- Chord interpolation filters are compile-time helpers and are out of scope for this runtime pack.
- Chord filter semantics are documented in `docs/design/chord/interpolation.md` and `docs/design/chord/filters.md`.
- This pack governs runtime Chorais pipe entries and chain behavior only.

## 2. Scope and Non-Goals
Scope:
- Define canonical pipe catalogue for v1.
- Define identity-relevant metadata and contract binding requirements.
- Define execution and governance contract references for each canonical pipe.
- Define protected-core integration for pipe identities and replay sealing.

Non-goals:
- No runtime adapter implementation.
- No registry behavior changes.
- No evaluator or diagnostics code changes.
- No tests.

## 3. Canonical Pipe Catalogue
All canonical pipes in this pack use version "1.0" and category "pipe".

| Canonical Name | Version | Category | protected_core | Metadata Schema | Execution Contract | Governance Contract |
|---|---|---|---|---|---|---|
| sanitize | 1.0 | pipe | true | contracts/pipe-metadata-schema.md | contracts/pipe-execution-contract.md | contracts/pipe-governance-contract.md |
| extract | 1.0 | pipe | true | contracts/pipe-metadata-schema.md | contracts/pipe-execution-contract.md | contracts/pipe-governance-contract.md |
| transform | 1.0 | pipe | false | contracts/pipe-metadata-schema.md | contracts/pipe-execution-contract.md | contracts/pipe-governance-contract.md |
| route | 1.0 | pipe | false | contracts/pipe-metadata-schema.md | contracts/pipe-execution-contract.md | contracts/pipe-governance-contract.md |
| aggregate | 1.0 | pipe | false | contracts/pipe-metadata-schema.md | contracts/pipe-execution-contract.md | contracts/pipe-governance-contract.md |
| emit | 1.0 | pipe | false | contracts/pipe-metadata-schema.md | contracts/pipe-execution-contract.md | contracts/pipe-governance-contract.md |

## 4. Canonical Identity Fields (Per Pipe)
Each canonical pipe identity surface is defined by the protected-core identity model and must include:
- category
- name
- version
- namespace
- protection_contract
- metadata
- adapter identity descriptor
- capability contract
- governance metadata
- security metadata
- federation metadata

Determinism rules:
- Identity payload is JSON-serializable.
- Identity payload excludes runtime-context and ephemeral fields.
- Identity serialization is deterministic and key-sorted.

## 5. Per-Pipe Design Profiles
Each profile references a shared schema and shared contracts to prevent divergence.

### 5.1 sanitize@1.0
- canonical name: sanitize
- version: 1.0
- category: pipe
- protected_core: true
- identity fields: canonical set in Section 4
- metadata schema reference: contracts/pipe-metadata-schema.md
- execution contract reference: contracts/pipe-execution-contract.md
- governance contract reference: contracts/pipe-governance-contract.md

### 5.2 extract@1.0
- canonical name: extract
- version: 1.0
- category: pipe
- protected_core: true
- identity fields: canonical set in Section 4
- metadata schema reference: contracts/pipe-metadata-schema.md
- execution contract reference: contracts/pipe-execution-contract.md
- governance contract reference: contracts/pipe-governance-contract.md

### 5.3 transform@1.0
- canonical name: transform
- version: 1.0
- category: pipe
- protected_core: false
- identity fields: canonical set in Section 4
- metadata schema reference: contracts/pipe-metadata-schema.md
- execution contract reference: contracts/pipe-execution-contract.md
- governance contract reference: contracts/pipe-governance-contract.md

### 5.4 route@1.0
- canonical name: route
- version: 1.0
- category: pipe
- protected_core: false
- identity fields: canonical set in Section 4
- metadata schema reference: contracts/pipe-metadata-schema.md
- execution contract reference: contracts/pipe-execution-contract.md
- governance contract reference: contracts/pipe-governance-contract.md

### 5.5 aggregate@1.0
- canonical name: aggregate
- version: 1.0
- category: pipe
- protected_core: false
- identity fields: canonical set in Section 4
- metadata schema reference: contracts/pipe-metadata-schema.md
- execution contract reference: contracts/pipe-execution-contract.md
- governance contract reference: contracts/pipe-governance-contract.md

### 5.6 emit@1.0
- canonical name: emit
- version: 1.0
- category: pipe
- protected_core: false
- identity fields: canonical set in Section 4
- metadata schema reference: contracts/pipe-metadata-schema.md
- execution contract reference: contracts/pipe-execution-contract.md
- governance contract reference: contracts/pipe-governance-contract.md

## 6. Integration With Protected-Core Model
- protection_contract is the authoritative protection signal; namespace is not used as a substitute.
- protected_core pipes (sanitize, extract) are immutable for overwrite and version gazumping boundaries.
- protected_core identity mismatch is a hard-fail condition at registry and hub enforcement boundaries.
- dynamic discovery precedence does not authorize replacement of protected_core pipes.

## 7. Integration With identity_contract and compatibility_contract
identity_contract integration:
- identity_contract binds canonical identity payload and hash for each pipe entry.
- identity hash is computed from deterministic canonical identity serialization.
- identity_contract is persisted with canonical metadata extensions.

compatibility_contract integration:
- compatibility_contract governs version admissibility and explicit compatibility overrides.
- compatibility override does not permit protected_core replacement.
- compatibility metadata must be deterministic and identity-stable where marked identity-relevant.

## 8. Integration With Replay Sealing Metadata
- Pipe identity contributes to registry-bound sealed surfaces used by replay equivalence checks.
- Replay sealing metadata must include deterministic pipe identity state through canonical registry metadata inputs.
- Divergence between sealed and replay-time pipe identity surfaces is a replay block condition.

## 9. Determinism and Governance-Grade Requirements
- Fixed field names and envelope structure for all contract documents in this pack.
- Additive-only evolution policy after Beta freeze.
- No silent identity field removal or renaming.
- Any post-freeze change requires governed tranche authorization.

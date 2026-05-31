# Core Identity Contract — Design Specification (X.13.CORE)
version: 1.0-beta

## 1. Purpose
- Define how core artefacts are identified.
- Define how identity is bound to registry entries.
- Define how identity participates in replay sealing.

## 2. Identity Components
- category
- name
- version
- namespace
- protection_contract
- metadata
- adapter identity
- capability contract
- governance/security/federation metadata

### 2.1 Category-Level Identity Obligations
- Providers:
  - include provider metadata contract + backend capability contract in identity surface
- Memory:
  - include backend kind metadata + memory capability contract in identity surface
- Personas:
  - include persona payload metadata + provider mapping metadata in identity surface
- Clusters:
  - include cluster payload metadata + persona mapping metadata in identity surface
- Pipes:
  - include pipe capability + governance/security/provenance metadata in identity surface

## 3. Identity Serialization Rules
- JSON-serializable
- Deterministic key ordering
- No runtime-context fields
- Stable canonical envelope:
  - field presence and naming are fixed per schema version.
  - omitted optional fields serialize as explicit null/empty values per schema rule to avoid ambiguity.

## 4. Identity Binding Rules
- How identity is bound to registry entries:
  - Identity payload is attached to canonical registry metadata extensions and validated at registration/materialization.
- How identity is bound to scena requirements:
  - Scena required provider/persona/pipe references bind to canonical category:name@version identity surfaces.
- How identity is bound to replay sealing:
  - Identity components participate in registry-bound sealing surfaces used by envelope and replay equivalence checks.

### 4.1 Deterministic Binding Boundaries
- Discovery boundary:
  - identity is formed from canonical metadata and category/name/version/namespace/protection contract.
- Registry boundary:
  - identity is persisted and cannot be reinterpreted by runtime-context overlays.
- Hub boundary:
  - identity is validated during retrieval and enforcement; mismatches are hard-fail conditions.
- Replay boundary:
  - identity contributes to sealed registry/envelope equivalence surfaces.

## 5. Identity Evolution Rules
- Additive-only changes allowed post-Beta.
- No breaking changes to identity schema.
- Versioned schema policy:
  - new fields must be optional or defaultable for older readers.
  - removal/rename of existing fields is disallowed after Beta schema freeze.

## 6. Tranche Constraints
- X.13.CORE is design-only; this document defines contract intent, not runtime implementation.
- Core artefact hash generation is deferred to X.13.CORE-IMPL.
- No runtime/governance/lifecycle/DAG behavior changes are specified here.

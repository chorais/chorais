# Pipe Metadata Schema - Design Contract (X.13.3)
version: 1.0-beta
status: Design Only

## 1. Purpose
Define a deterministic, governance-grade metadata schema for all canonical pipes in Pipes Pack v1.

## 2. Required Metadata Fields (All Pipes)
Required top-level metadata fields:
- schema_version: string
- category: string, fixed value "pipe"
- name: string
- version: string
- namespace: string
- protection_contract: mapping
- capabilities_contract: mapping or null
- governance_contract: mapping
- security_contract: mapping
- federation_contract: mapping
- provenance_contract: mapping
- compatibility_contract: mapping

Required protection_contract fields:
- class: string

Required provenance_contract fields:
- source_type: string
- source_id: string
- source_uri: string

## 3. Optional Metadata Fields
Optional top-level fields:
- precedence_contract: mapping
- shim_contract: mapping
- replay_sealing_contract: mapping
- tags: list of strings
- description: string
- extensions: mapping

Optional governance/security/federation detail fields are allowed only when JSON-serializable and deterministic.

## 4. Deterministic Serialization Rules
- Metadata must be JSON-serializable.
- Canonical serialization uses deterministic key ordering.
- Lists that represent sets must be stably ordered.
- Non-serializable runtime objects are disallowed.
- Runtime-context or ephemeral fields are excluded from identity-relevant snapshots.

Ephemeral exclusions include:
- runtime_context
- runtime_metadata
- created_at
- updated_at
- creation_timestamp
- update_timestamp
- sealing_timestamp

## 5. Identity-Relevant Fields
Identity-relevant fields must be stable across discovery, registration, and retrieval:
- category
- name
- version
- namespace
- protection_contract
- capabilities_contract
- governance_contract (identity-relevant subset)
- security_contract (identity-relevant subset)
- federation_contract (identity-relevant subset)
- compatibility_contract (identity-relevant subset)
- provenance_contract (identity-relevant subset)

Identity-relevant subset rule:
- Include fields that affect semantic behavior, authorization scope, compatibility, or federation trust.
- Exclude strictly operational timestamps and runtime-local context.

## 6. Compatibility-Relevant Fields
Compatibility-relevant fields include:
- compatibility_contract.compatibility_level
- compatibility_contract.compatibility_override
- compatibility_contract.compatibility_evaluator_inputs
- version
- schema_version

Compatibility fields must be deterministic and stable to support governed admission decisions.

## 7. Governance/Security/Federation Metadata Fields
Governance metadata minimum fields:
- governance_schema_version
- allowed_operations
- allowed_registry_categories
- trust_boundary

Security metadata minimum fields:
- trust_level
- posture
- policy_version

Federation metadata minimum fields:
- source_type
- source_id
- trust_level
- federation_boundary
- conflict_policy

## 8. Protected-Core Alignment
- protection_contract.class is authoritative for protected-core status.
- For protected_core pipes, identity-relevant metadata mutation is disallowed outside governed evolution.
- Metadata schema changes are additive-only after Beta freeze.

## 9. Validation Expectations (Design-Level)
- Missing required fields is a hard contract violation.
- Malformed field types are contract violations.
- Non-deterministic metadata shape is a contract violation.
